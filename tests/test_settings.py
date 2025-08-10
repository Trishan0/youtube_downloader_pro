import os
from app.settings import SettingsManager, DEFAULT_SETTINGS

def test_settings_load_and_save(tmp_path, monkeypatch):
    monkeypatch.setattr("app.settings.get_app_data_dir", lambda: tmp_path)
    sm = SettingsManager()
    settings = sm.load()
    assert settings == DEFAULT_SETTINGS
    sm.set("theme", "light")
    assert sm.get("theme") == "light"
