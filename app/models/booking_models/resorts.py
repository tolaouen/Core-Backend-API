from sqlalchemy import Column, String, Boolean, Float, ForeignKey, Integer, DateTime
from datetime import datetime
from sqlalchemy.orm import relationship
from app.databases.db import Base

class Resort(Base):
    __tablename__ = "resorts"

    id = Column(Integer, primary_key=True, unique=True)
    # Foreign Key from location
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)

    name = Column(String(120), nullable=False, default=None)
    phone = Column(String(120), nullable=False, default=None)
    cover_image = Column(String(120), nullable=False)
    full_price = Column(Float, nullable=False, default=None)
    discount = Column(Float, nullable=False, default=None)
    wifi_status = Column(Boolean, default=None)
    parking = Column(Boolean, default=None)
    time_open = Column(String(60), default=None, nullable=False)
    time_close = Column(String(60), default=None, nullable=False)
    status = Column(String(60), nullable=False, unique=True)

    location = relationship("Location", back_populates="resorts")
    bookings = relationship("Booking", back_populates="resort")
    tours = relationship("Tour", back_populates="resort") 