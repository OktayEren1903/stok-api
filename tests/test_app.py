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


def test_crud_and_turkish_i_search():
    with tempfile.TemporaryDirectory() as directory:
        database = Path(directory) / "test.db"
        app = create_app(str(database))
        client = app.test_client()

        created = client.post(
            "/api/urunler",
            json={"ad": "IRAK Kalem", "marka": "Test", "stok_adedi": 10},
        )
        assert created.status_code == 201
        urun_id = created.get_json()["id"]

        searched = client.get("/api/urunler?q=ır")
        assert searched.status_code == 200
        assert searched.get_json()[0]["id"] == urun_id

        fetched = client.get(f"/api/urunler/{urun_id}")
        assert fetched.status_code == 200

        updated = client.put(
            f"/api/urunler/{urun_id}",
            json={"ad": "IRAK Silgi", "marka": "Yeni", "stok_adedi": 20},
        )
        assert updated.status_code == 200

        deleted = client.delete(f"/api/urunler/{urun_id}")
        assert deleted.status_code == 204
        assert client.get(f"/api/urunler/{urun_id}").status_code == 404


def test_validation_and_json_errors():
    with tempfile.TemporaryDirectory() as directory:
        app = create_app(str(Path(directory) / "test.db"))
        client = app.test_client()

        assert client.post("/api/urunler", json={"ad": "", "marka": "X"}).status_code == 400
        assert client.post(
            "/api/urunler",
            json={"ad": "Kalem", "marka": "X", "stok_adedi": True},
        ).status_code == 400
        assert client.post(
            "/api/urunler",
            json={"ad": "Kalem", "marka": "X", "stok_adedi": 1.5},
        ).status_code == 400
        assert client.post(
            "/api/urunler", data="{", content_type="application/json"
        ).status_code == 400
        assert client.post("/api/urunler", json=[]).status_code == 400


def test_http_errors_are_json():
    with tempfile.TemporaryDirectory() as directory:
        app = create_app(str(Path(directory) / "test.db"))
        app.testing = False

        def boom():
            raise RuntimeError("test")

        app.add_url_rule("/boom", "boom", boom)
        client = app.test_client()

        assert client.get("/missing").get_json().keys() == {"hata"}
        assert client.patch("/api/urunler/1").get_json().keys() == {"hata"}
        assert client.get("/boom").get_json().keys() == {"hata"}
