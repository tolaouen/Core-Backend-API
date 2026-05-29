from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.contruction_tools.orders import Order
from app.models.admins.users import User
from app.schemas.contruction_tools.orders import OrderBase, OrderCreate, OrderResponse, OrderUpdate, OrderWithRelationsResponse

class OrderServices:
    def __init__(self, db: Session):
        self.db = db


    def get_all_order(self) -> List[Order]:
        return self.db.query(Order).all()

    def get_order_by_id(self, order_id: int) -> Optional[Order]:
        return self.db.query(Order).filter(Order.id == order_id).first()
    
    def create_order(self, order_data: OrderCreate) -> Optional[Order]:

        exist_user = self.db.query(User).filter(User.id == order_data.user_id)
        if not exist_user:
            raise ValueError("Sorry you don't have user account.")

        new_order = Order(
            user_id = order_data.user_id,
            status = order_data.status,
            total_amount = order_data.total_amount,
            payment_method = order_data.payment_method,
            address = order_data.address
        )

        self.db.add(new_order)
        self.db.commit()
        self.db.refresh(new_order)
        return new_order


    def update_order(self, order_id: int, order_data: OrderUpdate) -> Optional[Order]:

        db_order = self.get_order_by_id(order_id)
        if not db_order:
            raise ValueError("This order not found.")
        
        if order_data.status is not None:
            db_order.status = order_data.status

        if order_data.total_amount is not None:
            db_order.total_amount = order_data.total_amount
        
        if order_data.payment_method is not None:
            db_order.payment_method = order_data.payment_method

        if order_data.address is not None:
            db_order.address = order_data.address

        self.db.commit()
        self.db.refresh(db_order)
        return db_order


    def cancel_order(self, order_id: int) -> Optional[Order]:

        db_order = self.get_order_by_id(order_id)

        if not db_order:
            raise ValueError("Order id not found.")
        
        self.db.delete(db_order)
        self.db.commit()
        return db_order