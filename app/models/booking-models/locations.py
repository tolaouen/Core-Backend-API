from sqlalchemy import Integer, String, Column, Boolean
from sqlalchemy.orm import relationship
from app.databases.db import Base

class Location(Base) :
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, unique=True)

    location_name = Column(String(120), nullable=False)
    is_popular = Column(Boolean, default=False, nullable=False)
    cover_image = Column(String(120), nullable=False)  


    resort = relationship("Resort", back_populates="location") 

    