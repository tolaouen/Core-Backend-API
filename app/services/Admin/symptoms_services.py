from sqlalchemy.orm import Session
from app.models.admins.symptoms import Symptom
from app.schemas.admins.symptoms import SymptomBase, SymptomCreate, SymptomUpdate, SymptomRead
from typing import List, Optional

class SymptomsService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_symptom(self) -> List[Symptom]:
        return self.db.query(Symptom).all()
    
    def get_symptom_by_id(self, symptom_id: int) -> Optional[Symptom]:
        return self.db.query(Symptom).filter(Symptom.id == symptom_id).first()
    
    def create_symptom(self, symptom: SymptomCreate) -> Optional[Symptom]:

        new_symptom = Symptom(
            name = symptom.name,
            description = symptom.description,
            status = symptom.status,
            period_at = symptom.period_at
        )

        self.db.add(new_symptom)
        self.db.commit()
        self.db.refresh(new_symptom)
        return new_symptom
    
    def update_symptom(self, symptom_id: int, symptom: SymptomUpdate) -> Optional[Symptom]:
        db_symptom = self.get_symptom_by_id(symptom_id)

        if not db_symptom:
            return None
        
        if symptom.name is not None:
            db_symptom.name = symptom.name

        if symptom.description is not None:
            db_symptom.description = symptom.description

        if symptom.status is not None:
            db_symptom.status = symptom.status

        if symptom.period_at is not None:
            db_symptom.period_at = symptom.period_at


        self.db.commit()
        self.db.refresh(db_symptom)
        return db_symptom
    
    def delete_symptom(self, symptom_id: int) -> Optional[Symptom]:
        db_symptom = self.get_symptom_by_id(symptom_id)

        if not db_symptom:
            return None
        
        self.db.delete(db_symptom)
        self.db.commit()
        return db_symptom
    