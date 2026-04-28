from app.models.hostipal.doctors import Doctor
from app.models.hostipal.departments import Department
from app.models.hostipal.patients import Patient
from sqlalchemy.orm import Session
from app.models.hostipal.appointments import Appointment
from app.schemas.appointments import AppointmentBase, AppointmentCreate, AppointmentUpdate, AppointmentRead
from typing import List, Optional

class AppointmentService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_appointment(self) -> List[Appointment]:
        return self.db.query(Appointment).all()
    
    def get_appointment_by_id(self, appoint_id: int) -> Optional[Appointment]:
        return self.db.query(Appointment).filter(Appointment.id == appoint_id).first()
    
    def create_appointment(self, appoint: AppointmentCreate) -> Optional[Appointment]:
        doctor_exist = self.db.query(Doctor).filter(Doctor.id == appoint.doctor_id).first()
        if not doctor_exist:
            raise ValueError(f"Doctor with id {appoint.doctor_id} doesn't exist")

        patient_exist = self.db.query(Patient).filter(Patient.id == appoint.patient_id).first()
        if not patient_exist:
            raise ValueError(f"Patient with id {appoint.patient_id} doesn't exist")

        department_exist = self.db.query(Department).filter(Department.id == appoint.department_id).first()
        if not department_exist:
            raise ValueError(f"Department with id {appoint.department_id} doesn't exist")

        new_appoint = Appointment(
            reason = appoint.reason,
            appointment_date = appoint.appointment_date,
            time_start = appoint.time_start, 
            time_end = appoint.time_end,
            doctor_id = appoint.doctor_id,
            patient_id = appoint.patient_id,
            department_id = appoint.department_id
        )

        self.db.add(new_appoint)
        self.db.commit()
        self.db.refresh(new_appoint)

        return new_appoint
    
    def update_appointment(self, appoint_id: int, appoint: AppointmentUpdate) -> Optional[Appointment]:

        db_appoint = self.get_appointment_by_id(appoint_id)

        if not db_appoint:
            return None
        
        if appoint.reason is not None:
            db_appoint.reason = appoint.reason
        
        if appoint.appointment_date is not None:
            db_appoint.appointment_date = appoint.appointment_date

        if appoint.time_start is not None:
            db_appoint.time_start = appoint.time_start

        if appoint.time_end is not None:
            db_appoint.time_end = appoint.time_end

        self.db.commit()
        self.db.refresh(db_appoint)

        return db_appoint
    
    def delete_appointment(self, appoint_id: int) -> Optional[Appointment]:
        db_appoint = self.get_appointment_by_id(appoint_id)

        if not db_appoint:
            return None
        
        self.db.delete(db_appoint)
        self.db.commit()
        return db_appoint