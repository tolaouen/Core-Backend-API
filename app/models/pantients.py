from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship

class Patient:
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, unique=True)

    # Foreign key to the users table
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    symptoms_id = Column(Integer, ForeignKey("symptoms.id"), nullable=True)
    relations_id = Column(Integer, ForeignKey("relations.id"), nullable=True)
    
    gender = Column(String(10), default=None, nullable=False)
    date_of_birth = Column(DateTime, default=datetime.utcnow())
    blood_type = Column(String(10), default=None, nullable=False)
    address = Column(String(255), default=None, nullable=False)

    entry_date = Column(DateTime, default=datetime.utcnow())
    end_date = Column(DateTime, default=datetime.utcnow())

    # Relationships
    user = relationship("User", back_populates="patient")
    relations = relationship("Relation", back_populates="pantient")
    symptoms = relationship("Symptom", back_populates="pantients")