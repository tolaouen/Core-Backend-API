
from app.models.admins.users import User
from app.models.admins.departments import Department
from app.models.admins.doctors import Doctor
from app.schemas.admins.doctors import DoctorCreate, DoctorBase, DoctorUpdate, DoctorRead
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
       if doctor.license_number and self.db.query(Doctor).filter(Doctor.license_number == doctor.license_number).first():
           raise ValueError("Doctor with this license number already exists")
       
       
       user_exists = self.db.query(User).filter(User.id == doctor.user_id).first()
       if not user_exists:
           raise ValueError(f"User with id {doctor.user_id} does not exist")
       
       department_exists = self.db.query(Department).filter(Department.id == doctor.department_id).first()
       if not department_exists:
           raise ValueError(f"Department with id {doctor.department_id} does not exist")
       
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
            db_doctor.full_name = doctor.full_name
        
        if doctor.specialization is not None:
            db_doctor.specialization = doctor.specialization
        
        if doctor.experience_years is not None:
            db_doctor.experience_years = doctor.experience_years
        
        if doctor.license_number is not None:
            db_doctor.license_number = doctor.license_number
        
        if doctor.started_at is not None:
            db_doctor.started_at = doctor.started_at
        
        if doctor.user_id is not None:
            db_doctor.user_id = doctor.user_id
        
        if doctor.department_id is not None:
            db_doctor.department_id = doctor.department_id
        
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