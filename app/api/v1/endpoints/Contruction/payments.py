from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.databases.db import get_db
from app.schemas.contruction_tools.payments import PaymentCreate, PaymentResponse, PaymentUpdate
from app.services.Contruction_Services.payment_services import PaymentServices
from app.utils.response import sanitize_error_message, ErrorCode

payment_route = APIRouter()
@payment_route.post("/", response_model=PaymentResponse)
async def create_payment_endpoint(payment_data: PaymentCreate, db: Session = Depends(get_db)):
    service = PaymentServices(db)
    try:
        return service.create_payment(payment_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to create payment")
        )  

@payment_route.get("/", response_model=List[PaymentResponse])
async def get_payments_endpoint(db: Session = Depends(get_db)):
    service = PaymentServices(db)
    return service.get_all_payment()

@payment_route.get("/{payment_id}", response_model=PaymentResponse)
async def get_payment_endpoint(payment_id: int, db: Session = Depends(get_db)):
    service = PaymentServices(db)
    payment = service.get_payment_by_id(payment_id)
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=sanitize_error_message("Payment not found", "Failed to retrieve payment")
        )
    return payment

@payment_route.patch("/{payment_id}", response_model=PaymentResponse)
async def update_payment_endpoint(payment_id: int, payment_data: PaymentUpdate, db: Session = Depends(get_db)):
    service = PaymentServices(db)
    try:
        return service.update_payment(payment_id, payment_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to update payment")
        )
    
@payment_route.delete("/{payment_id}", response_model=PaymentResponse)
async def delete_payment_endpoint(payment_id: int, db: Session = Depends(get_db)):
    service = PaymentServices(db)
    try:
        return service.delete_payment(payment_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=sanitize_error_message(str(e), "Failed to delete payment")
        )
