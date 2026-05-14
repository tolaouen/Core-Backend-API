from sqlalchemy.orm import Session
from typing import List
from fastapi import APIRouter, HTTPException, status, Depends
from app.databases.db import get_db
from app.schemas.admins.doctors import DoctorUpdate, DoctorBase, DoctorCreate, DoctorRead
from app.services.Admin.doctors_services import DoctorService
from app.utils.response import error_response, ErrorCode

doctor_route = APIRouter()

@doctor_route.post("/", response_model=DoctorRead)
async def create_doctor_endpoint(
    doctor: DoctorCreate,
    db: Session = Depends(get_db),
):
    
    service = DoctorService(db)

    try:
        return service.create_doctor(doctor)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@doctor_route.get("/{doctor_id}", response_model=DoctorRead)
async def get_doctor_id_endpoint(doctor_id: int, db: Session = Depends(get_db)):
    service = DoctorService(db)
    doctor = service.get_doctor_by_id(doctor_id)

    if doctor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor not found"
        )
    return doctor

@doctor_route.get("/", response_model=List[DoctorRead])
async def get_doctor_all_endpoint(db: Session = Depends(get_db)):
    
    service = DoctorService(db)
    return service.get_all_doctor()

@doctor_route.put("/{doctor_id}", response_model=DoctorRead)
async def update_doctor_endpoint(
    doctor_id: int,
    doctor: DoctorUpdate,
    db: Session = Depends(get_db)
):  
    
    service = DoctorService(db)
    updated_doctor = service.update_doctor(doctor_id, doctor)

    if not updated_doctor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor not found"
        )

    return updated_doctor

@doctor_route.delete("/{doctor_id}", response_model=DoctorRead)
async def delete_doctor_endpoint(
    doctor_id: int,
    db: Session = Depends(get_db)
):

    service = DoctorService(db)
    deleted_doctor = service.delete_doctor(doctor_id)     

    if deleted_doctor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor not found"
        )

    return deleted_doctor