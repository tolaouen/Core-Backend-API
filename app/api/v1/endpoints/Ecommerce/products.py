from typing import List, Optional, Union
from fastapi import APIRouter, status, Depends, HTTPException, File, UploadFile, Form
from sqlalchemy.orm import Session

from app.databases.db import get_db
from app.schemas.Ecommerce.products import ProductBase, ProductCreate, ProductUpdate, ProductWithRelationsResponse
from app.services.Ecommerce.product_services import ProductServices
from app.utils.response import sanitize_error_message, ErrorCode


product_route = APIRouter()
@product_route.post("/", response_model=ProductWithRelationsResponse)
async def create_product_endpoint(
    name: str = Form(...),
    price: float = Form(...),
    is_rating: float = Form(...),
    code: str = Form(...),
    description: str = Form(...),
    stock: int = Form(...),
    is_popular: int = Form(...),
    category_id: int = Form(...),
    size: Union[str, List[str]] = Form(...),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    from app.utils.helpers import parse_form_array
    parsed_size = parse_form_array(size)
    service = ProductServices(db)
    try:
        return await service.create_product(
            name=name,
            code=code,
            description=description,
            price=price,
            is_rating=is_rating,
            stock=stock,
            is_popular=is_popular,
            category_id=category_id,
            size=parsed_size,
            image=image
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create product")
        )

@product_route.get("/", response_model=List[ProductWithRelationsResponse])
async def get_products_endpoint(db: Session = Depends(get_db)):
    service = ProductServices(db)
    return service.get_all_product()

@product_route.get("/{product_id}", response_model=ProductWithRelationsResponse)
async def get_product_endpoint(product_id: int, db: Session = Depends(get_db)):
    service = ProductServices(db)
    product = service.get_product_by_id(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=sanitize_error_message("Product not found", "Failed to retrieve product")
        )
    return product

@product_route.put("/{product_id}", response_model=ProductWithRelationsResponse)
async def update_product_endpoint(
    product_id: int,
    name: Optional[str] = Form(None),
    code: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    price: Optional[float] = Form(None),
    is_rating: Optional[float] = Form(None),
    is_popular: Optional[bool] = Form(False),
    stock: Optional[int] = Form(None),
    category_id: Optional[int] = Form(None),
    size: Optional[Union[str, List[str]]] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    from app.utils.helpers import parse_form_array
    parsed_size = parse_form_array(size) if size is not None else None
    service = ProductServices(db)
    try:
        return await service.update_product(
            product_id=product_id,
            name=name,
            code=code,
            description=description,
            price=price,
            is_rating=is_rating,
            is_popular=is_popular,
            stock=stock,
            category_id=category_id,
            size=parsed_size,
            image=image
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to update product")
        ) 

@product_route.patch("/{product_id}", response_model=ProductWithRelationsResponse)
async def patch_product_endpoint(
    product_id: int,
    name: Optional[str] = Form(None),
    code: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    price: Optional[float] = Form(None),
    is_rating: Optional[float] = Form(None),
    stock: Optional[int] = Form(None),
    is_popular: Optional[bool] = Form(False),
    category_id: Optional[int] = Form(None),
    size: Optional[Union[str, List[str]]] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    from app.utils.helpers import parse_form_array
    parsed_size = parse_form_array(size) if size is not None else None
    service = ProductServices(db)
    try:
        return await service.update_product(
            product_id=product_id,
            name=name,
            code=code,
            description=description,
            price=price,
            is_rating=is_rating,
            is_popular=is_popular,
            stock=stock,
            size=parsed_size,
            category_id=category_id,
            image=image
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to update product")
        ) 

@product_route.delete("/{product_id}", response_model=ProductWithRelationsResponse)
async def delete_product_endpoint(product_id: int, db: Session = Depends(get_db)):
    service = ProductServices(db)
    try:
        return service.delete_product(product_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to delete product")
        )

