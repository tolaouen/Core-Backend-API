from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.orm import relationship
from app.databases.db import Base

class Tour(Base):
    __tablename__ = "tours"

    id = Column(Integer, )