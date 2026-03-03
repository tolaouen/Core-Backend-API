from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from sqlalchemy.orm import Session

from app.schemas.departments import DepartmentBase, DepartmentCreate, DepartmentRead, DepartmentUpdate
from app.services.departments_services import DepartmentService
from app.databases.db import get_db

depart_route = APIRouter()

@depart_route.post("/", response_model=DepartmentRead)
async def create_depart_endpoint(depart: DepartmentCreate, db: Session = Depends(get_db)):
    db_depart = DepartmentService.create_department(depart, db)

    if db_depart is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Department is not found"
        )

    return db_depart

@depart_route.get("/{depart_id}", response_model=DepartmentRead)
async def get_depart_id_endpoint(depart_id: int, db: Session = Depends(get_db)):

    db_depart = DepartmentService.get_department_by_id(depart_id, db)

    if db_depart is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Department is not found"
        )

    return db_depart

@depart_route.get("/", response_model=List[DepartmentRead])
async def get_depart_all_endpoint(db: Session = Depends(get_db)):

    return DepartmentService.get_all_department(db)

@depart_route.put("/{depart_id}", response_model=DepartmentRead)
async def update_depart_endpoint(depart_id: int, depart: DepartmentUpdate, db: Session = Depends(get_db)):

    db_depart = DepartmentService.update_department(depart_id, depart, db)

    if db_depart is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Department is not found"
        )

    return db_depart
@depart_route.delete("/{depart_id}", response_model=DepartmentRead)
async def delete_depart_endpoint(depart_id: int, db: Session = Depends(get_db)):

    db_depart = DepartmentService.delete_department(depart_id, db)

    if db_depart is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Department is not found"
        )

    return db_depart
