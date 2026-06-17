import base64
from io import BytesIO
from sqlalchemy.exc import IntegrityError
from typing import List, Optional, Tuple
from fastapi import UploadFile
from sqlalchemy.orm import Session
from app.models.contruction_tools.banners import Banner
from app.schemas.contruction_tools.banners import BannerBase, BannerCreate, BannerUpdate, BannerRead


class BannerServices:
    """Service for managing banners with file upload/download handling."""
    
    def __init__(self, db: Session):
        self.db = db

    def get_banner(self) -> List[Banner]:
        return self.db.query(Banner).all()

    def get_banner_id(self, banner_id: int) -> Optional[Banner]:
        return self.db.query(Banner).filter(Banner.id == banner_id).first()
    
    async def _raw_file_to_base64(self, file: UploadFile) -> str:
        """
        Convert raw uploaded file to base64 string with content type prefix.
        
        Args:
            file: UploadFile object containing raw file data
            
        Returns:
            Base64 string in format: data:{content_type};base64,{base64_data}
        """
        raw_bytes = await file.read()
        content_type = file.content_type or "application/octet-stream"
        
        # Convert bytes to base64
        encoded = base64.b64encode(raw_bytes).decode("utf-8")
        return f"data:{content_type};base64,{encoded}"

    @staticmethod
    def _base64_to_raw(base64_string: str) -> Tuple[bytes, str]:
        # Parse data URI format: data:content/type;base64,<base64_data>
        if base64_string.startswith("data:"):
            header, data = base64_string.split(",", 1)
            content_type = header.split(";")[0].replace("data:", "")
        else:
            # Fallback if no data URI format
            data = base64_string
            content_type = "application/octet-stream"
        
        # Decode base64 to raw bytes
        raw_bytes = base64.b64decode(data)
        
        return raw_bytes, content_type

    def get_banner_file(self, banner_id: int) -> Optional[Tuple[bytes, str, str]]:
        db_banner = self.get_banner_id(banner_id)
        if not db_banner or not db_banner.banner_image:
            return None
        
        # Convert base64 back to raw bytes
        raw_bytes, content_type = self._base64_to_raw(db_banner.banner_image)
        
        # Generate filename with appropriate extension
        filename = f"banner_{banner_id}.{self._get_extension(content_type)}"
        
        return raw_bytes, content_type, filename

    @staticmethod
    def _get_extension(content_type: str) -> str:
        """Get file extension from MIME type."""
        extensions = {
            "image/jpeg": "jpg",
            "image/png": "png",
            "image/gif": "gif",
            "image/webp": "webp",
            "image/svg+xml": "svg",
        }
        return extensions.get(content_type, "bin")

    async def create_banner(
            self,
            title: str,
            description: str, 
            banner_image: Optional[UploadFile] = None
    ) -> Banner:
    
        duplicate_title = self.db.query(Banner).filter(Banner.title == title).first()
        if duplicate_title:
            raise ValueError("Banner title already exists.")

        image_str = ""
        if banner_image is not None:
            image_str = await self._raw_file_to_base64(banner_image)

        new_banner = Banner(
            title=title,
            description=description,
            banner_image=image_str,
        )

        try:
            self.db.add(new_banner)
            self.db.commit()
            self.db.refresh(new_banner)
        except IntegrityError as e:
            self.db.rollback()
            raise ValueError("Failed to create banner. A banner with this title may already exist.") from e

        return new_banner

    async def update_banner(
            self, 
            banner_id: int,
            title: Optional[str] = None,
            description: Optional[str] = None,
            banner_image: Optional[UploadFile] = None,
    ) -> Banner:

        db_banner = self.get_banner_id(banner_id)
        if not db_banner:
            raise ValueError(f"Banner {banner_id} not found.")
        
        if title is not None:
            duplicate_title = self.db.query(Banner).filter(
                Banner.title == title, 
                Banner.id != banner_id
            ).first()
            if duplicate_title is not None:
                raise ValueError("Banner title already exists.")

        image_str = None
        if banner_image is not None:
            image_str = await self._raw_file_to_base64(banner_image)

        # Build the fields to update (only include non-None values)
        updates = {}
        
        if title is not None:
            updates["title"] = title
        
        if description is not None:
            updates["description"] = description
        
        if image_str is not None:
            updates["banner_image"] = image_str

        for field, value in updates.items():
            setattr(db_banner, field, value)

        try:
            self.db.commit()
            self.db.refresh(db_banner)
        except IntegrityError as e:
            self.db.rollback()
            raise ValueError("Banner update failed due to database constraint violation.") from e
        
        return db_banner
    
    def delete_banner(self, banner_id: int) -> None:
       
        db_banner = self.get_banner_id(banner_id)
        if not db_banner:
            raise ValueError(f"Banner {banner_id} not found.")

        try:
            self.db.delete(db_banner)
            self.db.commit()
        except IntegrityError as e:
            self.db.rollback()
            raise ValueError("Failed to delete banner due to foreign key constraints.") from e