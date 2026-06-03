from pydantic import BaseModel


class DownloadResponse(BaseModel):
    status: bool
    title: str | None = None
    duration: int | None = None
    thumbnail: str | None = None
    video_url: str | None = None
    uploader: str | None = None