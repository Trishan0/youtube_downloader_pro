import yt_dlp
from typing import Any, Dict

YTDL_COMMON_OPTS = {
    "quiet": True,
    "no_warnings": True,
    "skip_download": True,
}

def probe_url(url: str) -> Dict[str, Any]:
    """
    Return metadata for the given URL, including formats, title, duration, etc.
    Does not download.
    """
    with yt_dlp.YoutubeDL(YTDL_COMMON_OPTS) as ytdl:
        info = ytdl.extract_info(url, download=False)
    return info
