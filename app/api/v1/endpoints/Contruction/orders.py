from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.databases.db import get_db
from app.schemas.contruction_tools.orders import OrderCreate, OrderResponse, OrderUpdate
from app.services.Contruction_Services.order_services import OrderServices
from app.utils.response import sanitize_error_message, ErrorCode

order_route = APIRouter()

@order_route.post("/", response_model=OrderResponse)
async def create_order_endpoint(order_data: OrderCreate, db: Session = Depends(get_db)):
    service = OrderServices(db)
    try:
        return service.create_order(order_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create order")
        )
@order_route.get("/", response_model=List[OrderResponse])
async def get_orders_endpoint(db: Session = Depends(get_db)):
    service = OrderServices(db)
    return service.get_all_order()

@order_route.get("/{order_id}", response_model=OrderResponse)
async def get_order_endpoint(order_id: int, db: Session = Depends(get_db)):
    service = OrderServices(db)
    order = service.get_order_by_id(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=sanitize_error_message("Order not found", "Failed to retrieve order")
        )
    return order

@order_route.patch("/{order_id}", response_model=OrderResponse)
async def update_order_endpoint(order_id: int, order_data: OrderUpdate, db: Session = Depends(get_db)):
    service = OrderServices(db)
    try:
        return service.update_order(order_id, order_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to update order")
        )

@order_route.delete("/{order_id}", response_model=OrderResponse)
async def delete_order_endpoint(order_id: int, db: Session = Depends(get_db)):
    service = OrderServices(db)
    try:
        return service.cancel_order(order_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to delete order")
        )