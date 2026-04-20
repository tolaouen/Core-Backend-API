from sqlalchemy.orm import Session
from app.models.users import User
from app.models.doctors import Doctor
from app.models.patients import Patient
from app.schemas.users import UserCreate, UserUpdate
from typing import List, Optional
from app.core.security import hash_password
from app.databases.db import ensure_default_roles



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
    
    def create_user(self, user: UserCreate, allow_custom_role: bool = False) -> User:

        if self.db.query(User).filter(User.email == user.email).first():
            raise ValueError("Email already exists")

        if self.db.query(User).filter(User.username == user.username).first():
            raise ValueError("Username already exists")
        
        if user.password != user.verify_password:
            raise ValueError("Password does not match")

        ensure_default_roles(self.db)

        # Only admins are allowed to assign custom roles; everyone else gets the default user role.
        # Bootstrap exception: if this is the very first user, honor the provided role_id so an initial
        # admin can be created without direct DB edits.
        is_first_user = self.db.query(User.id).first() is None
        if allow_custom_role or is_first_user:
            role_id = user.role_id or 1
        else:
            role_id = 1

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
    
    def update_user(self, user_id: int, user: UserUpdate) -> Optional[User]:
        db_user = self.get_user_by_id(user_id)

        if not db_user:
            return None

        # Update only fields that were provided
        if user.username is not None:
            db_user.username = user.username

        if user.email is not None:
            db_user.email = user.email

        if user.full_name is not None:
            db_user.full_name = user.full_name

        if user.date_of_birth is not None:
            db_user.date_of_birth = user.date_of_birth

        if user.phone is not None:
            db_user.phone = user.phone

        if user.password is not None or user.verify_password is not None:
            if user.password is None or user.verify_password is None:
                raise ValueError("Both password and verify_password are required to update credentials")
            if user.password != user.verify_password:
                raise ValueError("Password does not match")
            db_user.password_hashed = hash_password(user.password)

        if user.password_hashed is not None:
            db_user.password_hashed = hash_password(user.password_hashed)

        if user.role_id is not None:
            db_user.role_id = user.role_id

        if user.is_active is not None:
            db_user.is_active = user.is_active

        if user.updated_at is not None:
            db_user.updated_at = user.updated_at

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

