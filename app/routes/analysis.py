from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from app.services.storage_service import storage_service
from app.services.analysis_service import analysis_service
from app.core.security import get_api_key
from app.utils.logger import logger

router = APIRouter()

class AnalysisRequest(BaseModel):
    image_id: str

@router.post("/analyze")
async def analyze_image(
    request: AnalysisRequest,
    api_key: str = Depends(get_api_key)
):
    file_path = storage_service.get_file_path(request.image_id)
    if not file_path:
        logger.error(f"Image not found: {request.image_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image ID not found"
        )

    logger.info(f"Analyzing image: {request.image_id}")
    result = await analysis_service.analyze_image(request.image_id)
    
    return result
