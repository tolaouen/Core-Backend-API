from sqlalchemy.orm import Session
from typing import List, Optional 
from app.models.contruction_tools.order_items import OrderItem
from app.models.contruction_tools.orders import Order
from app.models.contruction_tools.products import Product
from app.schemas.contruction_tools.order_items import OrderItemBase, OrderItemCreate, OrderItemResponse, OrderItemUpdate, OrderItemWithRelationsResponse

class OrderItemServices:
    def __init__(self, db: Session) :
        self.db = db

    def get_all_item(self) -> List[OrderItem]:
        return self.db.query(OrderItem).all()
    
    def get_item_by_id(self, item_id: int) -> Optional[OrderItem]:
        return self.db.query(OrderItem).filter(OrderItem.id == item_id).first()
    
    def create_item(self, item_data: OrderItemCreate) -> Optional[OrderItem]:

        exist_product = self.db.query(Product).filter(Product.id == item_data.product_id).first()
        exist_order = self.db.query(Order).filter(Order.id == item_data.order_id)

        if not exist_product:
            raise ValueError(f"Product {item_data.product_id} not found.")
        
        if not exist_order:
            raise ValueError(f"Order {item_data.order_id} not found.")
        
        new_item = OrderItem(
            product_id = item_data.product_id,
            order_id = item_data.order_id,
            qty = item_data.qty,
            unit_price = item_data.unit_price,
            subtotal = item_data.subtotal,
        )

        self.db.add(new_item)
        self.db.commit()
        self.db.refresh(new_item)
        return new_item
    
    def update_item(self, item_id: int, item_data: OrderItemUpdate) -> Optional[OrderItem]:

        db_item = self.get_item_by_id(item_id)

        if not db_item:
            raise ValueError(f"Order Item not found.")
        
        if item_data.product_id is not None:
            db_item.product_id = item_data.product_id

        if item_data.order_id is not None:
            db_item.order_id = item_data.product_id

        if item_data.qty is not None:
            db_item.qty = item_data.qty

        if item_data.unit_price is not None:
            db_item.unit_price = item_data.unit_price

        if item_data.subtotal is not None:
            db_item.subtotal = item_data.subtotal

        self.db.commit()
        self.db.refresh(db_item)
        return db_item
    
    def delete_item(self, item_id: int) -> Optional[OrderItem]:

        db_item = self.get_item_by_id(item_id)

        if not db_item:
            raise ValueError("Order item not found.")
        
        self.db.delete(db_item)
        self.db.commit()
        return db_item