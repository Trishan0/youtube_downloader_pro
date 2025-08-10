import pytest
from app.downloader import probe_url

def test_probe_url_invalid():
    with pytest.raises(Exception):
        probe_url("http://notyoutube.com/invalid")
