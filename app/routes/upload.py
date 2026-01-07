from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, status
from app.services.storage_service import storage_service
from app.core.config import settings
from app.core.security import get_api_key
from app.utils.logger import logger

router = APIRouter()

@router.post("/upload", status_code=status.HTTP_201_CREATED)
async def upload_image(
    file: UploadFile = File(...),
    api_key: str = Depends(get_api_key)
):
    if file.content_type not in settings.ALLOWED_EXTENSIONS:
        logger.warning(f"Invalid file type attempted: {file.content_type}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Allowed: {settings.ALLOWED_EXTENSIONS}"
        )

    # FastAPI's UploadFile doesn't enforce size limits out of the box,
    # so we manually check the file pointer position.
    file.file.seek(0, 2)
    file_size = file.file.tell()
    file.file.seek(0)
    
    if file_size > settings.MAX_UPLOAD_SIZE:
        logger.warning(f"File too large: {file_size} bytes")
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File too large. Maximum size is {settings.MAX_UPLOAD_SIZE / 1024 / 1024}MB"
        )

    image_id = await storage_service.save_upload(file)
    logger.info(f"Image uploaded successfully: {image_id}")
    
    return {"image_id": image_id}
