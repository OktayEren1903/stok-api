# Test Notları

Çalıştırma komutu: `python -m pytest -q`

Gerçek sonuç: **10 passed in 0.42s**

T8 ek kontrol: sunucu durdurulup yeniden başlatıldı (Claude ortamında, Python 3.12); eklenen kayıt GET ile 200 döndü.

## T1

- **Girdi:** Boş veritabanında `GET /api/urunler`.
- **Beklenen:** 200 durum kodu ve `[]`.
- **Gerçekleşen:** 200 durum kodu ve `[]`.
- **Sonuç:** Geçti.

## T2

- **Girdi:** `POST /api/urunler` gövdesi `{"ad":"Kalem","marka":"X","stok_adedi":10}`.
- **Beklenen:** 201 durum kodu ve oluşan kaydın `id` alanı.
- **Gerçekleşen:** 201 durum kodu ve `id: 1`.
- **Sonuç:** Geçti.

## T3

- **Girdi:** `POST /api/urunler` gövdesi `{"marka":"X","stok_adedi":10}`; `ad` eksik.
- **Beklenen:** 400 durum kodu ve `hata` alanı.
- **Gerçekleşen:** 400 durum kodu ve `hata` alanı.
- **Sonuç:** Geçti.

## T4

- **Girdi:** `GET /api/urunler/9999`.
- **Beklenen:** 404 durum kodu ve `hata` alanı.
- **Gerçekleşen:** 404 durum kodu ve `hata` alanı.
- **Sonuç:** Geçti.

## T5

- **Girdi:** Ürün oluşturulduktan sonra `PUT /api/urunler/<id>` ile marka `Eski`den `Yeni`ye değiştirildi; ardından `GET` yapıldı.
- **Beklenen:** PUT 200, GET 200 ve marka `Yeni`.
- **Gerçekleşen:** PUT 200, GET 200 ve marka `Yeni`.
- **Sonuç:** Geçti.

## T6

- **Girdi:** Ürün oluşturulduktan sonra `DELETE /api/urunler/<id>`; ardından aynı id ile `GET`.
- **Beklenen:** DELETE 204 ve sonraki GET 404.
- **Gerçekleşen:** DELETE 204 ve sonraki GET 404.
- **Sonuç:** Geçti.

## T7

- **Girdi:** `ad` değeri `IRAK Kalem` olan kayıt için `?q=rak` ve `?q=rAk`.
- **Beklenen:** Her iki sorguda da 200 ve oluşturulan kayıt döndürülmeli.
- **Gerçekleşen:** İki sorgu da 200 verdi ve oluşturulan kaydı döndürdü.
- **Sonuç:** Geçti.

## T8

- **Girdi:** Aynı veritabanı yolu ile uygulama yeniden oluşturulduktan sonra oluşturulan kaydın `GET` sorgusu.
- **Beklenen:** Kayıt korunmalı ve GET 200 vermeli.
- **Gerçekleşen:** Kayıt korundu ve GET 200 verdi.
- **Sonuç:** Geçti.

## T9

- **Girdi:** `POST /api/urunler` isteğinde bozuk JSON gövdesi `{`.
- **Beklenen:** 400 durum kodu ve `hata` alanı.
- **Gerçekleşen:** 400 durum kodu ve `hata` alanı.
- **Sonuç:** Geçti.

## T10

- **Girdi:** `GET /`.
- **Beklenen:** 200, API adı ve endpoint listesinin bulunması.
- **Gerçekleşen:** 200; API adı ve `GET /api/urunler?q=` endpoint'i bulundu.
- **Sonuç:** Geçti.
