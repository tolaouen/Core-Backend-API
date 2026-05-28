import base64
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
from fastapi import UploadFile
from sqlalchemy.orm import Session
from app.models.contruction_tools.products import Product
from app.models.contruction_tools.categories import Categories
from app.models.contruction_tools.product_image import ProductImage
from app.schemas.contruction_tools.products import ProductBase, ProductCreate, ProductResponse, ProductUpdate, ProductWithRelationsResponse


class ProductServices:
    def __init__(self, db: Session):
        self.db = db

    def get_all_product(self) -> List[Product]:
        return self.db.query(Product).all()
    
    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        return self.db.query(Product).filter(Product.id == product_id).first()
    
    def _read_image_as_base64(self, file: UploadFile) -> str:
        """Read an UploadFile and return its content as a base64-encoded string."""
        raw = file.file.read()
        encoded = base64.b64encode(raw).decode("utf-8")
        return f"data:{file.content_type};base64,{encoded}"


    def create_product(
            self,
            name: str,
            price: float,
            stock: float,
            category_id: int,
            image: Optional[UploadFile] = None

        ) -> Product:

        exist_category = self.db.query(Product).filter(Product.id == category_id)

        if not exist_category:
            raise ValueError(f"The Products Category is {category_id} doesn't exist.")
        
        image_str = ""
        if image is not None:
            image_str = self._read_image_as_base64(image)


        new_product = Product(
            category_id = category_id,
            name = name,
            price = price,
            stock = stock,
            image = image_str
        )

        self.db.add(new_product)
        try:
            self.db.commit()
            self.db.refresh(new_product)
        except IntegrityError:
            self.db.rollback()
            raise ValueError("Product could not be created.")
        return new_product
    
    def update_product(
            self,
            product_id: int,
            name: Optional[str] = None,
            price: Optional[str] = None,
            stock: Optional[str] = None,
            image: Optional[UploadFile] = None
    ) -> Product:
        
        db_product = self.get_product_by_id(product_id)
        
        if not db_product:
            raise ValueError(f"Product {product_id} not found.")
        
        if image is not None:
            db_product.image = self._read_image_as_base64(image)

        product_field = {
            "name": name,
            "price": price,
            "stock": stock
        }

        for field, value in product_field.items():
            if value is not None:
                setattr(db_product, field, value)

        self.db.commit()
        self.db.refresh(db_product)
        return db_product


    def delete_product(self, product_id: int) -> Product:

        db_product = self.get_product_by_id(product_id)
        if not db_product:
            raise ValueError(f"Product {product_id} not found.")
        
        self.db.delete(db_product)
        self.db.commit()
        return db_product