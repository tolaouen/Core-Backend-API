from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.booking_models.resorts import Resort
from app.models.booking_models.locations import Location
from app.schemas.booking_schemas.resort import ResortBase, ResortCreate, ResortUpdate, ResortRead

class ResortServices:
    def __init__(self, db: Session):
        self.db = db

    def get_all_resort(self) -> List[Resort]:
        return self.db.query(Resort).all()
    
    def get_resort_by_id(self, resort_id: int) -> Optional[Resort]:
        return self.db.query(Resort).filter(Resort.id == resort_id).first()
    
    def create_resort(self, resort_data: ResortCreate) -> Optional[Resort]:

        exist = self.db.query(Resort).filter(Resort.name == resort_data.name).first()
        exist_location = self.db.query(Location).filter(Location.id == resort_data.location_id).first()
        if not exist:
            raise ValueError(f"Tour {resort_data.name} already exist")
        if not exist_location:
            raise ValueError(f"Tour Location {resort_data.id} does not exist")

        new_resort = Resort(
            name = resort_data.name,
            phone = resort_data.phone,
            cover_image = resort_data.cover_image,
            full_price = resort_data.full_price,
            discount = resort_data.discount,
            wifi_status = resort_data.wifi_status,
            parking = resort_data.parking,
            time_open = resort_data.time_open,
            time_close = resort_data.time_close,
            status = resort_data.time_close,
            location_id = resort_data.location_id
        )

        self.db.add(new_resort)
        self.db.commit()
        self.db.refresh(new_resort)
        return new_resort
    
    def update_resort(self, resort_id: int, resort_data: ResortUpdate) -> Optional[Resort]:

        db_resort = self.get_resort_by_id(resort_id)

        if not db_resort:
            raise ValueError(f"Resort {resort_data.id} doesn't exist.")

        if resort_data.name is not None:
            db_resort.name = resort_data.name
        if resort_data.phone is not None:
            db_resort.phone = resort_data.phone
        if resort_data.cover_image is not None:
            db_resort.cover_image = resort_data.cover_image
        if resort_data.full_price is not None:
            db_resort.full_price = resort_data.full_price
        if resort_data.discount is not None:
            db_resort.discount = resort_data.discount
        if resort_data.wifi_status is not None:
            db_resort.wifi_status = resort_data.wifi_status
        if resort_data.parking is not None:
            db_resort.parking = resort_data.parking
        if resort_data.time_open is not None:
            db_resort.time_open = resort_data.time_open
        if resort_data.time_close is not None:
            db_resort.time_close = resort_data.time_close
        if resort_data.status is not None:
            db_resort.status = resort_data.status

        self.db.commit()
        self.db.refresh(db_resort)
        return db_resort
    
    def delete_resort(self, resort_id: int) -> Optional[Resort]:

        db_resort = self.get_resort_by_id(resort_id)
        if not db_resort:
            raise ValueError(f"Resort {resort_id} doesn't found.")
        
        self.db.delete(db_resort)
        self.db.commit()
        return db_resort


