from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from app.databases.db import Base
from enum import Enum
from app.modules.selectSchemas import GenderStatus, BloodType



class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, unique=True)

    # Foreign key to the users table
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    symptoms_id = Column(Integer, ForeignKey("symptoms.id"), nullable=True)
    relations_id = Column(Integer, ForeignKey("relations.id"), nullable=True)
    
    full_name = Column(String(90), default=None, nullable=False)
    gender = Column(Enum(GenderStatus), default=None)
    blood_type = Column(Enum(BloodType), default=None)
    date_of_birth = Column(DateTime, default=datetime.utcnow)
    address = Column(String(255), default=None, nullable=False)

    entry_date = Column(DateTime, default=datetime.utcnow())
    end_date = Column(DateTime, default=datetime.utcnow())

    # Relationships
    user = relationship("User", back_populates="patient")
    relations = relationship("Relation", back_populates="pantient")
    symptoms = relationship("Symptom", back_populates="pantients")