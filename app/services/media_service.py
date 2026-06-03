import yt_dlp
import uuid
import os


DOWNLOAD_FOLDER = "downloads"


def detect_platform(url: str):

    url = url.lower()

    if "tiktok" in url:
        return "TikTok"

    elif "instagram" in url:
        return "Instagram"

    elif "youtube" in url or "youtu.be" in url:
        return "YouTube"

    else:
        return "Unknown"


def get_media_data(url: str):

    try:

        if not os.path.exists(DOWNLOAD_FOLDER):
            os.makedirs(DOWNLOAD_FOLDER)

        filename = f"{uuid.uuid4()}.mp4"

        filepath = os.path.join(
            DOWNLOAD_FOLDER,
            filename
        )

        platform = detect_platform(url)

        ydl_opts = {

            "format": "best",

            "outtmpl": filepath,

            "quiet": True,

            "noplaylist": True,

            "nocheckcertificate": True,

            "geo_bypass": True,

            "merge_output_format": "mp4"
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:

            info = ydl.extract_info(
                url,
                download=True
            )

            return {

                "status": True,

                "platform": platform,

                "title": info.get("title"),

                "duration": info.get("duration"),

                "thumbnail": info.get("thumbnail"),

                "uploader": info.get("uploader"),

                "webpage_url": info.get("webpage_url"),

                "download_url": f"/downloads/{filename}"
            }

    except Exception as e:

        return {

            "status": False,

            "message": str(e)
        }