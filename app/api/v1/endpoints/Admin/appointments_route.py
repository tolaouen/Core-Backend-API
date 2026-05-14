from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from sqlalchemy.orm import Session

from app.databases.db import get_db
from app.schemas.admins.appointments import AppointmentBase, AppointmentCreate, AppointmentRead, AppointmentUpdate
from app.services.Admin.appointments_services import AppointmentService
from app.utils.response import error_response, ErrorCode

appoint_route = APIRouter()

@appoint_route.post("/", response_model=AppointmentRead)
async def create_appoint_endpoint(appoint: AppointmentCreate, db: Session = Depends(get_db)):

    service = AppointmentService(db)
    
    try: 
        return service.create_appointment(appoint)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@appoint_route.get("/{appoint_id}", response_model=AppointmentRead)
async def get_appoint_id_endpoint(appoint_id: int, db: Session = Depends(get_db)):

    service = AppointmentService(db)
    db_appoint = service.get_appointment_by_id(appoint_id)

    if db_appoint is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found"
        )
    
    return db_appoint

@appoint_route.get("/", response_model=List[AppointmentRead])
async def get_all_appoint_endpoint(db: Session = Depends(get_db)):
    service = AppointmentService(db)
    return service.get_all_appointment()

@appoint_route.put("/{appoint_id}", response_model=AppointmentRead)
async def update_appoint_endpoint(appoint_id: int, appoint: AppointmentUpdate, db: Session = Depends(get_db)):

    service = AppointmentService(db)
    db_appoint = service.update_appointment(appoint_id, appoint)

    if db_appoint is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found"
        )
    
    return db_appoint

@appoint_route.delete("/{appoint_id}", response_model=AppointmentRead)
async def delete_appoint_endpoint(appoint_id: int, db: Session = Depends(get_db)):

    service = AppointmentService(db)
    db_appoint = service.delete_appointment(appoint_id)

    if db_appoint is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found"
        )
    
    return db_appoint