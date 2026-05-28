from sqlalchemy import Column, Float, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.databases.db import Base

class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, nullable=False)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)

    qty = Column(Integer, default=None, nullable=False)
    unit_price = Column(Float, default=None, nullable=False)
    subtotal = Column(Float, default=None, nullable=False)

    order = relationship("Order", back_populates="order_items")