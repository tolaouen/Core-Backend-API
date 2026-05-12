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

        exist_location = self.db.query(Location).filter(Location.id == resort_data.location_id).first()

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
    