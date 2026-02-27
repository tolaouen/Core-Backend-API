from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from datetime import datetime 
from sqlalchemy.orm import relationship
from app.databases.db import Base
from app.modules.selectSchemas import DepartmentStatus, RoomType
from enum import Enum

class Department(Base):
    __tablename__ = "department"

    id = Column(Integer, primary_key=True, unique=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    name = Column(String(90), nullable=False)
    status = Column(Enum(DepartmentStatus), default=None)
    room_type = Column(Enum(RoomType), default=None)
    room_number = Column(Integer, nullable=False)

   # Schedule
    started_at = Column(DateTime, default=datetime.utcnow)
    ended_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    doctors = relationship("Doctor", back_populates="department")
    appointments = relationship("Appointment", back_populates="department")