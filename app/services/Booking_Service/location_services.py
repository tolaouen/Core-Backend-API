from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.booking_models.locations import Location
from app.schemas.booking_schemas.location import LocationBase, LocationCreate, LocationUpdate, LocationRead


class LocationServices:

    def __init__(self, db: Session):
        self.db = db

    def get_all_location(self) -> List[Location]:
        return self.db.query(Location).all()
    
    def get_location_by_id(self, location_id: int) -> Optional[Location]:
        return self.db.query(Location).filter(Location.id == location_id).first()
    
    def create_location_by_id(self, location_data: LocationCreate) -> Optional[Location]:

        new_location = Location(
            location_name = location_data.location_name,
            is_popular = location_data.is_popular,
            cover_image = location_data.cover_image
        )

        self.db.add(new_location)
        self.db.commit()
        self.db.refresh(new_location)
        return new_location
    
    def update_location(self, location_id: int, location_data: LocationUpdate) -> Optional[Location]:

        db_location = self.get_location_by_id(location_id)
        if not db_location:
            raise ValueError(f"The Location {location_data.id} doesn't exist")
        
        if location_data.location_name is not None:
            db_location.location_name = location_data.location_name

        if location_data.is_popular is not None:
            db_location.is_popular = location_data.is_popular

        if location_data.cover_image is not None:
            db_location.cover_image = location_data.cover_image

        self.db.commit()
        self.db.refresh(db_location)
        return db_location

    def delete_location(self, location_id: int) -> Optional[Location]:
        db_location = self.get_location_by_id(location_id)

        if not db_location:
            return None
        
        self.db.delete(db_location)
        self.db.commit()
        return db_location