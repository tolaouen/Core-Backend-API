from sqlalchemy import Integer, String, Column, DateTime, Boolean
from datetime import datetime 
from sqlalchemy.orm import relationship


class Department:
    __tablename__ = "department"

    id = Column(Integer, primary_key=True, unique=True)
    
    name = Column(String(90), default=None, nullable=False)
    status = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow())    

    # Relationships
    doctors = relationship("Doctor", back_populates="department")
    appointments = relationship("Appointment", back_populates="department")