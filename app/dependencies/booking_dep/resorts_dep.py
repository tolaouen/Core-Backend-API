from fastapi import Form, Depends
from typing import Optional, List
from fastapi import UploadFile, File
from app.schemas.booking_schemas.resort import ResortCreate, ResortUpdate

def resort_create_form(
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
) -> ResortCreate:                      
    return ResortCreate(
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

def resort_update_form(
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
) -> ResortUpdate:                       
    return ResortUpdate(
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
