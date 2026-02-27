from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship 

class Relation: 
    __tablename__ = "relations"
    
    id = Column(Integer, primary_key=True, unique=True)
    pantient_id = Column(Integer, ForeignKey("patient.id"), nullable=False)

    full_name = Column(String(90), default=None, nullable=False)
    relation_type = Column(String(50), default=None, nullable=False)

    gender = Column(String(10), default=None, nullable=False)
    status = Column(String(20), default=None, nullable=False)

    phone = Column(String(20), default=None, nullable=False)

    pantient = relationship("Patient", back_populates="relations")