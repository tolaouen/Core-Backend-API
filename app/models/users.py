from sqlalchemy import Integer, String, Float, Boolean, DateTime, Column, ForeignKey
from pydantic import EmailStr
from sqlalchemy.orm import relationship
from datetime import datetime

class User:
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, unique=True)
    name = Column(String(90), default=None, nullable=False)
    email = Column(EmailStr, unique=True, default=None, nullable=False)
    full_name = Column(String(120), unique=True, nullable=False)
    
    # hashed Password 
    password_hashed = Column(String(90), unique=True, nullable=False)

    date_of_birth = Column(DateTime, default=datetime.utcnow())

    # Role Access 
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)

    phone = Column(String(120), default=None, nullable=False)

    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow())

    # Relationships
    doctor = relationship("Doctor", back_populates="user", uselist=False)
    patient = relationship("Patient", back_populates="user", uselist=False)