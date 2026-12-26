# Ürün Stok Takibi REST API

Python 3.11+, Flask ve sqlite3 kullanılarak geliştirilen küçük dükkân stok takip API'si.

## Kurulum

```bash
python -m pip install -r requirements.txt
python app.py
```

## Endpointler

- `GET /`
- `GET /api/urunler?q=`
- `GET /api/urunler/<id>`
- `POST /api/urunler`
- `PUT /api/urunler/<id>`
- `DELETE /api/urunler/<id>`
