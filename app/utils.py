from pathlib import Path
import platform

def get_app_data_dir() -> Path:
    """Return platform-appropriate app data directory."""
    system = platform.system().lower()
    if system == "windows":
        base = Path.home() / "AppData" / "Roaming"
    elif system == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:  # Linux / other
        base = Path.home() / ".local" / "share"
    app_dir = base / "YouTubeDownloader"
    app_dir.mkdir(parents=True, exist_ok=True)
    return app_dir
