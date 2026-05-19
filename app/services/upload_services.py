
import uuid
import shutil
from pathlib import Path
from fastapi import UploadFile

class UploadService:
    
    ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
    BASE_DIR = Path("static/uploads")

    def upload_image(self, file: UploadFile, folder: str = "general") -> str:
        """
        Upload a single image to a specified folder.
        
        Args:
            file:   FastAPI UploadFile object
            folder: Subfolder name e.g. 'resorts', 'tours', 'users'
        
        Returns:
            Stored file path string
        """
        self._validate(file)
        return self._save(file, folder)

    def upload_multiple(self, files: list[UploadFile], folder: str = "general") -> list[str]:
        """Upload multiple images and return list of paths."""
        return [self.upload_image(f, folder) for f in files]

    def delete_image(self, file_path: str) -> bool:
        """Delete an image by its stored path."""
        path = Path(file_path)
        if path.exists():
            path.unlink()
            return True
        return False

    def _validate(self, file: UploadFile) -> None:
        if file.content_type not in self.ALLOWED_TYPES:
            raise ValueError(
                f"Invalid file type '{file.content_type}'. "
                f"Allowed: {', '.join(self.ALLOWED_TYPES)}"
            )

    def _save(self, file: UploadFile, folder: str) -> str:
        upload_dir = self.BASE_DIR / folder
        upload_dir.mkdir(parents=True, exist_ok=True)

        ext = Path(file.filename).suffix.lower()
        filename = f"{uuid.uuid4().hex}{ext}"
        file_path = upload_dir / filename

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return str(file_path)