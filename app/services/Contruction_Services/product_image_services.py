from typing import List, Optional 
from sqlalchemy.orm import Session
from app.models.contruction_tools.product_image import ProductImage
from app.schemas.contruction_tools.product_image import ProductImageCreate, ProductImageBase, ProductImageResponse, ProductImageUpdate, ProductImageWithRelationsResponse

class ProductImageServices:
    def __init__(self, db: Session):
        self.db = db 

    def get_all_product_image(self) -> List[ProductImage]:
        return self.db.query(ProductImage).all()
    
    def get_product_image_by_id(self, p_id: int) -> Optional[ProductImage]:
        return self.db.query(ProductImage).filter(ProductImage.id == p_id).first()

    def create_product_image(self, product_data: ProductImageCreate) -> Optional[ProductImage]:

        duplicate = (
            self.db.query(ProductImage)
            .filter(
                ProductImage.product_id == product_data.product_id,
                ProductImage.image_url == product_data.image_url,
            )
            .first()
        )
        if duplicate:
            raise ValueError("This image URL already exists for the product.")

        new_product_image = ProductImage(
            product_id = product_data.product_id,
            image_url = product_data.image_url
        )



        self.db.add(new_product_image)
        self.db.commit()
        self.db.refresh(new_product_image)
        return new_product_image
    
    def update_product_image(self, p_id: int, product_data: ProductImageUpdate) -> Optional[ProductImage]:

        db_product_image = self.get_product_image_by_id(p_id)
        
        if not db_product_image:
             raise ValueError("Product Image not found.")
    
        if product_data.product_id is not None:
            db_product_image.product_id = product_data.product_id

        if product_data.image_url is not None:
            db_product_image.image_url = product_data.image_url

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