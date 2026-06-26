from sqlalchemy import Column, String, Integer, DateTime, Text, ForeignKey, Float, Boolean
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import relationship
from datetime import datetime
from app.databases.db import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=True)

    code = Column(String(60), nullable=False)
    name = Column(String(120), nullable=False)
    price = Column(Float, default=None, nullable=False)
    description = Column(String(120), nullable=False)
    stock = Column(Integer, default=None, nullable=False)
    image = Column(Text, default=None, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_popular = Column(Boolean, default=False)
    is_rating = Column(Float, default=None, nullable=False)
    size = Column(ARRAY(String(60)), nullable=False)

    category = relationship("Categories", back_populates="products")
    order_items = relationship("OrderItem", back_populates="product")
    product_images = relationship("ProductImage", back_populates="product")
