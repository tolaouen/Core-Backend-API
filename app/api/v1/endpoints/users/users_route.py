from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from sqlalchemy.orm import Session

from app.schemas.users import UserUpdate, UserCreate, UserRead
from app.services.users.users_services import UserService
from app.databases.db import get_db
from app.auth.deps import get_current_user
from app.auth.permissions import require_roles


user_route = APIRouter()


@user_route.post("/", response_model=UserRead)
async def create_user_endpoint(
    user: UserCreate,
    current_user=Depends(require_roles("admin")),
    db: Session = Depends(get_db),
):
    service = UserService(db)

    if service.get_user_by_email(email=user.email):
        raise HTTPException(status_code=400, detail="Email already registered")

    if service.get_user_by_username(username=user.username):
        raise HTTPException(status_code=400, detail="Username already registered")

    if user.password != user.verify_password:
        raise HTTPException(status_code=400, detail="Password does not match")

    # Admins may assign roles explicitly
    return service.create_user(user, allow_custom_role=True)

@user_route.get("/{user_id}", response_model=UserRead)
async def get_user_id_endpoint(
    user_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = UserService(db)
    user = service.get_user_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = "User not found"
        )
    
    # Only the owner or an admin (by role) can access the account
    if current_user.id != user_id:
        role = getattr(current_user, "role", None)
        role_name = getattr(role, "name", None)
        if role_name != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized",
            )

    return user

@user_route.get("/", response_model=List[UserRead])
async def get_user_all_endpoint(
    current_user=Depends(require_roles("admin")),
    db: Session = Depends(get_db),
):
    service = UserService(db)
    return service.get_all_users()


@user_route.put("/{user_id}", response_model=UserRead)
async def update_user_endpoint(
    user_id: int,
    user: UserUpdate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", None)
    role_name = getattr(role, "name", None)

    # Only the owner or an admin can update
    if current_user.id != user_id and role_name != "admin":
        raise HTTPException(403, "Not authorized")

    # Prevent privilege escalation: non-admins cannot change their own role
    if user.role_id is not None and role_name != "admin":
        raise HTTPException(403, "Only admins can change roles")

    if user.password is not None or user.verify_password is not None:
        if user.password is None or user.verify_password is None:
            raise HTTPException(status_code=400, detail="Both password and verify_password are required to update credentials")
        if user.password != user.verify_password:
            raise HTTPException(status_code=400, detail="Password does not match")

    service = UserService(db)
    updated_user = service.update_user(user_id, user)

    if not updated_user:
        raise HTTPException(404, "User not found")

    return updated_user

    

@user_route.delete("/{user_id}", response_model=UserRead)
async def delete_user_endpoint(
    user_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):

    role = getattr(current_user, "role", None)
    role_name = getattr(role, "name", None)

    if current_user.id != user_id and role_name != "admin":
        raise HTTPException(403, "Not authorized")

    service = UserService(db)
    deleted_user = service.delete_user(user_id)

    if not deleted_user:
        raise HTTPException(404, "User not found")

    return deleted_user

