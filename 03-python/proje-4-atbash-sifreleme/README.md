# Proje 4: Türkçe Karakter Destekli Atbash Şifreleme

Program bir metin dosyasını Atbash yöntemiyle şifreler, şifreli metni
çözer ve her işlemin süresini rapor.txt dosyasına kaydeder.

## Çalıştırma

python proje4.py

Dosya adı olarak metin.txt girin. Çıktılar: sifreli.txt, cozulen.txt, rapor.txt

## Kurallar

- Türk alfabesi (29 harf) kullanılır: a b c ç d e f g ğ h ı i j k l m n o ö
  p r s ş t u ü v y z. İlk harf son harfle eşleşir (a-z, b-y, c-v, ç-ü ...).
  Ortadaki harf (l) kendisiyle eşleşir.
- Büyük ve küçük harf için ayrı tablo vardır, bu yüzden harf yapısı korunur.
- Boşluk, noktalama işaretleri ve rakamlar değişmez.
- Türk alfabesinde olmayan harfler (q, w, x) değişmeden kalır.
- Atbash kendi tersi olduğu için şifreleme ve çözme aynı tabloyla yapılır.
  Şifreli metin çözülünce başlangıç metni elde edilir.
