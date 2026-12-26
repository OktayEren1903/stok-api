import os

from flask import Flask, jsonify, request
from werkzeug.exceptions import BadRequest

from db import close_db, get_db, init_db


def hata(mesaj, durum):
    return jsonify({"hata": mesaj}), durum


def json_govdesi():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise BadRequest()
    return data


def metin_al(deger, alan, zorunlu=True, maksimum=None):
    if zorunlu and alan not in deger:
        raise BadRequest()
    if alan not in deger:
        return None

    value = deger[alan]
    if not isinstance(value, str):
        raise BadRequest()
    value = value.strip()
    if not value:
        raise BadRequest()
    if maksimum is not None and len(value) > maksimum:
        raise BadRequest()
    return value


def stok_al(deger, alan="stok_adedi"):
    if alan not in deger:
        return None
    value = deger[alan]
    if isinstance(value, bool) or not isinstance(value, int):
        raise BadRequest()
    if value < 0 or value > 1000000:
        raise BadRequest()
    return value


def satir_json(satir):
    return {
        "id": satir["id"],
        "ad": satir["ad"],
        "marka": satir["marka"],
        "stok_adedi": satir["stok_adedi"],
        "olusturma": satir["olusturma"],
    }


def sql_like_oruntusu(query):
    query = query.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    return f"%{query}%"


def create_app(db_path=None):
    app = Flask(__name__)
    app.json.ensure_ascii = False
    if db_path is None:
        db_path = os.path.join(app.instance_path, "stok.db")

    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    app.config["DATABASE"] = db_path
    init_db(db_path)

    @app.before_request
    def open_database():
        get_db(app.config["DATABASE"])

    app.teardown_appcontext(close_db)

    @app.get("/")
    def index():
        return jsonify(
            {
                "api": "Ürün Stok Takibi",
                "endpoints": [
                    "GET /",
                    "GET /api/urunler?q=",
                    "GET /api/urunler/<id>",
                    "POST /api/urunler",
                    "PUT /api/urunler/<id>",
                    "DELETE /api/urunler/<id>",
                ],
            }
        )

    @app.get("/api/urunler")
    def urunleri_listele():
        db = get_db(app.config["DATABASE"])
        query = request.args.get("q", "")
        if query:
            pattern = sql_like_oruntusu(query)
            rows = db.execute(
                "SELECT * FROM urun "
                "WHERE turk_casefold(ad) LIKE turk_casefold(?) ESCAPE '\\' "
                "ORDER BY id",
                (pattern,),
            ).fetchall()
        else:
            rows = db.execute("SELECT * FROM urun ORDER BY id").fetchall()
        return jsonify([satir_json(row) for row in rows]), 200

    @app.get("/api/urunler/<int:urun_id>")
    def urun_getir(urun_id):
        row = get_db(app.config["DATABASE"]).execute(
            "SELECT * FROM urun WHERE id = ?", (urun_id,)
        ).fetchone()
        if row is None:
            return hata("Ürün bulunamadı", 404)
        return jsonify(satir_json(row)), 200

    @app.post("/api/urunler")
    def urun_olustur():
        data = json_govdesi()
        if set(data) - {"ad", "marka", "stok_adedi"}:
            raise BadRequest()
        ad = metin_al(data, "ad", maksimum=200)
        marka = metin_al(data, "marka")
        stok_adedi = stok_al(data)

        db = get_db(app.config["DATABASE"])
        cursor = db.execute(
            "INSERT INTO urun (ad, marka, stok_adedi) VALUES (?, ?, ?)",
            (ad, marka, stok_adedi),
        )
        db.commit()
        row = db.execute("SELECT * FROM urun WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return jsonify(satir_json(row)), 201

    @app.put("/api/urunler/<int:urun_id>")
    def urun_guncelle(urun_id):
        data = json_govdesi()
        if set(data) - {"ad", "marka", "stok_adedi"}:
            raise BadRequest()
        ad = metin_al(data, "ad", maksimum=200)
        marka = metin_al(data, "marka")
        stok_adedi = stok_al(data)

        db = get_db(app.config["DATABASE"])
        row = db.execute("SELECT * FROM urun WHERE id = ?", (urun_id,)).fetchone()
        if row is None:
            return hata("Ürün bulunamadı", 404)

        if "stok_adedi" in data:
            db.execute(
                "UPDATE urun SET ad = ?, marka = ?, stok_adedi = ? WHERE id = ?",
                (ad, marka, stok_adedi, urun_id),
            )
        else:
            db.execute(
                "UPDATE urun SET ad = ?, marka = ? WHERE id = ?",
                (ad, marka, urun_id),
            )
        db.commit()
        row = db.execute("SELECT * FROM urun WHERE id = ?", (urun_id,)).fetchone()
        return jsonify(satir_json(row)), 200

    @app.delete("/api/urunler/<int:urun_id>")
    def urun_sil(urun_id):
        db = get_db(app.config["DATABASE"])
        cursor = db.execute("DELETE FROM urun WHERE id = ?", (urun_id,))
        db.commit()
        if cursor.rowcount == 0:
            return hata("Ürün bulunamadı", 404)
        return "", 204

    @app.errorhandler(BadRequest)
    def boz_json(_error):
        return hata("Geçersiz istek", 400)

    @app.errorhandler(OverflowError)
    def id_cok_buyuk(_error):
        # SQLite sınırını aşan id hiçbir kayda ait olamaz.
        return hata("Ürün bulunamadı", 404)

    @app.errorhandler(404)
    def bulunamadi(_error):
        return hata("Bulunamadı", 404)

    @app.errorhandler(405)
    def desteklenmeyen_metot(_error):
        return hata("Metot desteklenmiyor", 405)

    @app.errorhandler(500)
    def sunucu_hatasi(_error):
        return hata("Sunucu hatası", 500)

    @app.errorhandler(Exception)
    def beklenmeyen_hata(error):
        if isinstance(error, BadRequest):
            return hata("Geçersiz istek", 400)
        if getattr(error, "code", None) in (404, 405):
            return hata("Bulunamadı" if error.code == 404 else "Metot desteklenmiyor", error.code)
        app.logger.exception("Beklenmeyen hata", exc_info=error)
        return hata("Sunucu hatası", 500)

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
