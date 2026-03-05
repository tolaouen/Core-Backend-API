from sqlalchemy.orm import Session
from app.models.doctors import Doctor
from typing import List, Optional
from app.models.patients import Patient
from app.schemas.patients import PatientCreate, PatientRead, PatientUpdate, PatientBase

class PatientService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_patients(self) -> List[Patient]:
        return self.db.query(Patient).all()
    
    def get_patient_by_id(self, patient_id: int) -> Optional[Patient]:
        return self.db.query(Patient).filter(Patient.id == patient_id).first()
    
    def create_patient(self, patient: PatientCreate) -> Optional[Patient]:
        exist_patient = self.db.query(Patient).filter(Patient.full_name == patient.full_name).first()

        if exist_patient:
            raise ValueError("Patient already exists")
        
        new_patient = Patient(
            full_name = patient.full_name,
            gender = patient.gender,
            date_of_birth = patient.date_of_birth,
            blood_type = patient.blood_type,
            address = patient.address,
            entry_date = patient.entry_date,
            end_date = patient.end_date,
            user_id = patient.user_id,
            symptoms_id = patient.symptoms_id,
            relations_id = patient.relations_id
        )
        self.db.add(new_patient)
        self.db.commit()
        self.db.refresh(new_patient)
        return new_patient
    
    def update_patient(self, patient_id: int, patient: PatientUpdate) -> Optional[Patient]: 
        db_patient = self.db.get_patient_by_id(patient_id)

        if db_patient is None:
            raise None
        
        if patient.full_name is not None:
            patient.full_name = db_patient.full_name
        
        if patient.gender is not None:
            patient.gender = db_patient.gender
        
        if patient.date_of_birth is not None:
            patient.date_of_birth = db_patient.date

        if patient.blood_type is not None:
            patient.blood_type = db_patient.blood_type
        
        if patient.address is not None:
            patient.address = db_patient.address
        
        if patient.entry_date is not None:
            patient.entry_date = db_patient.entry_date
        
        if patient.end_date is not None:
            patient.end_date = db_patient.end_date      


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