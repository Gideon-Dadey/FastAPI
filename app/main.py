from fastapi import FastAPI
from app.routes import upload, analysis
from app.core.config import settings
from app.utils.logger import logger

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="Professional technical task for Mobile Full-Stack Developer role."
)

app.include_router(upload.router, prefix=settings.API_V1_STR, tags=["Upload"])
app.include_router(analysis.router, prefix=settings.API_V1_STR, tags=["Analysis"])

@app.get("/", tags=["Health"])
async def health_check():
    return {
        "status": "online",
        "service": settings.PROJECT_NAME,
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting VEEFY Backend API...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
