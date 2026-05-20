from fastapi import APIRouter, HTTPException, Depends, File, UploadFile, Form, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.services.Booking_Service.resort_services import ResortServices
from app.schemas.booking_schemas.resort import ResortRead
from app.databases.db import get_db
from app.utils.response import sanitize_error_message, ErrorCode

resort_route = APIRouter()


@resort_route.post("/", response_model=ResortRead, status_code=status.HTTP_201_CREATED)
async def create_resort_endpoint(
    name: str = Form(...),
    phone: str = Form(...),
    full_price: float = Form(...),
    discount: float = Form(...),
    wifi_status: bool = Form(False),
    parking: bool = Form(False),
    time_open: str = Form(...),
    time_close: str = Form(...),
    status: str = Form(...),
    location_id: int = Form(...),
    cover_image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
):
    service = ResortServices(db)

    try:
        return service.create_resort(
            name=name,
            phone=phone,
            full_price=full_price,
            discount=discount,
            wifi_status=wifi_status,
            parking=parking,
            time_open=time_open,
            time_close=time_close,
            status=status,
            location_id=location_id,
            cover_image=cover_image,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create resort"),
        )


@resort_route.get("/", response_model=List[ResortRead], status_code=status.HTTP_200_OK)
async def get_resort_endpoint(db: Session = Depends(get_db)):
    service = ResortServices(db)
    return service.get_all_resort()


@resort_route.get("/{resort_id}", response_model=ResortRead, status_code=status.HTTP_200_OK)
async def get_resort_by_id_endpoint(resort_id: int, db: Session = Depends(get_db)):
    service = ResortServices(db)
    resort = service.get_resort_by_id(resort_id)
    if not resort:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resort not found",
        )
    return resort


@resort_route.put("/{resort_id}", response_model=ResortRead, status_code=status.HTTP_200_OK)
async def update_resort_endpoint(
    resort_id: int,
    name: Optional[str] = Form(None),
    phone: Optional[str] = Form(None),
    full_price: Optional[float] = Form(None),
    discount: Optional[float] = Form(None),
    wifi_status: Optional[bool] = Form(None),
    parking: Optional[bool] = Form(None),
    time_open: Optional[str] = Form(None),
    time_close: Optional[str] = Form(None),
    status: Optional[str] = Form(None),
    cover_image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
):
    service = ResortServices(db)

    try:
        return service.update_resort(
            resort_id=resort_id,
            name=name,
            phone=phone,
            full_price=full_price,
            discount=discount,
            wifi_status=wifi_status,
            parking=parking,
            time_open=time_open,
            time_close=time_close,
            status=status,
            cover_image=cover_image,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resort not found",
        )


@resort_route.delete("/{resort_id}", response_model=ResortRead, status_code=status.HTTP_200_OK)
async def delete_resort_endpoint(resort_id: int, db: Session = Depends(get_db)):
    service = ResortServices(db)

    try:
        return service.delete_resort(resort_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resort not found",
        )