from app.models import HistoryManager
from app.models import DownloadRecord

def test_history_append_and_list(tmp_path, monkeypatch):
    monkeypatch.setattr("app.models.get_app_data_dir", lambda: tmp_path)
    monkeypatch.setattr("app.models.SettingsManager", lambda: type("Dummy", (), {"get": lambda s, k, d: 10})())

    hm = HistoryManager()
    record = DownloadRecord(
        id="1",
        timestamp="2025-08-10T00:00:00",
        title="Test Video",
        url="http://example.com",
        format_id="18",
        size_bytes=123456,
        path="/tmp/test.mp4",
        status="success",
    )
    hm.append(record)
    assert len(hm.list()) == 1
