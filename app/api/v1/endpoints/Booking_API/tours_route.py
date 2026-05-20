from fastapi import APIRouter, status, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from app.services.Booking_Service.tour_services import TourServices
from app.schemas.booking_schemas.tour import TourBase, TourCreate, TourUpdate, TourRead
from app.databases.db import get_db
from app.utils.response import sanitize_error_message, ErrorCode

tour_route = APIRouter()

@tour_route.post("/", response_model=TourRead, status_code=status.HTTP_201_CREATED)
async def create_tour_endpoint(tour_data: TourCreate, db: Session = Depends(get_db)):

    service = TourServices(db)
    try: 
        return service.create_tour(tour_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create tour")
        )
    
@tour_route.get("/", response_model=List[TourRead], status_code=status.HTTP_200_OK)
async def get_all_tour_endpoint(db: Session = Depends(get_db)):
    service = TourServices(db)

    return service.get_all_tour()

@tour_route.get("/{tour_id}", response_model=TourRead, status_code=status.HTTP_200_OK)
async def get_tour_by_id_endpoint(tour_id: int, db: Session = Depends(get_db)):
    
    service = TourServices(db)
    try: 
        return service.get_tour_by_id(tour_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tour not found"
        )
    

@tour_route.put("/{tour_id}", response_model=TourRead, status_code=status.HTTP_200_OK)
async def update_tour_endpoint(tour_id: int, tour_data: TourUpdate, db: Session = Depends(get_db)):
    service = TourServices(db)

    try: 
        return service.update_tour(tour_id, tour_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tour not found"
        )
    
@tour_route.delete("/{tour_id}", response_model=TourRead, status_code=status.HTTP_200_OK)
async def delete_tour_endpoint(tour_id: int, db: Session = Depends(get_db)):
    
    service = TourServices(db)

    try: 
        return service.delete_tour(tour_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tour not found"
        )
    
