from sqlalchemy.orm import Session
from typing import List
from fastapi import APIRouter, HTTPException, status, Depends
from app.databases.db import get_db
from app.schemas.doctors import DoctorUpdate, DoctorBase, DoctorCreate, DoctorRead
from app.services.doctors_services import DoctorService

doctor_route = APIRouter()

@doctor_route.post("/", response_model=DoctorRead)
async def create_doctor_endpoint(
    doctor: DoctorCreate,
    db: Session = Depends(get_db),
):
    
    if DoctorService.get_doctor_by_id(db, doctor_id=doctor.id):
        raise HTTPException(status_code=400, detail="Doctor already exists")
    
    return DoctorService.create_doctor(db, doctor)


@doctor_route.get("/{doctor_id}", response_model=DoctorRead)
async def get_doctor_id_endpoint(doctor_id: int, db: Session = Depends(get_db)):
    doctor = DoctorService.get_doctor_by_id(db, doctor_id)

    if doctor is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = "Doctor not found"
        )
    return doctor

@doctor_route.get("/", response_model=List[DoctorRead])
async def get_doctor_all_endpoint(db: Session = Depends(get_db)):
    
    return DoctorService.get_all_doctor(db)

@doctor_route.put("/{doctor_id}", response_model=DoctorRead)
async def update_doctor_endpoint(
    doctor_id: int,
    doctor: DoctorUpdate,
    db: Session = Depends(get_db)
):  
    
    updated_doctor = DoctorService.update_doctor(db, doctor_id, doctor)

    if not updated_doctor:
        raise HTTPException(404, "Doctor not found")

    return updated_doctor

@doctor_route.delete("/{doctor_id}", response_model=DoctorRead)
async def delete_doctor_endpoint(
    doctor_id: int,
    db: Session = Depends(get_db)
):

    deleted_doctor = DoctorService.delete_doctor(db, doctor_id)     

    if deleted_doctor is None:
        raise HTTPException(404, "Doctor not found")

    return deleted_doctor