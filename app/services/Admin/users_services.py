from sqlalchemy.orm import Session
from app.models.admins.users import User
from app.models.admins.roles import Role
from app.schemas.admins.users import UserCreate, UserUpdatePut, UserUpdatePatch
from typing import List, Optional, Union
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

    def get_role_by_id(self, role_id: int) -> Optional[Role]:
        return self.db.query(Role).filter(Role.id == role_id).first()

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
            first_name=user.first_name,
            last_name=user.last_name,
            password_hashed=hash_password(user.password),
            date_of_birth=user.date_of_birth,
            gender=user.gender,
            phone=user.phone,
            role_id=role_id
        )

        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)

        return new_user

    def update_user(self, user_id: int, user: Union[UserUpdatePut, UserUpdatePatch]) -> Optional[User]:
        db_user = self.get_user_by_id(user_id)

        if not db_user:
            return None

        update_data = user.model_dump(exclude_unset=True)

        # Handle password update as a pair and only store a hash.
        if "password" in update_data or "verify_password" in update_data:
            password = update_data.get("password")
            verify_password = update_data.get("verify_password")

            if password is None or verify_password is None:
                raise ValueError("Both password and verify_password are required to update credentials")
            if password != verify_password:
                raise ValueError("Passwords do not match")

            db_user.password_hashed = hash_password(password)

        update_data.pop("password", None)
        update_data.pop("verify_password", None)

        if "email" in update_data and update_data["email"] != db_user.email:
            if self.get_user_by_email(update_data["email"]):
                raise ValueError("Email already exists")

        if "username" in update_data and update_data["username"] != db_user.username:
            if self.get_user_by_username(update_data["username"]):
                raise ValueError("Username already exists")

        if "role_id" in update_data:
            role_id = update_data["role_id"]
            if role_id is None or role_id <= 0:
                raise ValueError("Invalid role_id")
            if not self.get_role_by_id(role_id):
                raise ValueError(f"Role id {role_id} does not exist")

        allowed_fields = {
            "username",
            "email",
            "first_name",
            "last_name",
            "date_of_birth",
            "phone",
            "gender",
            "role_id",
            "is_active",
        }

        for field_name, value in update_data.items():
            if field_name in allowed_fields:
                setattr(db_user, field_name, value)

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