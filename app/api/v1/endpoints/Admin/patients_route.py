from fastapi import APIRouter, HTTPException, status, Depends   
from typing import List
from sqlalchemy.orm import Session

from app.databases.db import get_db
from app.schemas.admins.patients import PatientBase, PatientCreate, PatientRead, PatientUpdate
from app.services.Admin.patients_services import PatientService
from app.utils.response import error_response, ErrorCode

patient_route = APIRouter()

@patient_route.post("/", response_model=PatientRead)
async def create_patient_endpoint(patient: PatientCreate, db: Session = Depends(get_db)):

    service = PatientService(db)
    
    try:
        return service.create_patient(patient)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@patient_route.get("/{patient_id}", response_model=PatientRead)
async def get_patient_id_endpoint(patient_id: int, db: Session = Depends(get_db)):

    service = PatientService(db)
    db_patient = service.get_patient_by_id(patient_id)

    if db_patient is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    return db_patient

@patient_route.get("/", response_model=List[PatientRead])
async def get_all_patient_endpoint(db: Session = Depends(get_db)):
    service = PatientService(db)
    return service.get_all_patients()

@patient_route.put("/{patient_id}", response_model=PatientRead)
async def update_patient_endpoint(patient_id: int, patient: PatientUpdate, db: Session = Depends(get_db)):

    service = PatientService(db)
    update_patient = service.update_patient(patient_id, patient)

    if update_patient is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )

    return update_patient

@patient_route.delete("/{patient_id}", response_model=PatientRead)
async def delete_patient_endpoint(patient_id: int, db: Session = Depends(get_db)):

    service = PatientService(db)
    db_patient = service.delete_patient(patient_id)

    if db_patient is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    return db_patient