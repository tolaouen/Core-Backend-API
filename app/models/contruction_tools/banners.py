from sqlalchemy import Column, Integer, String, Text
from app.databases.db import Base

class Banner(Base):
    __tablename__ = "banners"

    id =  Column(Integer, primary_key=True, nullable=False)
    banner_image = Column(Text, nullable=False, default=None)
    title = Column(String(120), nullable=False, default=None)
    description = Column(String(120), nullable=False)