from sqlalchemy.orm import Session
from app.models.admins.users import User
from app.models.admins.symptoms import Symptom
from typing import List, Optional
from app.models.admins.patients import Patient
from app.schemas.admins.patients import PatientCreate, PatientRead, PatientUpdate, PatientBase

class PatientService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_patients(self) -> List[Patient]:
        return self.db.query(Patient).all()
    
    def get_patient_by_id(self, patient_id: int) -> Optional[Patient]:
        return self.db.query(Patient).filter(Patient.id == patient_id).first()
    
    def create_patient(self, patient: PatientCreate) -> Optional[Patient]:
        exist_user = self.db.query(User).filter(User.id == Patient.user_id).first()
        exist_symptom = self.db.query(Symptom).filter(Symptom.id == Patient.symptoms_id).first()

        if not exist_user:
            raise ValueError(f"User with id {patient.user_id} doesn't exist")
        
        if not exist_symptom:
            raise ValueError(f"Symptom with id {patient.symptoms_id} doesn't exist")
        
        new_patient = Patient(
            full_name = patient.full_name,
            gender = patient.gender,
            date_of_birth = patient.date_of_birth,
            blood_type = patient.blood_type,
            address = patient.address,
            entry_date = patient.entry_date,
            end_date = patient.end_date,
            user_id = patient.user_id,
            symptoms_id = patient.symptoms_id
        )
        self.db.add(new_patient)
        self.db.commit()
        self.db.refresh(new_patient)
        return new_patient
    
    def update_patient(self, patient_id: int, patient: PatientUpdate) -> Optional[Patient]: 
        db_patient = self.get_patient_by_id(patient_id)

        if db_patient is None:
            return None
        
        if patient.full_name is not None:
            db_patient.full_name = patient.full_name
        
        if patient.gender is not None:
            db_patient.gender = patient.gender
        
        if patient.date_of_birth is not None:
            db_patient.date_of_birth = patient.date_of_birth

        if patient.blood_type is not None:
            db_patient.blood_type = patient.blood_type
        
        if patient.address is not None:
            db_patient.address = patient.address
        
        if patient.entry_date is not None:
            db_patient.entry_date = patient.entry_date
        
        if patient.end_date is not None:
            db_patient.end_date = patient.end_date      


        self.db.commit()
        self.db.refresh(db_patient)
        return db_patient
    
    def delete_patient(self, patient_id: int) -> Optional[Patient]:
        patient = self.get_patient_by_id(patient_id)

        if patient is None:
            return None
        
        
        self.db.delete(patient)
        self.db.commit()
        return patient