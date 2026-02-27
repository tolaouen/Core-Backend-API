from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship

class Appointment:
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, unique=True)
    
    doctor_id = Column(Integer, ForeignKey("doctor.id"), nullable=False)
    patient_id = Column(Integer, ForeignKey("patient.id"), nullable=False)
    departement_id = Column(Integer, ForeignKey("department.id"), nullable=False)

    reason = Column(String(255), default=None, nullable=False)
    status = Column(String(20), default="scheduled", nullable=False)
    appointment_date = Column(DateTime, default=datetime.utcnow())

    doctor = relationship("Doctor", back_populates="appointments")
    patient = relationship("Patient", back_populates="appointments")
    department = relationship("Department", back_populates="appointments")