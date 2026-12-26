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

## PowerShell Ekran Görüntüsü Komutları

Önce ayrı bir PowerShell terminalinde uygulamayı başlatın:

```powershell
Set-Location "C:\Users\galax\OneDrive\Desktop\stok-api"
python app.py
```

İkinci terminalde yanıtları çalıştırıp görüntülenecek sonuçları inceleyin. Tam ekran görüntüsü almak için, komut çalıştıktan sonra yanıt görünürken aşağıdaki ekran yakalama komutlarından birini çalıştırabilirsiniz. Komutların örnekleri birincil ekranı belirtilen dosyaya kaydeder.

### GET /

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/" -Method Get | ConvertTo-Json -Depth 5
```

### POST 201

```powershell
$govde = @{ ad = "Kalem"; marka = "X"; stok_adedi = 10 } | ConvertTo-Json
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/urunler" -Method Post -ContentType "application/json" -Body $govde | ConvertTo-Json -Depth 5
```

### POST 400

```powershell
$govde = @{ marka = "X"; stok_adedi = 10 } | ConvertTo-Json
try {
    Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/urunler" -Method Post -ContentType "application/json" -Body $govde
} catch {
    $_.ErrorDetails.Message
}
```

### GET 404

```powershell
try {
    Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/urunler/9999" -Method Get
} catch {
    $_.ErrorDetails.Message
}
```

### Çıktıyı PNG olarak yakalama

Aşağıdaki komutu yanıt görünürken çalıştırın; birincil ekranı `screenshots` klasörüne kaydeder:

```powershell
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
$bounds = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$bitmap = New-Object System.Drawing.Bitmap($bounds.Width, $bounds.Height)
$graphics = [System.Drawing.Graphics]::FromImage($bitmap)
$graphics.CopyFromScreen($bounds.Location, [System.Drawing.Point]::Empty, $bounds.Size)
$bitmap.Save((Join-Path "screenshots" "ekran.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$graphics.Dispose()
$bitmap.Dispose()
```

Her duruma özel dosya adıyla kaydetmek için `ekran.png` yerine `get-root.png`, `post-201.png`, `post-400.png` veya `get-404.png` kullanabilirsiniz.

## GitHub

https://github.com/OktayEren1903/stok-api
