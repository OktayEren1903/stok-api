# Ürün Stok Takibi REST API

## Amaç

Bu proje, küçük dükkân esnafının ürün adı, marka ve stok adedini SQLite veritabanında REST API üzerinden yönetmesini sağlar.

## Kurulum

Python 3.11 veya üzeri gereklidir.

```powershell
python -m pip install -r requirements.txt
```

## Çalıştırma

```powershell
python app.py
```

API varsayılan olarak `http://127.0.0.1:5000` adresinde çalışır.

## Test

```powershell
pytest
```

## Endpointler

| Metot | Endpoint | Açıklama | Başarı durumu |
|---|---|---|---|
| `GET` | `/` | API bilgisi ve endpoint listesi | `200` |
| `GET` | `/api/urunler?q=` | Ürünleri listeleme veya ada göre arama | `200` |
| `GET` | `/api/urunler/<id>` | Tek ürünü getirme | `200` |
| `POST` | `/api/urunler` | Yeni ürün oluşturma | `201` |
| `PUT` | `/api/urunler/<id>` | Ürünü güncelleme | `200` |
| `DELETE` | `/api/urunler/<id>` | Ürünü silme | `204` |

## GitHub

https://github.com/OktayEren1903/stok-api
