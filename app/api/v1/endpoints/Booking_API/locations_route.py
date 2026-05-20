from typing import List, Optional
from fastapi import APIRouter, status, Depends, HTTPException, File, UploadFile, Form
from sqlalchemy.orm import Session

from app.databases.db import get_db
from app.schemas.booking_schemas.location import LocationBase, LocationCreate, LocationRead, LocationUpdate
from app.services.Booking_Service.location_services import LocationServices
from app.utils.response import sanitize_error_message, ErrorCode

location_route = APIRouter()

@location_route.post("/", response_model=LocationRead)
async def create_location_endpoint(
    location_name: str = Form(...),
    is_popular: bool = Form(False),
    cover_image: Optional[UploadFile] = File(None), 
    db: Session = Depends(get_db)
    ):

    service = LocationServices(db)
    try: 
        return service.create_location(
            location_name=location_name,
            is_popular=is_popular,
            cover_image=cover_image
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create location")
        )
    
@location_route.get("/", response_model=List[LocationRead])
async def get_location_endpoint(db: Session = Depends(get_db)):
    service = LocationServices(db)
    return service.get_all_location()

@location_route.get("/{location_id}", response_model=LocationRead)
async def get_location_by_id_endpoint(location_id: int, db: Session = Depends(get_db)):
    service = LocationServices(db)
    return service.get_location_by_id(location_id)


@location_route.put("/{location_id}", response_model=LocationRead)
async def update_location_endpoint(
    location_id: int,
    location_name: Optional[str] = Form(None),
    is_popular: Optional[bool] = Form(None),
    cover_image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):

    service = LocationServices(db)

    try: 
        return service.update_location(
            location_id=location_id,
            location_name=location_name,
            is_popular=is_popular,
            cover_image=cover_image
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Location not found"
        )
    

@location_route.delete("/{location_id}", response_model=LocationRead)
async def delete_location_endpoint(location_id: int, db: Session = Depends(get_db)):

    service = LocationServices(db)

    try:
        return service.delete_location(location_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Location not found"
        )
