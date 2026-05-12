from typing import List, Optional

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.admins.roles import Role
from app.schemas.admins.roles import RoleBase, RoleCreate, RoleUpdate

class RoleService:
    def __init__(self, db: Session):
        self.db = db 

    def get_all_role(self) -> List[Role]:
        return self.db.query(Role).all()
    
    def get_role_by_id(self, role_id: int) -> Optional[Role]:
        return self.db.query(Role).filter(Role.id == role_id).first()
    
    def create_role(self, role: RoleCreate) -> Optional[Role]:
    # Check for duplicate name
        existing = self.db.query(Role).filter(Role.name == role.name).first()
        if existing:
            raise ValueError(f"Role '{role.name}' already exists")

        new_role = Role(
            name=role.name,
            description=role.description,
            status=role.status,
        )
        self.db.add(new_role)
        self.db.commit()
        self.db.refresh(new_role)
        return new_role
    
    def update_role(self, role_id: int, role: RoleUpdate) -> Optional[Role]:
        db_role = self.get_role_by_id(role_id)

        if not db_role:
            return None
        
        if role.name is not None:
            db_role.name = role.name
        
        if role.description is not None:
            db_role.description = role.description
        
        if role.status is not None:
            db_role.status = role.status

        self.db.commit()
        self.db.refresh(db_role)
        return db_role
    
    def delete_role(self, role_id: int) -> Optional[Role]:
        db_role = self.get_role_by_id(role_id)

        if not db_role:
            return None

        try:
            self.db.delete(db_role)
            self.db.commit()
            return db_role
        except IntegrityError:
            # Role is likely referenced by existing users or other entities.
            self.db.rollback()
            return None
