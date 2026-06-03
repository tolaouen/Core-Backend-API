from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.databases.db import get_db
from app.schemas.contruction_tools.product_image import ProductImageCreate, ProductImageUpdate, ProductImageResponse
from app.services.Contruction_Services.product_image_services import ProductImageServices   
from app.utils.response import sanitize_error_message, ErrorCode

product_image_route = APIRouter()
@product_image_route.post("/", response_model=ProductImageResponse)
async def create_product_image_endpoint(product_image_data: ProductImageCreate, db: Session = Depends(get_db)):
    service = ProductImageServices(db)
    try:
        return service.create_product_image(product_image_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create product image")
        )   
    
@product_image_route.get("/", response_model=List[ProductImageResponse])
async def get_product_images_endpoint(db: Session = Depends(get_db)):
    service = ProductImageServices(db)
    return service.get_all_product_image()

@product_image_route.get("/{product_image_id}", response_model=ProductImageResponse)
async def get_product_image_endpoint(product_image_id: int, db: Session = Depends(get_db)):
    service = ProductImageServices(db)
    product_image = service.get_product_image_by_id(product_image_id)
    if not product_image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=sanitize_error_message("Product image not found", "Failed to retrieve product image")
        )
    return product_image

@product_image_route.patch("/{product_image_id}", response_model=ProductImageResponse)
async def update_product_image_endpoint(product_image_id: int, product_image_data: ProductImageUpdate, db: Session = Depends(get_db)):
    service = ProductImageServices(db)
    try:
        return service.update_product_image(product_image_id, product_image_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to update product image")
        )   

@product_image_route.delete("/{product_image_id}", response_model=ProductImageResponse)
async def delete_product_image_endpoint(product_image_id: int, db: Session = Depends(get_db)):
    service = ProductImageServices(db)
    try:
        return service.delete_product_image(product_image_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to delete product image")
        )
    
    