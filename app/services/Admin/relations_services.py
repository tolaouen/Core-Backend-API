from sqlalchemy.orm import Session
from app.models.admins.patients import Patient
from app.models.admins.relations import Relation
from app.schemas.admins.relations import RelationCreate, RelationRead, RelationUpdate, RelationBase
from typing import List, Optional

class RelationsService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_relation(self) -> List[Relation]:
        return self.db.query(Relation).all()
    
    def get_relation_by_id(self, relation_id: int) -> Optional[Relation]:
        return self.db.query(Relation).filter(Relation.id == relation_id).first()
    
    def create_relation(self, relation: RelationCreate) -> Optional[Relation]:  
        exist_patient = self.db.query(Patient).filter(Patient.id == relation.patient_id).first()

        if not exist_patient:
            raise ValueError(f"Patient with id {relation.patient_id} doesn't exist")
        
        new_relation = Relation(
            full_name = relation.full_name,
            relation_type = relation.relation_type,
            gender = relation.gender,
            status = relation.status,
            phone = relation.phone,
            patient_id = relation.patient_id
        )
        self.db.add(new_relation)
        self.db.commit()
        self.db.refresh(new_relation)
        return new_relation
    
    def update_relation(self, relation_id: int, relation: RelationUpdate) -> Optional[Relation]: 
        db_relation = self.db.get_relation_by_id(relation_id)

        if db_relation is None:
            raise None
        
        if relation.full_name is not None:
            relation.full_name = db_relation.full_name
        
        if relation.relation_type is not None:
            relation.relation_type = db_relation.relation_type
        
        if relation.gender is not None:
            relation.gender = db_relation.gender
        
        if relation.status is not None:
            relation.status = db_relation.status
        
        if relation.phone is not None:
            relation.phone = db_relation.phone

        self.db.commit()
        self.db.refresh(db_relation)
        return db_relation
    
    def delete_relation(self, relation_id: int) -> Optional[Relation]:
        relation = self.get_relation_by_id(relation_id)

        if relation is None:
            return None
        
        self.db.delete(relation)
        self.db.commit()
        return relation