from app import create_app


def test_t1_bos_liste(tmp_path):
    app = create_app(str(tmp_path / "t1.db"))

    response = app.test_client().get("/api/urunler")

    assert response.status_code == 200
    assert response.get_json() == []


def test_t2_gecerli_post(tmp_path):
    app = create_app(str(tmp_path / "t2.db"))

    response = app.test_client().post(
        "/api/urunler",
        json={"ad": "Kalem", "marka": "X", "stok_adedi": 10},
    )

    assert response.status_code == 201
    assert response.get_json()["id"] == 1


def test_t3_ad_eksik(tmp_path):
    app = create_app(str(tmp_path / "t3.db"))

    response = app.test_client().post(
        "/api/urunler",
        json={"marka": "X", "stok_adedi": 10},
    )

    assert response.status_code == 400
    assert set(response.get_json()) == {"hata"}


def test_t4_bulunmayan_id(tmp_path):
    app = create_app(str(tmp_path / "t4.db"))

    response = app.test_client().get("/api/urunler/9999")

    assert response.status_code == 404
    assert set(response.get_json()) == {"hata"}


def test_t5_put_marka_degisir(tmp_path):
    app = create_app(str(tmp_path / "t5.db"))
    client = app.test_client()
    created = client.post(
        "/api/urunler",
        json={"ad": "Silgi", "marka": "Eski", "stok_adedi": 5},
    )
    urun_id = created.get_json()["id"]

    updated = client.put(
        f"/api/urunler/{urun_id}",
        json={"ad": "Silgi", "marka": "Yeni", "stok_adedi": 5},
    )
    fetched = client.get(f"/api/urunler/{urun_id}")

    assert updated.status_code == 200
    assert fetched.status_code == 200
    assert fetched.get_json()["marka"] == "Yeni"


def test_t6_delete_sonrasi_get_404(tmp_path):
    app = create_app(str(tmp_path / "t6.db"))
    client = app.test_client()
    created = client.post(
        "/api/urunler",
        json={"ad": "Defter", "marka": "Y"},
    )
    urun_id = created.get_json()["id"]

    deleted = client.delete(f"/api/urunler/{urun_id}")
    fetched = client.get(f"/api/urunler/{urun_id}")

    assert deleted.status_code == 204
    assert fetched.status_code == 404


def test_t7_kismi_ve_karisik_harfli_arama(tmp_path):
    app = create_app(str(tmp_path / "t7.db"))
    client = app.test_client()
    created = client.post(
        "/api/urunler",
        json={"ad": "IRAK Kalem", "marka": "X"},
    )

    partial = client.get("/api/urunler?q=rak")
    mixed = client.get("/api/urunler?q=rAk")

    assert created.status_code == 201
    assert partial.status_code == 200
    assert mixed.status_code == 200
    assert partial.get_json()
    assert mixed.get_json()
    assert partial.get_json()[0]["id"] == created.get_json()["id"]
    assert mixed.get_json()[0]["id"] == created.get_json()["id"]


def test_t8_uygulama_yeniden_olusturulunca_kayit_korunur(tmp_path):
    database = str(tmp_path / "t8.db")
    first_app = create_app(database)
    created = first_app.test_client().post(
        "/api/urunler",
        json={"ad": "Kalemlik", "marka": "Z"},
    )

    second_app = create_app(database)
    fetched = second_app.test_client().get(f"/api/urunler/{created.get_json()['id']}")

    assert created.status_code == 201
    assert fetched.status_code == 200
    assert fetched.get_json()["ad"] == "Kalemlik"


def test_t9_bozuk_json(tmp_path):
    app = create_app(str(tmp_path / "t9.db"))

    response = app.test_client().post(
        "/api/urunler",
        data="{",
        content_type="application/json",
    )

    assert response.status_code == 400
    assert set(response.get_json()) == {"hata"}


def test_t10_root_endpoint_listesi(tmp_path):
    app = create_app(str(tmp_path / "t10.db"))

    response = app.test_client().get("/")

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["api"] == "Ürün Stok Takibi"
    assert "GET /api/urunler?q=" in payload["endpoints"]
