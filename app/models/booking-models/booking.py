from sqlalchemy import Column, ForeignKey, Integer, Boolean, DateTime
from datetime import datetime
from app.databases.db import Base
from sqlalchemy.orm import relationship


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, unique=True)

    resort_id = Column(Integer, ForeignKey("resorts.id"))
    tour_id = Column(Integer, ForeignKey("tours.id"))

    payment_status = Column(Boolean, default=False, nullable=False)
    booking_day = Column(Integer, nullable=False, default=None)
    booking_at = Column(DateTime, default=datetime.utcnow())

    resort = relationship("Resort", back_populates="booking")
    tour = relationship("Tour", back_populates="booking")
