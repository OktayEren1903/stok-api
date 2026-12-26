import os

from flask import Flask, jsonify

from db import init_db


def create_app(db_path=None):
    app = Flask(__name__)

    if db_path is None:
        db_path = os.path.join(app.instance_path, "stok.db")

    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    app.config["DATABASE"] = db_path
    init_db(db_path)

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

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
