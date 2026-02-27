from sqlalchemy import Integer, String, Column, Date, ForeignKey, Time
from sqlalchemy.orm import relationship

class Appointment:
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, unique=True)
    
    doctor_id = Column(Integer, ForeignKey("doctor.id"), nullable=False)
    patient_id = Column(Integer, ForeignKey("patient.id"), nullable=False)
    departement_id = Column(Integer, ForeignKey("department.id"), nullable=False)

    reason = Column(String(255), default=None, nullable=False)
    appointment_date = Column(Date, nullable=False)

    time_start = Column(Time, nullable=False)
    time_end = Column(Time, nullable=False)


    doctor = relationship("Doctor", back_populates="appointments")
    patient = relationship("Patient", back_populates="appointments")
    department = relationship("Department", back_populates="appointments")