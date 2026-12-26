import tempfile
from pathlib import Path

from app import create_app


def test_root_endpoint():
    with tempfile.TemporaryDirectory() as directory:
        database = Path(directory) / "test.db"
        app = create_app(str(database))
        client = app.test_client()

        response = client.get("/")

        assert response.status_code == 200
        payload = response.get_json()
        assert payload["api"] == "Ürün Stok Takibi"
        assert "GET /" in payload["endpoints"]
        assert "GET /api/urunler?q=" in payload["endpoints"]
