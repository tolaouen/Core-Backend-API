from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from app.models.contruction_tools.categories import Categories
from app.schemas.contruction_tools.categories import CategoryCreate, CategoryUpdate


class CategoryServices:
    def __init__(self, db: Session):
        self.db = db

    def get_all_category(self) -> List[Categories]:
        return self.db.query(Categories).all()

    def get_category_by_id(self, category_id: int) -> Optional[Categories]:
        return (
            self.db.query(Categories)
            .options(joinedload(Categories.products))
            .filter(Categories.id == category_id)
            .first()
        )

    def serialize_category_with_products(self, category: Categories) -> dict:
        return {
            "id": category.id,
            "name": category.name,
            "description": category.description,
            "created_at": category.created_at,
            "products": [
                {
                    "id": product.id,
                    "code": product.code,
                    "name": product.name,
                    "price": product.price,
                    "description": product.description,
                    "stock": product.stock,
                    "image": product.image,
                    "category_id": product.category_id,
                    "created_at": product.created_at,
                }
                for product in category.products
            ],
        }

    def _check_duplicate_name(self, name: str, exclude_id: Optional[int] = None):
        """Raise ValueError if category name already exists."""
        query = self.db.query(Categories).filter(Categories.name == name)
        if exclude_id is not None:
            query = query.filter(Categories.id != exclude_id) 
        if query.first():
            raise ValueError(f"Category name '{name}' already exists.")

    def create_category(self, category_data: CategoryCreate) -> Optional[Categories]:

        #  Prevent duplicate name
        self._check_duplicate_name(category_data.name)

        new_category = Categories(
            name=category_data.name,
            description=category_data.description,
        )

        try:
            self.db.add(new_category)
            self.db.commit()
            self.db.refresh(new_category)
        except IntegrityError:                        
            self.db.rollback()
            raise ValueError(f"Category name '{category_data.name}' already exists.")

        return new_category

    def update_category(self, category_id: int, category_data: CategoryUpdate) -> Optional[Categories]:

        db_category = self.get_category_by_id(category_id)
        if not db_category:
            raise ValueError("Category not found.")

        if category_data.name is not None:
            # Prevent duplicate name, excluding current record
            self._check_duplicate_name(category_data.name, exclude_id=category_id)
            db_category.name = category_data.name

        if category_data.description is not None:
            db_category.description = category_data.description

        try:
            self.db.commit()
            self.db.refresh(db_category)
        except IntegrityError:
            self.db.rollback()
            raise ValueError(f"Category name '{category_data.name}' already exists.")

        return db_category

    def delete_category(self, category_id: int) -> Optional[Categories]:

        db_category = self.get_category_by_id(category_id)
        if not db_category:
            raise ValueError("Category not found.")

        self.db.delete(db_category)
        self.db.commit()
        return db_category