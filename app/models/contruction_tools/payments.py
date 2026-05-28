from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey , Enum as SAEnum
from datetime import datetime
from sqlalchemy.orm import relationship
from app.databases.db import Base
from app.modules.selectSchemas import Payment_Status

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, nullable=False)
    order_id = ForeignKey(Integer, ForeignKey("orders.id", nullable=True))

    amount = Column(Float, nullable=False, default=None)
    payment_method = Column(String, nullable=False, default=None)
    payment_date = Column(DateTime, default=datetime.utcnow())
    payment_status = Column(SAEnum(Payment_Status), default=Payment_Status.qr)

    order = relationship("Order", back_populates="payments")
    