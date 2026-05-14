from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.booking_models.tours import Tour
from app.models.booking_models.resorts import Resort
from app.schemas.booking_schemas.tour import TourRead, TourUpdate, TourCreate, TourBase


class TourServices:
    def __init__(self, db: Session):
        self.db = db

    def get_all_tour(self) -> List[Tour]:
        return self.db.query(Tour).all()
    
    def get_tour_by_id(self, tour_id: int) -> Optional[Tour]:
        return self.db.query(Tour).filter(Tour.id == tour_id).first()

    def create_tour(self, tour_data: TourCreate) -> Optional[Tour]:

        exist_resort = self.db.query(Resort).filter(Resort.id == tour_data.resort_id)

        if not exist_resort:
            raise ValueError(f"The Tour {tour_data.resort_id} doesn't exist.")
        
        new_tour = Tour(
            resort_id = tour_data.resort_id,
            tour_type = tour_data.tour_type,
            name = tour_data.name,
            description = tour_data.description
        )

        self.db.add(new_tour)
        self.db.commit()
        self.db.refresh(new_tour)

        return new_tour

    def update_tour(self, tour_data: TourUpdate, tour_id: int) -> Optional[Tour]:

        db_tour = self.get_tour_by_id(tour_id)

        if not db_tour:
            raise ValueError("The Tour doesn't exist")
        
        if tour_data.tour_type is not None:
            db_tour.tour_type = tour_data.tour_type

        if tour_data.name is not None:
            db_tour.name = tour_data.name

        if tour_data.description is not None:
            db_tour.description = tour_data.description

        self.db.commit()
        self.db.refresh(db_tour)
        return db_tour
    
    def delete_tour(self, tour_id: int) -> Optional[Tour]:

        db_tour = self.get_tour_by_id(tour_id)

        if not db_tour:
            raise ValueError("The Tour doesn't exist")
        
        self.db.delete(db_tour)
        self.db.commit()
        return db_tour