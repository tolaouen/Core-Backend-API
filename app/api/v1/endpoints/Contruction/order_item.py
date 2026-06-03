from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.databases.db import get_db
from app.schemas.contruction_tools.order_items import OrderItemCreate, OrderItemUpdate, OrderItemResponse
from app.services.Contruction_Services.order_item_services import OrderItemServices
from app.utils.response import sanitize_error_message, ErrorCode

order_item_route = APIRouter()

@order_item_route.post("/", response_model=OrderItemResponse)
async def create_order_item_endpoint(item_data: OrderItemCreate, db: Session = Depends(get_db)):
    service = OrderItemServices(db)
    try:
        return service.create_item(item_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create order item")
        )

@order_item_route.get("/", response_model=List[OrderItemResponse])
async def get_order_items_endpoint(db: Session = Depends(get_db)):
    service = OrderItemServices(db)
    return service.get_all_item()

@order_item_route.get("/{item_id}", response_model=OrderItemResponse)
async def get_order_item_endpoint(item_id: int, db: Session = Depends(get_db)):
    service = OrderItemServices(db)
    item = service.get_item_by_id(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=sanitize_error_message("Order item not found", "Failed to retrieve order item")
        )
    return item

@order_item_route.patch("/{item_id}", response_model=OrderItemResponse)
async def update_order_item_endpoint(item_id: int, item_data: OrderItemUpdate, db: Session = Depends(get_db)):
    service = OrderItemServices(db)
    try:
        return service.update_item(item_id, item_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to update order item")
        )

@order_item_route.delete("/{item_id}", response_model=OrderItemResponse)
async def delete_order_item_endpoint(item_id: int, db: Session = Depends(get_db)):
    service = OrderItemServices(db)
    try:
        return service.delete_item(item_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to delete order item")
        )