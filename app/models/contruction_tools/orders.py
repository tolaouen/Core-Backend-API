from sqlalchemy import Column, Integer, Float, DateTime, String, Text, ForeignKey, Enum as SAEnum
from sqlalchemy.orm import relationship
from datetime import datetime
from app.databases.db import Base
from app.modules.selectSchemas import Order_Status

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=True)

    order_date = Column(DateTime, default=datetime.utcnow())
    status = Column(SAEnum(Order_Status), default=Order_Status.pending)
    total_amount = Column(Float, nullable=False, default=None)
    payment_method = Column(String(120), default=None, nullable=False)
    address = Column(String(120), default=None, nullable=False)
    
    payment = relationship("Payment", back_populates="order")
    user = relationship("User", back_populates="orders")
    order_items = relationship("OrderItem", back_populates="order")