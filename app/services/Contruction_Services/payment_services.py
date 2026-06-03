from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.contruction_tools.payments import Payment
from app.models.contruction_tools.orders import Order
from app.schemas.contruction_tools.payments import PaymentBase, PaymentCreate, PaymentResponse, PaymentUpdate, PaymentWithRelationsResponse

class PaymentServices:
    def __init__(self, db: Session):
        self.db = db

    def get_all_payment(self) -> List[Payment]:
        return self.db.query(Payment).all()
    
    def get_payment_by_id(self, payment_id: int) -> Optional[Payment]:
        return self.db.query(Payment).filter(Payment.id == payment_id).first()

    def create_payment(self, payment_data: PaymentCreate) -> Optional[Payment]:
        
        # Validate Payment
        exist_order = self.db.query(Order).filter(Order.id == payment_data.order_id).first()
        if not exist_order:
            raise ValueError(f"Payment order not found.")

        existing_payment = (
            self.db.query(Payment)
            .filter(Payment.order_id == payment_data.order_id)
            .first()
        )
        if existing_payment:
            raise ValueError(f"Order {payment_data.order_id} has already been paid.")

        if payment_data.amount != exist_order.total_amount:
            raise ValueError(
                f"Payment amount {payment_data.amount} does not match "
                f"order total {exist_order.total_amount}."
            )
        
        new_payment = Payment(
            order_id = payment_data.order_id,
            amount = payment_data.amount,
            payment_method = payment_data.payment_method,
            payment_status = payment_data.payment_status
        )

        self.db.add(new_payment)
        self.db.commit()
        self.db.refresh(new_payment)

        return new_payment
    
    def update_payment(self, payment_id: int, payment_data: PaymentUpdate) -> Optional[Payment]:

        db_payment = self.get_payment_by_id(payment_id)

        if not db_payment:
            raise ValueError("Payment not found.")
        
        if payment_data.order_id is not None:
            exist_order = self.db.query(Order).filter(Order.id == payment_data.order_id).first()
            if not exist_order:
                raise ValueError(f"Order {payment_data.order_id} not found.")
            db_payment.order_id = payment_data.order_id
            
        if payment_data.amount is not None:
            db_payment.amount = payment_data.amount

        if payment_data.payment_method is not None:
            db_payment.payment_method = payment_data.payment_method

        if payment_data.payment_status is not None:
            db_payment.payment_status = payment_data.payment_status

        self.db.commit()
        self.db.refresh(db_payment)
        return db_payment
    
    def delete_payment(self, payment_id: int) -> Optional[Payment]:

        db_payment = self.get_payment_by_id(payment_id)

        if not db_payment:
            raise ValueError("Payment not found.")
        
        self.db.delete(db_payment)
        self.db.commit()
        return db_payment