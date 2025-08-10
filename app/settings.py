import json
from pathlib import Path
from typing import Any

from app.utils import get_app_data_dir

DEFAULT_SETTINGS = {
    "download_path": str(Path.home() / "Downloads"),
    "theme": "dark",  # or "light"
    "concurrent_downloads": 2,
    "clipboard_autodetect": True,
    "history_max_entries": 2000,
}

class SettingsManager:
    def __init__(self, filename: str = "settings.json"):
        self.filepath = get_app_data_dir() / filename
        if not self.filepath.exists():
            self.save(DEFAULT_SETTINGS)

    def load(self) -> dict[str, Any]:
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return DEFAULT_SETTINGS.copy()

    def save(self, settings: dict[str, Any]) -> None:
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2)

    def get(self, key: str, default: Any = None) -> Any:
        return self.load().get(key, default)

    def set(self, key: str, value: Any) -> None:
        settings = self.load()
        settings[key] = value
        self.save(settings)
