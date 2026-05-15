from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.databases.db import get_db
from app.services.Booking_Service.booking_services import BookingService
from app.schemas.booking_schemas.booking import BookingRead, BookingCreate, BookingUpdate
from app.utils.response import sanitize_error_message, ErrorCode

booking_route = APIRouter()

@booking_route.post("/", response_model=BookingRead)
async def create_booking_endpoint(booking_data: BookingCreate, db: Session = Depends(get_db)):

    service = BookingService(db)

    try:
        return service.create_booking(booking_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create booking")
        )
    

@booking_route.get("/", response_model=List[BookingRead])
async def get_all_booking_endpoint(db: Session = Depends(get_db)):

    service = BookingService(db)
    return service.get_all_bookings()

@booking_route.get("/{booking_id}", response_model=BookingRead)
async def get_booking_by_id_endpoint(booking_id: int, db: Session = Depends(get_db)):
    
    service = BookingService(db)

    try:
        return service.get_booking_by_id(booking_id, db)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )
    
@booking_route.put("/{booking_id}", response_model=BookingRead)
async def update_booking_endpoint(booking_id: int, booking_data: BookingUpdate, db: Session = Depends(get_db)):

    service = BookingService(db)

    try: 
        return service.update_booking(booking_id, booking_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )

@booking_route.delete("/{booking_id}", response_model=BookingRead)
async def delete_booking_endpoint(booking_id: int, db: Session = Depends(get_db)):

    service = BookingService(db)

    try: 
        return service.delete_booking(booking_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )