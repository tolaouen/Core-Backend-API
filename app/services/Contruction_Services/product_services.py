import base64
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
from fastapi import UploadFile
from sqlalchemy.orm import Session
from app.models.contruction_tools.categories import Categories
from app.models.contruction_tools.products import Product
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
            stock: int,
            category_id: int,
            image: Optional[UploadFile] = None

        ) -> Product:

        exist_category = self.db.query(Categories).filter(Categories.id == category_id).first()

        if not exist_category:
            raise ValueError(f"The Products Category {category_id} doesn't exist.")
        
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
        try:
            self.db.add(new_product)
            self.db.flush()

            if image is not None:
                product_image = ProductImage(
                    product_id=new_product.id,
                    image_url=image_str
                )
                self.db.add(product_image)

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
            price: Optional[float] = None,
            stock: Optional[int] = None,
            image: Optional[UploadFile] = None
    ) -> Product:
        
        db_product = self.get_product_by_id(product_id)
        
        if not db_product:
            raise ValueError(f"Product {product_id} not found.")
        
        if image is not None:
            image_str = self._read_image_as_base64(image)
            db_product.image = image_str
            product_image = ProductImage(
                product_id=db_product.id,
                image_url=image_str
            )
            self.db.add(product_image)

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


    def delete_product(self, product_id: int) -> dict:

        db_product = self.get_product_by_id(product_id)
        if not db_product:
            raise ValueError(f"Product {product_id} not found.")

        # Load related objects while session is still active
        category = db_product.category
        product_images = list(db_product.product_images)

        response_data = {
            "id": db_product.id,
            "name": db_product.name,
            "price": db_product.price,
            "stock": db_product.stock,
            "image": db_product.image,
            "category_id": db_product.category_id,
            "created_at": db_product.created_at,
            "category": {
                "id": category.id,
                "name": category.name,
                "description": category.description,
                "created_at": category.created_at,
            } if category else None,
            "product_images": [
                {
                    "id": image.id,
                    "product_id": image.product_id,
                    "image_url": image.image_url,
                }
                for image in product_images
            ],
        }

        self.db.delete(db_product)
        self.db.commit()
        return response_data