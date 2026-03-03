from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from sqlalchemy.orm import Session

from app.databases.db import get_db
from app.schemas.appointments import AppointmentBase, AppointmentCreate, AppointmentRead, AppointmentUpdate
from app.services.appointments_services import AppointmentService

appoint_rounte = APIRouter()

@appoint_rounte.post("/", response_model=AppointmentRead)
async def create_appoint_endpoint(appoint: AppointmentCreate, db: Session = Depends(get_db)):

    db_appoint = AppointmentService.create_appointment(appoint, db)

    if db_appoint is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Appointment is not found"
        )
    
    return db_appoint


@appoint_rounte.get("/{appoint_id}", response_model=AppointmentRead)
async def get_appoint_id_endpoint(appoint_id: int, db: Session = Depends(get_db)):

    db_appoint = AppointmentService.get_appointment_by_id(appoint_id, db)

    if db_appoint is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Appointment is not found"
        )
    
    return db_appoint

@appoint_rounte.get("/", response_model=List[AppointmentRead])
async def get_all_appoint_endpoint(db: Session = Depends(get_db)):
    return AppointmentService.get_all_appointment(db)

@appoint_rounte.put("/{appoint_id}", response_model=AppointmentRead)
async def update_appoint_endpoint(appoint_id: int, appoint: AppointmentUpdate, db: Session = Depends(get_db)):

    db_appoint = AppointmentService.update_appointment(appoint_id, appoint, db)

    if db_appoint is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Appointment is not found"
        )
    
    return db_appoint

@appoint_rounte.delete("/{appoint_id}", response_model=AppointmentRead)
async def delete_appoint_endpoint(appoint_id: int, db: Session = Depends(get_db)):

    db_appoint = AppointmentService.delete_appointment(appoint_id, db)

    if db_appoint is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Appointment is not found"
        )
    
    return db_appoint