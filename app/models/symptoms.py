from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship

class Symptom:
    __tablename__ = "symptoms"

    id = Column(Integer, primary_key=True, unique=True)
    
    name = Column(String(90), default=None, nullable=False)
    description = Column(String(255), default=None, nullable=False)
    status = Column(String(20), default="Formal", nullable=False)

    period_at = Column(DateTime, default=datetime.utcnow())

    # Relationships
    pantients = relationship("Patient", back_populates="symptoms")