from datetime import datetime
from typing import List, Union

from fastapi import UploadFile


def get_current_time():
    return datetime.utcnow()


def generate_reference(prefix: str):
    import uuid
    return f"{prefix}-{uuid.uuid4().hex[:8]}"


def normalize_upload_files(
    files: Union[UploadFile, List[UploadFile], None],
) -> List[UploadFile]:
    if files is None:
        return []
    if isinstance(files, UploadFile):
        return [files] if files.filename else []
    return [file for file in files if file.filename]
