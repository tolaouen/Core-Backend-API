from sqlalchemy.orm import Session
from app.models.users import User
from app.models.doctors import Doctor
from app.models.patients import Patient
from app.schemas.users import UserCreate, UserRead, UserUpdate, UserBase
from typing import List, Optional
from app.core.security import hash_password



# ------------------------
# Users Service 
# ------------------------

class UserService:

    def __init__(self, db: Session):
        self.db = db

    def get_all_users(self) -> List[User]:
        return self.db.query(User).all()

    def get_user_by_id(self, user_id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == user_id).first()
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        return self.db.query(User).filter(User.email == email).first()
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        return self.db.query(User).filter(User.username == username).first()

    def create_user(self, user: UserCreate) -> User:

        if self.db.query(User).filter(User.email == user.email).first():
            raise ValueError("Email already exists")

        if self.db.query(User).filter(User.username == user.username).first():
            raise ValueError("Username already exists")

        # Use provided role_id or default to 1 (regular user)
        role_id = user.role_id if user.role_id else 1

        new_user = User(
            username=user.username,
            email=user.email,
            full_name=user.full_name,
            password_hashed=hash_password(user.password),
            date_of_birth=user.date_of_birth,
            phone=user.phone,
            role_id=role_id
        )

        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)

        return new_user
    
    def update_user(self, user_id: int,email: str, user: UserUpdate) -> User:
        db_user = self.db.query(User).filter(User.id == user_id or User.email == email).first()

        if not db_user:
            raise ValueError("User not found")

        if user.username is not None:
            user.username = db_user.username
        
        if user.email is not None:
            user.email = db_user.email
        
        if user.full_name is not None:
            user.full_name = db_user.full_name

        if user.date_of_data is not None:
            user.date_of_birth = db_user.date_of_birth

        if user.phone is not None:
            user.phone = db_user.phone

        if user.password_hashed is not None:
            user.password_hashed = db_user.password_hashed

        if user.role_id is not None:
            user.role_id = db_user.role_id
        
        if user.is_active is not None:
            user.is_active = db_user.is_active

        self.db.commit()
        self.db.refresh(db_user)

        return db_user


    def delete_user(self, user_id: int) -> Optional[User]:
        user = self.get_user_by_id(user_id)

        if not user:
            return None

        self.db.delete(user)
        self.db.commit()
        return user
