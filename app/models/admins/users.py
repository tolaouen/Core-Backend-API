from sqlalchemy import Integer, String, Float, Boolean, DateTime, Column, ForeignKey
from sqlalchemy.orm import relationship
from app.databases.db import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)

    username = Column(String(90), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    first_name = Column(String(120), nullable=False)
    last_name = Column(String(120), nullable=False)
# Password generate secret code
    password_hashed = Column(String(255), nullable=False)

    date_of_birth = Column(DateTime, nullable=True)
    phone = Column(String(120), nullable=True)
    gender = Column(String(60), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)

    # Relationships

    role = relationship("Role", back_populates="users")
    doctor = relationship("Doctor", back_populates="user", uselist=False)
    patient = relationship("Patient", back_populates="user", uselist=False)
    payment = relationship("Order", back_populates="users")
