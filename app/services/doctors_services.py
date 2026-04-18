from app.models.users import User
from app.models.doctors import Doctor
from app.schemas.doctors import DoctorCreate, DoctorBase, DoctorUpdate, DoctorRead
from sqlalchemy.orm import Session
from typing import List, Optional


class DoctorService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_doctor(self) -> List[Doctor]:
        return self.db.query(Doctor).all()
    
    def get_doctor_by_id(self, doctor_id: int) -> Optional[Doctor]:
        return self.db.query(Doctor).filter(Doctor.id == doctor_id).first()
    
    def create_doctor(self, doctor: DoctorCreate) -> Optional[Doctor]:
       
       exist_doctor = self.db.query(Doctor).filter(Doctor.license_number == doctor.license_number).first()

       if exist_doctor:
           raise ValueError("Doctor already exists")
       
       new_doctor = Doctor(
           full_name = doctor.full_name,
           specialization = doctor.specialization,
           experience_years = doctor.experience_years,
           license_number = doctor.license_number,
           started_at = doctor.started_at,
           user_id = doctor.user_id,
           department_id = doctor.department_id
       )

       self.db.add(new_doctor)
       self.db.commit()
       self.db.refresh(new_doctor)

       return new_doctor

    def update_doctor(self, doctor_id: int, doctor: DoctorUpdate) -> Optional[Doctor]:
        db_doctor = self.db.query(Doctor).filter(Doctor.id == doctor_id).first()

        if db_doctor is None:
            raise None
        
        if doctor.full_name is not None:
            doctor.full_name = db_doctor.full_name
        
        if doctor.specialization is not None:
            doctor.specialization = db_doctor.specialization
        
        if doctor.experience_years is not None:
            doctor.experience_years = db_doctor.experience_years
        
        if doctor.license_number is not None:
            doctor.license_number = db_doctor.license_number
        
        if doctor.started_at is not None:
            doctor.started_at = db_doctor.started_at
        
        if doctor.user_id is not None:
            doctor.user_id = db_doctor.user_id
        
        if doctor.department_id is not None:
            doctor.department_id = db_doctor.department_id
        
        self.db.commit()
        self.db.refresh(db_doctor)

        return db_doctor
    

    def delete_doctor(self, doctor_id: int) -> Optional[Doctor]:
        doctor = self.get_doctor_by_id(doctor_id)

        if doctor is None:
            return None
        
        self.db.delete(doctor)
        self.db.commit()
        return doctor