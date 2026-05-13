from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.booking_models.booking import Booking
from app.models.booking_models.resorts import Resort
from app.models.booking_models.tours import Tour
from app.schemas.booking_schemas.booking import BookingCreate, BookingUpdate, BookingRead, BookingBase


class BookingService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_bookings(self) -> List[Booking]:
        return self.db.query(Booking).all()
    
    def get_booking_by_id(self, booking_id: int) -> Optional[Booking]:
        return self.db.query(Booking).filter(Booking.id == booking_id).first()
    
    def create_booking(self, booking_data: BookingCreate) -> Optional[Booking]:
        exist_resort = self.db.query(Resort).filter(Resort.id == booking_data.resort_id).first()
        exist_tour = self.db.query(Tour).filter(Tour.id == booking_data.tour_id).first()

        if not exist_resort:
            raise ValueError(f"Resort booking {booking_data.id} does not exist.")
        
        if not exist_tour:
            raise ValueError(f"Tour booking {booking_data.id} does not exist")
        
        new_booking = Booking(
            resort_id = booking_data.resort_id,
            tour_id = booking_data.tour_id,
            payment_status = booking_data.payment_status,
            booking_day = booking_data.booking_day,
        )

        self.db.add(new_booking)
        self.db.commit()
        self.db.refresh(new_booking)

        return new_booking
    
    def update_booking(self, booking_id: int, booking_data: BookingUpdate) -> Optional[Booking] :
        
        db_booking = self.get_booking_by_id(booking_id)

        if not db_booking:
            raise ValueError("Booking not Found")

        if booking_data.booking_day is not None:
            db_booking.booking_day = booking_data.booking_day

        if booking_data.payment_status is not None: 
            db_booking.payment_status = booking_data.payment_status

        self.db.commit()
        self.db.refresh(db_booking)
        return db_booking
    
    def delete_booking(self, booking_id: int) -> Optional[Booking]:

        db_booking = self.get_booking_by_id(booking_id)

        if not db_booking:
            raise ValueError("Booking not Found")
        
        self.db.delete(db_booking)
        self.db.commit()
        return db_booking
            