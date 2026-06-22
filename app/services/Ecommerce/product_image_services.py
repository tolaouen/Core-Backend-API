import base64
from typing import List, Optional

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.models.Ecommerce.product_image import ProductImage
from app.models.Ecommerce.products import Product
from app.utils.helpers import normalize_upload_files


class ProductImageServices:
    def __init__(self, db: Session):
        self.db = db

    async def _read_image_as_base64(self, file: UploadFile) -> str:
        raw = await file.read()
        encoded = base64.b64encode(raw).decode("utf-8")
        return f"data:{file.content_type};base64,{encoded}"

    def get_all_product_image(self) -> List[ProductImage]:
        return self.db.query(ProductImage).all()

    def get_product_image_by_id(self, p_id: int) -> Optional[ProductImage]:
        return self.db.query(ProductImage).filter(ProductImage.id == p_id).first()

    def get_product_image_by_product_id(self, product_id: int) -> Optional[ProductImage]:
        return self.db.query(ProductImage).filter(ProductImage.product_id == product_id).first()

    async def upload_product_images(
        self,
        product_id: int,
        sub_images: List[UploadFile],
    ) -> ProductImage:
        product = self.db.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise ValueError(f"Product {product_id} not found.")

        uploads = normalize_upload_files(sub_images)
        if not uploads:
            raise ValueError("At least one image is required.")

        image_strs = [await self._read_image_as_base64(image) for image in uploads]
        existing = self.get_product_image_by_product_id(product_id)

        if existing:
            existing.sub_image = list(existing.sub_image or []) + image_strs
            self.db.commit()
            self.db.refresh(existing)
            return existing

        new_product_image = ProductImage(
            product_id=product_id,
            sub_image=image_strs,
        )
        self.db.add(new_product_image)
        self.db.commit()
        self.db.refresh(new_product_image)
        return new_product_image

    async def append_product_images(
        self,
        p_id: int,
        sub_images: List[UploadFile],
    ) -> ProductImage:
        db_product_image = self.get_product_image_by_id(p_id)
        if not db_product_image:
            raise ValueError("Product Image not found.")

        uploads = normalize_upload_files(sub_images)
        if not uploads:
            raise ValueError("At least one image is required.")

        image_strs = [await self._read_image_as_base64(image) for image in uploads]
        db_product_image.sub_image = list(db_product_image.sub_image or []) + image_strs

        self.db.commit()
        self.db.refresh(db_product_image)
        return db_product_image

    def delete_product_image(self, p_id: int) -> Optional[ProductImage]:
        db_product_image = self.get_product_image_by_id(p_id)
        if not db_product_image:
            raise ValueError("Product Image not found.")

        self.db.delete(db_product_image)
        self.db.commit()
        return db_product_image
