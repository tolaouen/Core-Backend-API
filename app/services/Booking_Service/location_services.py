from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
from fastapi import UploadFile
from app.models.booking_models.locations import Location
from app.schemas.booking_schemas.location import LocationBase, LocationCreate, LocationUpdate, LocationRead
import base64

class LocationServices:

    def __init__(self, db: Session):
        self.db = db

    def get_all_location(self) -> List[Location]:
        return self.db.query(Location).all()
    
    def get_location_by_id(self, location_id: int) -> Optional[Location]:
        return self.db.query(Location).filter(Location.id == location_id).first()
    
    def _read_image_as_base64(self, file: UploadFile) -> str:
        """Read an UploadFile and return its content as a base64-encoded string."""
        raw = file.file.read()
        encoded = base64.b64encode(raw).decode("utf-8")
        return f"data:{file.content_type};base64,{encoded}"

    def create_location(
        self, 
        location_name: str,
        is_popular: bool,
        cover_image: Optional[UploadFile] = None
    ) -> Location:

        image_str = ""
        if cover_image is not None:
            image_str = self._read_image_as_base64(cover_image)

        new_location = Location(
           location_name = location_name,
           is_popular = is_popular,
           cover_image = image_str
        )

        self.db.add(new_location)
        try: 
            self.db.commit()
            self.db.refresh(new_location)
        except IntegrityError: 
            self.db.rollback()
            raise ValueError("Location could not be created due to duplicate or invalid data.")
        return new_location
    
    def update_location(
        self, location_id: int,
        location_name: Optional[str] = None,
        is_popular: Optional[bool] = None,
        cover_image: Optional[UploadFile] = None
        ) -> Location:

        db_location = self.get_location_by_id(location_id)
        if not db_location:
           raise ValueError(f"Location with ID: {location_id} not found")
        
        if cover_image is not None:
            db_location.cover_image = self._read_image_as_base64(cover_image)

        update_fields = {
            "location_name": location_name,
            "is_popular": is_popular,
        }

        for field, value in update_fields.items():
            if value is not None:
                setattr(db_location, field, value)

        self.db.commit()
        self.db.refresh(db_location)
        return db_location

    def delete_location(self, location_id: int) -> Optional[Location]:
        db_location = self.get_location_by_id(location_id)

        if not db_location:
            raise ValueError(f"Location with ID: {location_id} not found")
        
        self.db.delete(db_location)
        self.db.commit()
        return db_location