from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from sqlalchemy.orm import Session

from app.schemas.admins.users import UserUpdatePut, UserUpdatePatch, UserCreate, UserRead
from app.services.Admin.users_services import UserService
from app.databases.db import get_db
from app.auth.deps import get_current_user
from app.auth.permissions import require_roles
from app.utils.response import error_response, ErrorCode


user_route = APIRouter()


@user_route.post("/", response_model=UserRead)
async def create_user_endpoint(
    user: UserCreate,
    current_user=Depends(require_roles("admin")),
    db: Session = Depends(get_db),
):
    service = UserService(db)

    if service.get_user_by_email(email=user.email):
        raise HTTPException(status_code=409, detail="Email already registered")

    if service.get_user_by_username(username=user.username):
        raise HTTPException(status_code=409, detail="Username already registered")

    if user.password != user.verify_password:
        raise HTTPException(status_code=400, detail="Password does not match")

    return service.create_user(user, allow_custom_role=True)


@user_route.get("/", response_model=List[UserRead])
async def get_user_all_endpoint(
    current_user=Depends(require_roles("admin")),
    db: Session = Depends(get_db),
):
    service = UserService(db)
    return service.get_all_users()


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
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Only the owner or an admin can access the account
    if current_user.id != user_id:
        role_name = getattr(getattr(current_user, "role", None), "name", None)
        if role_name != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized",
            )

    return user


@user_route.put("/{user_id}", response_model=UserRead)
async def update_user_put_endpoint(
    user_id: int,
    user: UserUpdatePut,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role_name = getattr(getattr(current_user, "role", None), "name", None)

    if current_user.id != user_id and role_name != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized"
        )

    if (user.role_id is not None or user.is_active is not None) and role_name != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can change role or status"
        )

    service = UserService(db)
    try:
        updated_user = service.update_user(user_id, user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return updated_user


# ✅ Fixed: was using undefined `router`, wrong schema `UserUpdate`, missing auth and response_model
@user_route.patch("/{user_id}", response_model=UserRead)
async def update_user_patch_endpoint(
    user_id: int,
    user: UserUpdatePatch,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role_name = getattr(getattr(current_user, "role", None), "name", None)

    if current_user.id != user_id and role_name != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized"
        )

    # Only admin can change role or active status via PATCH too
    if (user.role_id is not None or user.is_active is not None) and role_name != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can change role or status"
        )

    service = UserService(db)
    try:
        updated_user = service.update_user(user_id, user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return updated_user


@user_route.delete("/{user_id}", response_model=UserRead)
async def delete_user_endpoint(
    user_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role_name = getattr(getattr(current_user, "role", None), "name", None)

    if current_user.id != user_id and role_name != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized"
        )

    service = UserService(db)
    deleted_user = service.delete_user(user_id)

    if not deleted_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return deleted_user