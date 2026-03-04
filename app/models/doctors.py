from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.databases.db import Base
from enum import Enum

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, unique=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    department_id = Column(Integer, ForeignKey("department.id"), nullable=False)
    
    full_name = Column(String(120), nullable=False)
    specialization = Column(String(120), default=None, nullable=False)
    license_number = Column(String(90), unique=True, nullable=False)
    experience_years = Column(Integer, default=0, nullable=False)

    started_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="doctor")
    department = relationship("Department", back_populates="doctors")
    appointments = relationship("Appointment", back_populates="doctor")