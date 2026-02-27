from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship 
from app.databases.db import Base
from enum import Enum
from app.modules.selectSchemas import RelationStatus, GenderStatus


class Relation(Base): 
    __tablename__ = "relations"
    
    id = Column(Integer, primary_key=True, unique=True)
    patient_id = Column(Integer, ForeignKey("patient.id"), nullable=False)

    full_name = Column(String(90), default=None, nullable=False)
    relation_type = Column(String(50), default=None, nullable=False)

    gender = Column(Enum(GenderStatus), default="Male")
    status = Column(Enum(RelationStatus), default="Single")

    phone = Column(String(20), default=None, nullable=False)

    patient = relationship("Patient", back_populates="relations")