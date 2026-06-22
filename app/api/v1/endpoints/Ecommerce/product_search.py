from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.databases.db import get_db
from app.schemas.Ecommerce.products import ProductResponse
from app.services.Ecommerce.product_search_service import ProductSearchService

product_search_route = APIRouter()

@product_search_route.get("/", response_model=List[ProductResponse])
async def search_product_endpoint(
    query: str = None,
    db: Session = Depends(get_db)
):
    service = ProductSearchService(db)

    products = service.search_product(query)

    if query and len(products) == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No Product found"
        )
    
    return products