from app.models.admins.users import User
from sqlalchemy.orm import Session
from app.models.admins.departments import Department
from app.schemas.admins.departments import DepartmentBase, DepartmentCreate, DepartmentUpdate, DepartmentRead
from typing import List, Optional

class DepartmentService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_department(self) -> List[Department]:
        return self.db.query(Department).all()
    
    def get_department_by_id(self, department_id: int) -> Optional[Department]:
        return self.db.query(Department).filter(Department.id == department_id).first()
    
    def create_department(self, department: DepartmentCreate) -> Optional[Department]:
        user_exist = self.db.query(User).filter(User.id == department.user_id).first()
        if not user_exist:
            raise ValueError(f"User with id {department.user_id} doesn't exist")

        new_department = Department(
            name = department.name,
            status = department.status,
            room_type = department.room_type,
            room_number = department.room_number,
            started_at = department.started_at,
            ended_at = department.ended_at
        )

        self.db.add(new_department)
        self.db.commit()
        self.db.refresh(new_department)
        return new_department
    
    def update_department(self, department: DepartmentUpdate, department_id: int) -> Optional[Department]:
        db_department = self.get_department_by_id(department_id)

        if not db_department:
            return None
        
        if department.name is not None:
            db_department.name = department.name

        if department.status is not None:
            db_department.status = department.status

        if department.room_type is not None:
            db_department.room_type = department.room_type

        if department.room_number is not None:
            db_department.room_number = department.room_number

        self.db.commit()
        self.db.refresh(db_department)

        return db_department
    
    def delete_department(self, department_id: int) -> Optional[Department]:
        db_department = self.get_department_by_id(department_id)

        if not db_department:
            return None
        
        self.db.delete(db_department)
        self.db.commit()
        return db_department
    
