# AI Notları

## Prompt 1: Plan ve endpoint tasarımı

- **Tarih:** 26.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** Plan ve endpoint tasarımı
- **Prompt tam metni:**

```text
Python 3.11+, Flask ve sqlite3 ile "Ürün Stok Takibi" REST API geliştireceğiz (küçük dükkân esnafı için). 5 adımda ilerleyeceğiz. Bu adımda dosya yapısını oluştur: app.py (create_app(db_path)), db.py, schema.sql, requirements.txt (flask, pytest), tests/, screenshots/, README.md, AI_NOTLARI.md, TEST_NOTLARI.md, .gitignore (*.db, .env, __pycache__, .venv). Sadece GET / endpoint'ini yaz: API adı ve endpoint listesi dönsün.
Planlanan endpointler: GET /api/urunler (?q= ile arama), GET /api/urunler/<id>, POST /api/urunler, PUT ve DELETE /api/urunler/<id>.
```

- **Yanıt özeti:** Proje iskeleti ve GET / oluşturuldu; pytest sonucu 1 passed.
- **Karar:** Kabul edildi.
- **Gerekçe:** İstenen dosya yapısı ve ana endpoint sağlandı.

## Prompt 2: Veritabanı şeması ve bağlantısı

- **Tarih:** 26.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** Veritabanı şeması ve bağlantısı
- **Prompt tam metni:**

```text
schema.sql ve db.py dosyalarını kontrol et, eksikleri tamamla. Tablo urun: id INTEGER PRIMARY KEY AUTOINCREMENT, ad TEXT NOT NULL, marka TEXT NOT NULL, stok_adedi INTEGER, olusturma TEXT DEFAULT CURRENT_TIMESTAMP. Şema yoksa oluşturulsun, veriler yeniden başlatmada korunsun, her istekten sonra bağlantı kapansın.
```

- **Yanıt özeti:** urun tablosu, şema başlatma ve teardown_appcontext ile bağlantı kapatma eklendi.
- **Karar:** Kabul edildi.
- **Gerekçe:** Kalıcılık ve bağlantı kapatma gereksinimlerini karşılıyor.

## Prompt 3: CRUD, doğrulama ve hata yönetimi

- **Tarih:** 26.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** CRUD, doğrulama ve hata yönetimi
- **Prompt tam metni:**

```text
Kalan endpointleri yaz: GET /api/urunler (?q=), GET /api/urunler/<id>, POST /api/urunler, PUT ve DELETE /api/urunler/<id>. Başarı kodları: GET/PUT 200, POST 201, DELETE 204. Olmayan id 404. ad zorunlu, boş olmayan, en fazla 200 karakter; marka zorunlu, boş olmayan; stok_adedi isteğe bağlı, 0-1000000 arası tam sayı (true/false ve ondalık yok). PUT'ta ad ve marka zorunlu. Bozuk JSON, nesne olmayan gövde, eksik veya hatalı alan 400. Tüm hatalar (404, 405, 500 dahil) {"hata": "açıklama"} olsun. ?q= adda büyük/küçük harf duyarsız arasın (Türkçe İ/ı/I dahil), boşsa hepsi dönsün. Sorgular parametreli olsun.
```

- **Yanıt özeti:** CRUD endpoint'leri, doğrulamalar, Türkçe arama fonksiyonu ve JSON hata yanıtları eklendi; 4 passed.
- **Karar:** Kabul edildi, sonradan düzeltildi.
- **Gerekçe:** Yanıtlarda Türkçe harfler kaçış koduyla göründüğü için app.json.ensure_ascii = False eklendi. Çok büyük id değeri 500 döndürdüğü için 404 döndüren hata yakalayıcı eklendi.

## Prompt 4: Testler

- **Tarih:** 26.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** Testler
- **Prompt tam metni:**

```text
tests/ içine en az 10 pytest testi yaz, her biri tmp_path ile ayrı veritabanı kullansın: T1 boş liste 200 []; T2 geçerli POST 201 ve id; T3 ad eksik 400; T4 id 9999 404; T5 PUT ile marka değişip GET'te görünsün; T6 DELETE 204 sonra GET 404; T7 kısmi ve karışık harfli arama; T8 uygulama yeniden oluşturulunca kayıt korunsun; T9 bozuk JSON 400; T10 GET / 200 ve endpoint listesi. pytest'i çalıştır, hataları düzelt. TEST_NOTLARI.md'yi gerçek sonuçlarla T1-T10 sırasıyla doldur (girdi, beklenen, gerçekleşen, geçti/kaldı).
```

- **Yanıt özeti:** T1-T10 testleri ve TEST_NOTLARI.md oluşturuldu; 10 passed.
- **Karar:** Kabul edildi.
- **Gerekçe:** Şartnamedeki on senaryoyu karşılıyor ve her test ayrı veritabanı kullanıyor.

## Prompt 5: Son kontrol, hata ayıklama ve belgeler

- **Tarih:** 26.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** Son kontrol, hata ayıklama ve belgeler
- **Prompt tam metni:**

```text
Projeyi kontrol et ve hataları düzelt. README.md yaz: amaç, kurulum (pip install -r requirements.txt), çalıştırma, test (pytest), endpoint tablosu, GitHub bağlantısı: https://github.com/OktayEren1903/stok-api. AI_NOTLARI.md'ye boş şablon koy: tarih, araç, amaç, prompt tam metni, yanıt özeti, karar ve gerekçe. GET /, 201, 400 ve 404 ekran görüntüleri için PowerShell komutlarını ver.
```

- **Yanıt özeti:** README ve AI notu şablonu hazırlandı; 10 passed, kodda hata bulunmadığı belirtildi.
- **Karar:** Değiştirilerek kabul edildi.
- **Gerekçe:** README'deki gereksiz ve kişisel klasör yolu içeren ekran yakalama bölümü çıkarıldı.

## Diğer kullanılan araç

Claude (Anthropic); Copilot promptlarının hazırlanmasında, git ve ekran görüntüsü adımlarında, son kod kontrolünde, iki küçük düzeltmede (Türkçe karakter, büyük id) ve bu notlar ile raporun taslağında kullanıldı.

## Kod açıklamaları

### Route fonksiyonu (POST) – app.py

```python
ad = metin_al(data, "ad", maksimum=200)
marka = metin_al(data, "marka")
stok_adedi = stok_al(data)
cursor = db.execute(
    "INSERT INTO urun (ad, marka, stok_adedi) VALUES (?, ?, ?)",
    (ad, marka, stok_adedi),
)
db.commit()
```

POST route fonksiyonu (urun_olustur) önce gövdenin JSON nesnesi olup olmadığına ve bilinmeyen alan içerip içermediğine bakar. Sonra alanları tek tek doğrular. Hepsi geçerliyse kaydı ekler, commit ile kalıcı yapar, eklenen satırı tekrar okuyup 201 koduyla döndürür. Geçersiz bir şey varsa BadRequest fırlatılır ve 400 döner.

### Doğrulama koşulu (stok_adedi) – app.py

```python
if isinstance(value, bool) or not isinstance(value, int):
    raise BadRequest()
if value < 0 or value > 1000000:
    raise BadRequest()
```

Bu koşul stok_adedi değerini denetler. Python'da bool, int'in alt türü olduğu için true/false ayrıca reddedilir. Metin ve ondalık sayılar da reddedilir. Son olarak sayının 0 ile 1000000 arasında olması istenir.

