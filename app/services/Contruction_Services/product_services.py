import base64
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
from fastapi import UploadFile
from sqlalchemy.orm import Session
from app.models.contruction_tools.categories import Categories
from app.models.contruction_tools.products import Product
from app.models.contruction_tools.product_image import ProductImage
from app.schemas.contruction_tools.products import ProductCreate, ProductUpdate


class ProductServices:
    def __init__(self, db: Session):
        self.db = db

    def get_all_product(self) -> List[Product]:
        return self.db.query(Product).all()

    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        return self.db.query(Product).filter(Product.id == product_id).first()

    async def _read_image_as_base64(self, file: UploadFile) -> str:
        """Read an UploadFile and return its content as a base64-encoded string."""
        raw = await file.read()                                  
        encoded = base64.b64encode(raw).decode("utf-8")
        return f"data:{file.content_type};base64,{encoded}"

    async def create_product(
        self,
        code: str,
        name: str,
        description: str,
        price: float,
        is_rating: float,
        stock: int,
        category_id: int,
        is_popular: bool,
        image: Optional[UploadFile] = None,
    ) -> Product:

        #  Validate category
        exist_category = self.db.query(Categories).filter(Categories.id == category_id).first()
        if not exist_category:
            raise ValueError(f"Category {category_id} not found.")

        #  Check duplicate product code
        exist_code = self.db.query(Product).filter(Product.code == code).first()
        if exist_code:
            raise ValueError(f"Product with code '{code}' already exists.")

        duplicate_name = self.db.query(Product).filter(Product.name == name).first()
        if duplicate_name:
            raise ValueError(f"Name of product is already exists.")

        image_str = ""
        if image is not None:
            image_str = await self._read_image_as_base64(image)   

        new_product = Product(
            category_id=category_id,
            name=name,
            code=code,
            description=description,
            price=price,
            is_rating=is_rating,
            stock=stock,
            is_popular=is_popular,
            image=image_str,
        )

        try:
            self.db.add(new_product)
            self.db.flush()

            if image is not None:
                product_image = ProductImage(
                    product_id=new_product.id,
                    image_url=image_str,
                )
                self.db.add(product_image)

            self.db.commit()
            self.db.refresh(new_product)

        except IntegrityError:
            self.db.rollback()
            raise ValueError(f"Product with code '{code}' already exists.")

        return new_product

    async def update_product(
        self,
        product_id: int,
        code: Optional[str] = None,
        name: Optional[str] = None,
        description: Optional[str] = None,
        price: Optional[float] = None,
        is_rating: Optional[float] = None,
        stock: Optional[int] = None,
        category_id: Optional[int] = None, 
        is_popular: Optional[bool] = False,      
        image: Optional[UploadFile] = None,
    ) -> Product:

        db_product = self.get_product_by_id(product_id)
        if not db_product:
            raise ValueError(f"Product {product_id} not found.")

        if category_id is not None:
            exist_category = self.db.query(Categories).filter(Categories.id == category_id).first()
            if not exist_category:
                raise ValueError(f"Category {category_id} not found.")
            db_product.category_id = category_id

        # Check duplicate code (exclude current product)
        if code is not None:
            duplicate_code = (
                self.db.query(Product)
                .filter(Product.code == code, Product.id != product_id)
                .first()
            )
            if duplicate_code:
                raise ValueError(f"Product with code '{code}' already exists.")

        if image is not None:
            image_str = await self._read_image_as_base64(image)  
            db_product.image = image_str
            self.db.add(ProductImage(product_id=db_product.id, image_url=image_str))

        product_fields = {
            "code": code,
            "name": name,
            "description": description,
            "price": price,
            "is_rating": is_rating,
            "stock": stock,
            "is_popular": is_popular,
        }

        for field, value in product_fields.items():
            if value is not None:
                setattr(db_product, field, value)

        try:                                                     
            self.db.commit()
            self.db.refresh(db_product)
        except IntegrityError:
            self.db.rollback()
            raise ValueError("Product update failed due to a conflict.")

        return db_product

    def delete_product(self, product_id: int) -> dict:

        db_product = self.get_product_by_id(product_id)
        if not db_product:
            raise ValueError(f"Product {product_id} not found.")

        category = db_product.category
        product_images = list(db_product.product_images)

        response_data = {
            "id": db_product.id,
            "code": db_product.code,
            "name": db_product.name,
            "description": db_product.description,
            "price": db_product.price,
            "is_rating": db_product.is_rating,
            "stock": db_product.stock,
            "is_popular": db_product.is_popular,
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
                {"id": img.id, "product_id": img.product_id, "image_url": img.image_url}
                for img in product_images
            ],
        }

        self.db.delete(db_product)
        self.db.commit()
        return response_data