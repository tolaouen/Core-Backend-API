from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from typing import List, Optional
from fastapi import UploadFile
from app.models.booking_models.resorts import Resort
from app.models.booking_models.locations import Location
import base64


class ResortServices:
    def __init__(self, db: Session):
        self.db = db

    def get_all_resort(self) -> List[Resort]:
        return self.db.query(Resort).all()

    def get_resort_by_id(self, resort_id: int) -> Optional[Resort]:
        return self.db.query(Resort).filter(Resort.id == resort_id).first()

    def _read_image_as_base64(self, file: UploadFile) -> str:
        """Read an UploadFile and return its content as a base64-encoded string."""
        raw = file.file.read()
        encoded = base64.b64encode(raw).decode("utf-8")
        return f"data:{file.content_type};base64,{encoded}"

    def create_resort(
        self,
        name: str,
        phone: str,
        full_price: float,
        discount: float,
        wifi_status: bool,
        parking: bool,
        time_open: str,
        time_close: str,
        status: str,
        location_id: int,
        cover_image: Optional[UploadFile] = None,
    ) -> Resort:

        exist_location = self.db.query(Location).filter(Location.id == location_id).first()
        if not exist_location:
            raise ValueError(f"Location {location_id} does not exist")

        # Read uploaded file into base64 string, or use an empty string when no file is provided.
        image_str = ""
        if cover_image is not None:
            image_str = self._read_image_as_base64(cover_image)

        new_resort = Resort(
            name=name,
            phone=phone,
            cover_image=image_str,
            full_price=full_price,
            discount=discount,
            wifi_status=wifi_status,
            parking=parking,
            time_open=time_open,
            time_close=time_close,
            status=status,
            location_id=location_id,
        )

        self.db.add(new_resort)
        try:
            self.db.commit()
            self.db.refresh(new_resort)
        except IntegrityError:
            self.db.rollback()
            raise ValueError("Resort could not be created due to duplicate or invalid data.")
        return new_resort

    def update_resort(
        self,
        resort_id: int,
        name: Optional[str] = None,
        phone: Optional[str] = None,
        full_price: Optional[float] = None,
        discount: Optional[float] = None,
        wifi_status: Optional[bool] = None,
        parking: Optional[bool] = None,
        time_open: Optional[str] = None,
        time_close: Optional[str] = None,
        status: Optional[str] = None,
        cover_image: Optional[UploadFile] = None,
    ) -> Resort:

        db_resort = self.get_resort_by_id(resort_id)
        if not db_resort:
            raise ValueError(f"Resort {resort_id} doesn't exist.")

        # Update cover image if a new file is uploaded
        if cover_image is not None:
            db_resort.cover_image = self._read_image_as_base64(cover_image)

        # Update text fields
        update_fields = {
            "name": name,
            "phone": phone,
            "full_price": full_price,
            "discount": discount,
            "wifi_status": wifi_status,
            "parking": parking,
            "time_open": time_open,
            "time_close": time_close,
            "status": status,
        }
        for field, value in update_fields.items():
            if value is not None:
                setattr(db_resort, field, value)

        self.db.commit()
        self.db.refresh(db_resort)
        return db_resort

    def delete_resort(self, resort_id: int) -> Resort:

        db_resort = self.get_resort_by_id(resort_id)
        if not db_resort:
            raise ValueError(f"Resort {resort_id} not found.")

        self.db.delete(db_resort)
        self.db.commit()
        return db_resort
