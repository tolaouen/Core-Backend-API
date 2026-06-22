from typing import Annotated, List

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.databases.db import get_db
from app.schemas.Ecommerce.product_image import ProductImageResponse
from app.services.Ecommerce.product_image_services import ProductImageServices
from app.utils.helpers import normalize_upload_files
from app.utils.response import sanitize_error_message

product_image_route = APIRouter()


@product_image_route.post("/", response_model=ProductImageResponse)
async def create_product_image_endpoint(
    product_id: Annotated[int, Form(description="Product ID to attach images to")],
    sub_image: Annotated[
        List[UploadFile],
        File(description="Upload 1 or more images (use the same field name for each file)"),
    ],
    db: Session = Depends(get_db),
):
    service = ProductImageServices(db)
    uploads = normalize_upload_files(sub_image)
    if not uploads:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message("At least one image is required.", "Failed to create product image"),
        )
    try:
        return await service.upload_product_images(product_id=product_id, sub_images=uploads)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create product image"),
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
            detail=sanitize_error_message("Product image not found", "Failed to retrieve product image"),
        )
    return product_image


@product_image_route.patch("/{product_image_id}", response_model=ProductImageResponse)
async def update_product_image_endpoint(
    product_image_id: int,
    sub_image: Annotated[
        List[UploadFile],
        File(description="Upload 1 or more images to append"),
    ],
    db: Session = Depends(get_db),
):
    service = ProductImageServices(db)
    uploads = normalize_upload_files(sub_image)
    if not uploads:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message("At least one image is required.", "Failed to update product image"),
        )
    try:
        return await service.append_product_images(product_image_id, uploads)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to update product image"),
        )


@product_image_route.delete("/{product_image_id}", response_model=ProductImageResponse)
async def delete_product_image_endpoint(product_image_id: int, db: Session = Depends(get_db)):
    service = ProductImageServices(db)
    try:
        return service.delete_product_image(product_image_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to delete product image"),
        )
