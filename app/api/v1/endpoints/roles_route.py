from sqlalchemy.orm import Session
from typing import List
from fastapi import APIRouter, HTTPException, status, Depends

from app.databases.db import get_db
from app.schemas.roles import RolesBase, RolesCreate, RolesUpdate, Roles
from app.services.roles_services import RoleService

role_route = APIRouter()

@role_route.post("/", response_model=Roles)
async def create_role_endpoint(role: RolesCreate, db: Session = Depends(get_db)):

    new_role =  RoleService.create_role(role, db)
    if new_role is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Role is not found"
        )
    return new_role

@role_route.get("/{role_id}", response_model=Roles)
async def get_role_id_endpoint(role_id: int, db: Session = Depends(get_db)):

    db_role = RoleService.get_role_by_id(role_id, db)
    if db_role is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Role is not found"
        )
    
    return db_role

@role_route.get("/", response_model=List[Roles])
async def get_role_all_endpoint(db: Session = Depends(get_db)):
    return RoleService.get_all_role(db)

@role_route.put("/{role_id}", response_model=Roles)
async def update_role_endpoint(role_id: int, role: RolesUpdate, db: Session = Depends(get_db)):

    db_role =  RoleService.update_role(role_id, role, db)
    if db_role is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Role is not found"
        )

@role_route.delete("/{role_id}", response_model=Roles)
async def delete_role_endpoint(role_id: int, db: Session = Depends(get_db)):

    db_role = RoleService.delete_role(role_id, db)

    if db_role is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Role is not found"
        )
    return db_role