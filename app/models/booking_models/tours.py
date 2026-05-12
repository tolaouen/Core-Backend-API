from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.orm import relationship
from app.databases.db import Base

class Tour(Base):
    __tablename__ = "tours"

    id = Column(Integer, primary_key=True, unique=True)

    resort_id = Column(Integer, ForeignKey("resorts.id"), nullable=True)

    tour_type = Column(String(120), nullable=False, default=None)
    name = Column(String(120), nullable=False, default=None)
    description = Column(String(255), nullable=False)

    booking = relationship("Booking", back_populates="tour")
    bookings = relationship("Booking", back_populates="tour")