import os
import uuid
import shutil
from fastapi import UploadFile, HTTPException, status
from app.core.config import settings

class StorageService:
    @staticmethod
    async def save_upload(file: UploadFile) -> str:
        file_id = str(uuid.uuid4())
        extension = file.filename.split(".")[-1]
        filename = f"{file_id}.{extension}"
        filepath = os.path.join(settings.UPLOAD_DIR, filename)

        try:
            with open(filepath, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to save image: {str(e)}"
            )
        
        return file_id

    @staticmethod
    def get_file_path(image_id: str) -> str:
        for filename in os.listdir(settings.UPLOAD_DIR):
            if filename.startswith(image_id):
                return os.path.join(settings.UPLOAD_DIR, filename)
        return None

storage_service = StorageService()
