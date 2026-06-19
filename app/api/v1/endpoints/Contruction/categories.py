from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.databases.db import get_db
from app.schemas.contruction_tools.categories import CategoryCreate, CategoryResponse, CategoryUpdate, CategoryWithRelationsResponse
from app.services.Contruction_Services.categories_services import CategoryServices
from app.utils.response import sanitize_error_message, ErrorCode
from app.schemas.response.responses import ApiResponse

category_route = APIRouter()
@category_route.post("/", response_model=ApiResponse[CategoryResponse])
async def create_category_endpoint(category_data: CategoryCreate, db: Session = Depends(get_db)):
    service = CategoryServices(db)
    try:
        category = service.create_category(category_data)
        return ApiResponse(
            status="success",
            message="Category created successfully",
            data=category
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create category")
        )
    
@category_route.get("/", response_model=ApiResponse[List[CategoryResponse]])
async def get_categories_endpoint(db: Session = Depends(get_db)):
    service = CategoryServices(db)
    categories = service.get_all_category()
    return ApiResponse(
        status="success",
        message="Categories retrieved successfully",
        data=categories
    )

@category_route.get("/{category_id}", response_model=ApiResponse[CategoryWithRelationsResponse])
async def get_category_endpoint(category_id: int, db: Session = Depends(get_db)):
    service = CategoryServices(db)
    category = service.get_category_by_id(category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=sanitize_error_message("Category not found", "Failed to retrieve category")
        )
    category_with_relations = service.serialize_category_with_products(category)
    return ApiResponse(
        status="success",
        message="Category retrieved successfully",
        data=category_with_relations
    )

@category_route.patch("/{category_id}", response_model=ApiResponse[CategoryResponse])
async def update_category_endpoint(category_id: int, category_data: CategoryUpdate, db: Session = Depends(get_db)):
    service = CategoryServices(db)
    try:
        updated_category = service.update_category(category_id, category_data)
        return ApiResponse(
            status="success",
            message="Category updated successfully",
            data=updated_category
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to update category")
        )

@category_route.delete("/{category_id}", response_model=ApiResponse[CategoryResponse])
async def delete_category_endpoint(category_id: int, db: Session = Depends(get_db)):
    service = CategoryServices(db)
    try:
        deleted_category = service.delete_category(category_id)
        return ApiResponse(
            status="success",
            message="Category deleted successfully",
            data=deleted_category
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to delete category")
        )