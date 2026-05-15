from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, status, Depends   
from typing import List

from app.databases.db import get_db
from app.schemas.admins.symptoms import SymptomBase, SymptomCreate, SymptomRead, SymptomUpdate
from app.services.Admin.symptoms_services import SymptomsService
from app.utils.response import error_response, ErrorCode

symptom_route = APIRouter()

@symptom_route.post("/", response_model=SymptomRead)
async def create_symptom_endpoint(symptom: SymptomCreate, db: Session = Depends(get_db)):

    service = SymptomsService(db)
    db_symptom = service.create_symptom(symptom)

    if db_symptom is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Symptom not found"
        )

    return db_symptom

@symptom_route.get("/{symptom_id}", response_model=SymptomRead)
async def get_symptom_id_endpoint(symptom_id: int, db: Session = Depends(get_db)):

    service = SymptomsService(db)
    db_symptom = service.get_symptom_by_id(symptom_id)

    if db_symptom is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Symptom not found"
        )
    
    return db_symptom


@symptom_route.get("/", response_model=List[SymptomRead])
async def get_all_symptom_endpoint(db: Session = Depends(get_db)):
    service = SymptomsService(db)
    return service.get_all_symptom()

@symptom_route.put("/{symptom_id}", response_model=SymptomRead)
async def update_symptom_endpoint(symptom_id: int, symptom: SymptomUpdate, db: Session = Depends(get_db)):

    service = SymptomsService(db)
    db_symptom = service.update_symptom(symptom_id, symptom)

    if db_symptom is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Symptom not found"
        )
    return db_symptom

@symptom_route.delete("/{symptom_id}", response_model=SymptomRead)
async def delete_symptom_endpoint(symptom_id: int, db: Session = Depends(get_db)):

    service = SymptomsService(db)
    db_symptom = service.delete_symptom(symptom_id)

    if db_symptom is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Symptom not found"
        )
    return db_symptom
