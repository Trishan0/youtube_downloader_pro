import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Optional
from datetime import datetime
import uuid

from app.utils import get_app_data_dir
from app.settings import SettingsManager

@dataclass
class DownloadRecord:
    id: str
    timestamp: str
    title: str
    url: str
    format_id: str
    size_bytes: Optional[int]
    path: str
    status: str  # "success" | "failed" | "cancelled"

class HistoryManager:
    def __init__(self, filename: str = "history.json"):
        self.filepath = get_app_data_dir() / filename
        self.settings = SettingsManager()
        if not self.filepath.exists():
            self._write([])

    def _read(self) -> List[dict]:
        with open(self.filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: List[dict]) -> None:
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def append(self, record: DownloadRecord) -> None:
        data = self._read()
        data.insert(0, asdict(record))
        max_entries = self.settings.get("history_max_entries", 2000)
        data = data[:max_entries]
        self._write(data)

    def list(self) -> List[dict]:
        return self._read()

    def new_record(
        self,
        title: str,
        url: str,
        format_id: str,
        path: str,
        size_bytes: Optional[int],
        status: str
    ) -> DownloadRecord:
        return DownloadRecord(
            id=str(uuid.uuid4()),
            timestamp=datetime.utcnow().isoformat(),
            title=title,
            url=url,
            format_id=format_id,
            size_bytes=size_bytes,
            path=path,
            status=status,
        )
