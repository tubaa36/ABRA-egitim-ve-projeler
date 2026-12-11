# Proje 2: ZeroMQ ve PyQt5 ile Kütüphane Yönetim Sistemi

İstemci ve sunucu mimarisine dayalı bir kütüphane yönetim sistemidir.

- **Sunucu (`server.py`):** ZeroMQ **REP** soketiyle 5555 portunu dinler. Kitap ve ödünç bilgilerini `ornek.json` dosyasında tutar, her istekten sonra dosyayı günceller ve sonucu JSON olarak geri gönderir.
- **İstemci (`client.py`):** PyQt5 masaüstü arayüzüdür. Kullanıcı işlemlerini JSON mesajı olarak ZeroMQ **REQ** soketiyle sunucuya gönderir ve gelen cevabı ekranda gösterir.
- Flask veya başka bir web sunucusu kullanılmaz; tüm iletişim ZeroMQ ve JSON üzerindendir.

## Özellikler
- **Listeleme:** Tüm kitaplar tabloda gösterilir.
- **Arama:** Kitap adı veya yazara göre arama (büyük/küçük harf duyarsız).
- **Ekleme:** Kitap adı, yazar, ISBN ve adet girilir. Boş alan, geçersiz adet ve aynı ISBN kontrol edilir.
- **Ödünç alma:** Kitabın var olup olmadığı ve rafta kopyası kalıp kalmadığı kontrol edilir; stok azaltılır ve ödünç kaydı tutulur.
- **İade etme:** İlgili ödünç kaydı doğrulanır, kayıt silinir ve stok artırılır.
- **Hata yönetimi:** Her hata kullanıcıya uyarı kutusuyla gösterilir. Sunucu kapalıysa istemci 3 saniye sonra "Sunucuya ulaşılamadı" uyarısı verir.

## Dosya Yapısı
- `server.py`: Sunucu uygulaması.
- `client.py`: PyQt5 arayüzlü istemci uygulaması.
- `ornek.json`: Kitap ve ödünç kayıtlarının tutulduğu örnek veri dosyası.

## Kurulum
```bash
pip install pyzmq PyQt5
```

## Nasıl Çalıştırılır?
Sunucu ve istemci ayrı terminallerde, bu klasörün içinden çalıştırılır:

1. Birinci terminal:
   ```bash
   python3 server.py
   ```
2. İkinci terminal:
   ```bash
   python3 client.py
   ```

## İstek ve Yanıt Örneği
İstek:
```json
{"islem": "odunc_al", "isbn": "9780000000003", "alan": "Ali"}
```
Başarılı yanıt:
```json
{"basarili": true, "mesaj": "'Sefiller' Ali adına ödünç verildi."}
```
Hatalı yanıt:
```json
{"basarili": false, "hata": "Bu kitabın tüm kopyaları ödünç verilmiş."}
```
