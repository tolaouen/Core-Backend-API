from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.databases.db import get_db
from app.schemas.contruction_tools.categories import CategoryCreate, CategoryResponse, CategoryUpdate, CategoryWithRelationsResponse
from app.services.Contruction_Services.categories_services import CategoryServices
from app.utils.response import sanitize_error_message, ErrorCode

category_route = APIRouter()
@category_route.post("/", response_model=CategoryResponse)
async def create_category_endpoint(category_data: CategoryCreate, db: Session = Depends(get_db)):
    service = CategoryServices(db)
    try:
        return service.create_category(category_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create category")
        )
    
@category_route.get("/", response_model=List[CategoryResponse])
async def get_categories_endpoint(db: Session = Depends(get_db)):
    service = CategoryServices(db)
    return service.get_all_category()   

@category_route.get("/{category_id}", response_model=CategoryWithRelationsResponse)
async def get_category_endpoint(category_id: int, db: Session = Depends(get_db)):
    service = CategoryServices(db)
    category = service.get_category_by_id(category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=sanitize_error_message("Category not found", "Failed to retrieve category")
        )
    return service.serialize_category_with_products(category)

@category_route.patch("/{category_id}", response_model=CategoryResponse)
async def update_category_endpoint(category_id: int, category_data: CategoryUpdate, db: Session = Depends(get_db)):
    service = CategoryServices(db)
    try:
        return service.update_category(category_id, category_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to update category")
        )

@category_route.delete("/{category_id}", response_model=CategoryResponse)
async def delete_category_endpoint(category_id: int, db: Session = Depends(get_db)):
    service = CategoryServices(db)
    try:
        return service.delete_category(category_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to delete category")
        )