from sqlalchemy import Integer, String, Column, DateTime, ForeignKey, Enum as SAEnum
from datetime import datetime
from sqlalchemy.orm import relationship
from app.databases.db import Base
from app.modules.selectSchemas import SymptomStatus

class Symptom(Base):
    __tablename__ = "symptoms"

    id = Column(Integer, primary_key=True, unique=True)
    
    name = Column(String(90), default=None, nullable=False)
    description = Column(String(255), default=None, nullable=False)
    
    status = Column(SAEnum(SymptomStatus), default=SymptomStatus.formal)

    period_at = Column(DateTime, default=datetime.utcnow)


    # Relationships
    patients = relationship("Patient", back_populates="symptoms")