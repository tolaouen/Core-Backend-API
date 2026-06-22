from sqlalchemy import Column, Text, ForeignKey, Integer
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import relationship
from app.databases.db import Base


class ProductImage(Base):
    __tablename__ = "product_image"

    id = Column(Integer, primary_key=True, nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)
    sub_image = Column(ARRAY(Text), nullable=False, server_default="{}")

    product = relationship("Product", back_populates="product_images")
    