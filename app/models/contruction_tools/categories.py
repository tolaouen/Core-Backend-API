from sqlalchemy import Column, Integer, String, ForeignKey, Float, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.databases.db import Base

class Categories(Base):
    __tablename__ = "categories"

    id =  Column(Integer, primary_key=True, nullable=False)
    name = Column(String(120), nullable=False, default=None)
    description = Column(String(120), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow())

    product = relationship("Product", back_populates="categories")