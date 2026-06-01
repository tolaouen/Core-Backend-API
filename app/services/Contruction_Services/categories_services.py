from sqlalchemy.orm import Session
from typing import List, Optional 
from app.models.contruction_tools.categories import Categories
from app.schemas.contruction_tools.categories import CategoryBase, CategoryCreate, CategoryResponse, CategoryUpdate, CategoryWithRelationsResponse

class CategoryServices:
    def __init__(self, db: Session):
        self.db = db

    def get_all_category(self) -> List[Categories]:
        return self.db.query(Categories).all()
    
    def get_category_by_id(self, category_id: int) -> Optional[Categories]:
        return self.db.query(Categories).filter(Categories.id == category_id).first()
    
    def create_category(self, category_data: CategoryCreate) -> Optional[Categories]:

        new_category = Categories(
            name = category_data.name,
            description = category_data.description,
        )

        self.db.add(new_category)
        self.db.commit()
        self.db.refresh(new_category)

        return new_category

    def update_category(self, category_data: CategoryUpdate, category_id: int) -> Optional[Categories]:

        db_category = self.get_category_by_id(category_id)

        if not db_category:
            raise ValueError("Category not found.")
        
        if category_data.name is not None:
            db_category.name = category_data.name

        if category_data.description is not None:
            db_category.description = category_data.description

        self.db.commit()
        self.db.refresh(db_category)

        return db_category
    
    def delete_category(self, category_id: int) -> Optional[Categories]:

        db_category = self.get_category_by_id(category_id)

        if not db_category:
            raise ValueError("Category not found.")
        
        self.db.delete(db_category)
        self.db.commit()

        return db_category
