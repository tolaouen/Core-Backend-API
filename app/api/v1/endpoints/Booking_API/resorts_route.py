from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from app.services.Booking_Service.resort_services import ResortServices
from app.schemas.booking_schemas.resort import ResortBase, ResortCreate, ResortRead, ResortUpdate
from app.databases.db import get_db
from app.utils.response import sanitize_error_message, ErrorCode

resort_route = APIRouter()

@resort_route.post("/", response_model=ResortRead)
async def create_resort_endpoint(resort_data: ResortCreate, db: Session = Depends(get_db)):

    service = ResortServices(db)
    
    try: 
        return service.create_resort(resort_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create resort")
        )
    

@resort_route.get("/", response_model=List[ResortRead])
async def get_resort_endpoint(db: Session = Depends(get_db)):
    
    service = ResortServices(db)
    return service.get_all_resort()

@resort_route.get("/{resort_id}", response_model=ResortRead)
async def get_resort_by_id_endpoint(resort_id: int, db: Session = Depends(get_db)):

    service = ResortServices(db)

    try: 
        return service.get_resort_by_id(resort_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resort not found"
        )
    
@resort_route.put("/{resort_id}", response_model=ResortRead)
async def update_resort_endpoint(resort_id: int, resort_data: ResortUpdate, db: Session = Depends(get_db)):

    service = ResortServices(db)

    try: 
        return service.update_resort(resort_id, resort_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resort not found"
        )
    
@resort_route.delete("/{resort_id}", response_model=ResortRead)
async def delete_resort_endpoint(resort_id: int, db: Session = Depends(get_db)):

    service = ResortServices(db)

    try:
        return service.delete_resort(resort_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resort not found"
        )