from sqlalchemy import Integer, String, Column, Date, ForeignKey, Time
from sqlalchemy.orm import relationship
from app.databases.db import Base

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, unique=True)
    
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    department_id = Column(Integer, ForeignKey("department.id"), nullable=False)

    reason = Column(String(255), default=None, nullable=False)
    appointment_date = Column(Date, nullable=False)

    time_start = Column(Time, nullable=False)
    time_end = Column(Time, nullable=False)


    doctor = relationship("Doctor", back_populates="appointments")
    patient = relationship("Patient", back_populates="appointments")
    department = relationship("Department", back_populates="appointments")