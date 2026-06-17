from fastapi import APIRouter, Depends, HTTPException, status, File, UploadFile, Form
from sqlalchemy.orm import Session
from typing import List, Optional
from app.databases.db import get_db

from app.services.Contruction_Services.banner_services import BannerServices
from app.schemas.contruction_tools.banners import BannerRead, BannerBase

banner_route = APIRouter()

@banner_route.post("/", response_model=BannerRead)
async def create_banner_enpoint(        
    title: str = Form(...),
    description: str = Form(...),
    banner_image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    service = BannerServices(db)
    try:
        return await service.create_banner(
            title=title,
            description=description,
            banner_image=banner_image
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"title is require and description require.{str(e)}"
        )

@banner_route.get("/", response_model=List[BannerRead])
async def read_banner_endpoint(db: Session = Depends(get_db)):
    service = BannerServices(db)
    return service.get_banner()

@banner_route.get("/{banner_id}", response_model=BannerRead)
async def read_banner_id_endpoint(banner_id: int, db: Session = Depends(get_db)):
    service = BannerServices(db)
    banner = service.get_banner_id(banner_id)

    if not banner:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = "Banner not found."
        )

    return banner


@banner_route.patch("/{banner_id}", response_model=BannerRead)
async def update_banner_endpoint(
    banner_id: int, 
    title: Optional[str]=Form(None),
    description: Optional[str]=Form(None),
    banner_image: Optional[UploadFile]=File(None),
    db: Session = Depends(get_db)
):
    service = BannerServices(db)
    try:
        return await service.update_banner(
            banner_id=banner_id,
            title=title,
            description=description,
            banner_image=banner_image
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_BAD_REQUEST,
            detail=f"Failed update banner image. {str(e)}"
        )
    
@banner_route.delete("/{banner_id}", response_model=BannerRead)
async def delete_banner_endpoint(banner_id: int, db:Session = Depends(get_db)):
    service = BannerServices(db)

    try: 
        return service.delete_banner(banner_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_BAD_REQUEST,
            detail=f"Failed to delete banner image. {str(e)}"
        )
    


