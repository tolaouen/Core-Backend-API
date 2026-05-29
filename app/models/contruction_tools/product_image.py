from sqlalchemy import Column, String, ForeignKey, Integer
from sqlalchemy.orm import relationship
from app.databases.db import Base
class ProductImage(Base):
    __tablename__ = "product_image"

    id = Column(Integer, primary_key=True, nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)

    image_url = Column(String(120), default=None, nullable=False)

    product = relationship("Products", back_populates="product_images")
    