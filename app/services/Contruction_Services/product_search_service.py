from typing import Optional
from sqlalchemy import or_, String
from sqlalchemy.orm import Session
from app.models.contruction_tools.products import Product

class ProductSearchService:
    def __init__(self, db: Session):
        self.db = db

    def search_product(self, query: Optional[str]):
        if query:
            query = query.strip()

        if not query:
            return self.db.query(Product).order_by(Product.id.desc()).all()
        
        products = (
            self.db.query(Product)
            .filter(
                or_(
                    Product.name.ilike(f"%{query}%"),
                    Product.code.cast(String).ilike(f"%{query}%"),
                    Product.stock.cast(String).ilike(f"%{query}%"),
                )
            )
            .order_by(Product.id.desc())
            .all()
        )

        return products
        