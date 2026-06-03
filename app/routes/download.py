from fastapi import APIRouter, HTTPException
from app.services.media_service import get_media_data

router = APIRouter(
    prefix="/api",
    tags=["Downloader"]
)


@router.get("/download")
def download_video(url: str):

    if not url:
        raise HTTPException(
            status_code=400,
            detail="URL is required"
        )

    result = get_media_data(url)

    return result