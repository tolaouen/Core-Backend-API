from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from app.models.contruction_tools.order_items import OrderItem
from app.models.contruction_tools.orders import Order
from app.models.contruction_tools.products import Product
from app.schemas.contruction_tools.order_items import OrderItemCreate, OrderItemUpdate

class OrderItemServices:
    def __init__(self, db: Session):
        self.db = db

    def _recalculate_order_total(self, order_id: int):
        """Recalculate and update the order's total_amount from its items."""
        total = (
            self.db.query(func.sum(OrderItem.subtotal))
            .filter(OrderItem.order_id == order_id)
            .scalar() or 0
        )
        self.db.query(Order).filter(Order.id == order_id).update({"total_amount": total})

    def get_all_item(self) -> List[OrderItem]:
        return self.db.query(OrderItem).all()

    def get_item_by_id(self, item_id: int) -> Optional[OrderItem]:
        return self.db.query(OrderItem).filter(OrderItem.id == item_id).first()

    def create_item(self, item_data: OrderItemCreate) -> Optional[OrderItem]:
        exist_product = self.db.query(Product).filter(Product.id == item_data.product_id).first()
        exist_order = self.db.query(Order).filter(Order.id == item_data.order_id).first()  

        if not exist_product:
            raise ValueError(f"Product {item_data.product_id} not found.")

        if not exist_order:
            raise ValueError(f"Order {item_data.order_id} not found.")

        if exist_product.stock <= 0:
            raise ValueError("Product is out of stock.")

        if exist_product.stock < item_data.qty:
            raise ValueError(f"Insufficient stock. Available: {exist_product.stock}, Requested: {item_data.qty}")

        #  Calculate automatically
        unit_price = exist_product.price
        subtotal = unit_price * item_data.qty

        new_item = OrderItem(
            product_id=item_data.product_id,
            order_id=item_data.order_id,
            qty=item_data.qty,
            unit_price=unit_price,     
            subtotal=subtotal,          
        )

        # Deduct stock
        exist_product.stock -= item_data.qty

        self.db.add(new_item)
        self.db.flush()  # get new_item.id before commit

        # Update order total
        self._recalculate_order_total(item_data.order_id)

        self.db.commit()
        self.db.refresh(new_item)
        return new_item

    def update_item(self, item_id: int, item_data: OrderItemUpdate) -> Optional[OrderItem]:
        db_item = self.get_item_by_id(item_id)

        if not db_item:
            raise ValueError("Order Item not found.")

        if item_data.product_id is not None:
            db_item.product_id = item_data.product_id

        if item_data.order_id is not None:
            db_item.order_id = item_data.order_id  

        if item_data.qty is not None:
            db_item.qty = item_data.qty

        # Recalculate subtotal if qty or product changed
        product = self.db.query(Product).filter(Product.id == db_item.product_id).first()
        if product:
            db_item.unit_price = product.price
            db_item.subtotal = product.price * db_item.qty

        self.db.flush()

        # Update order total
        self._recalculate_order_total(db_item.order_id)

        self.db.commit()
        self.db.refresh(db_item)
        return db_item

    def delete_item(self, item_id: int) -> Optional[OrderItem]:
        db_item = self.get_item_by_id(item_id)

        if not db_item:
            raise ValueError("Order item not found.")

        order_id = db_item.order_id

        #  Restore stock
        product = self.db.query(Product).filter(Product.id == db_item.product_id).first()
        if product:
            product.stock += db_item.qty

        self.db.delete(db_item)
        self.db.flush()

        #  Update order total
        self._recalculate_order_total(order_id)

        self.db.commit()
        return db_item