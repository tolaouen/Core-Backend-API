from sqlalchemy import Column, ForeignKey, Integer, Boolean, DateTime
from datetime import datetime
from app.databases.db import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, unique=True)

    resort_id = Column(Integer, ForeignKey("resorts.id"))
    tour_id = Column(Integer, ForeignKey(""))
