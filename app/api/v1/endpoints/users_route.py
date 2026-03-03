from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.users import UserUpdate, UserBase, UserCreate, UserRead

from app.services.users_services import UserService
from typing import List
from app.databases.db import get_db
from sqlalchemy.orm import Session
from app.auth.deps import get_current_user

user_route = APIRouter()

@user_route.post("/", response_model=UserRead)
async def create_user_endpoint(user: UserCreate, current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    
    # Example: only admin can create users
    if current_user.role != "admin":
        raise HTTPException(403, "Admin only")
    
    if UserService.get_user_by_email(db, email=user.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    if UserService.get_user_by_username(db, username=user.username):
        raise HTTPException(status_code=400, detail="Username already registered")
    
    return UserService.create_user(db, user)


@user_route.get("/{user_id}", response_model=UserRead)
async def get_user_id_endpoint(user_id: int, current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    user = UserService.get_user_by_id(db, user_id)

    if user is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = "User not found"
        )
    
    # Current user access only account
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized"
        )

    return user

@user_route.get("/", response_model=List[UserRead])
async def get_user_all_endpoint(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user.role != "admin":
        raise HTTPException(403, "Admin only")

    return UserService.get_all_users(db)


@user_route.put("/{user_id}", response_model=UserRead)
async def update_user_endpoint(
    user_id: int,
    user: UserUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user.id != user_id:
        raise HTTPException(403, "Not authorized")

    updated_user = UserService.update_user(db, user_id, user)

    if not updated_user:
        raise HTTPException(404, "User not found")

    return updated_user

    

@user_route.delete("/{user_id}", response_model=UserRead)
async def delete_user_endpoint(
    user_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user.id != user_id and current_user.role != "admin":
        raise HTTPException(403, "Not authorized")

    deleted_user = UserService.delete_user(db, user_id)

    if not deleted_user:
        raise HTTPException(404, "User not found")

    return deleted_user



