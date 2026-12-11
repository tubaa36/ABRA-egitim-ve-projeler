# Proje 1: Kümelerle Temel İşlemler

Bu proje, kullanıcıdan alınan bir JSON dosyasındaki iki sayı listesini (`liste1` ve `liste2`) Python küme (`set`) veri yapısına dönüştürerek temel küme işlemlerini gerçekleştiren ve her işlemin çalışma süresini ayrı ayrı ölçerek yeni bir JSON dosyasına kaydeden bir Python uygulamasıdır.

## Özellikler
- **Hata Yönetimi:** Dosyanın bulunamaması (`FileNotFoundError`), bozuk JSON formatı (`JSONDecodeError`) veya eksik anahtar (`KeyError`) durumlarında program çökmeden kullanıcıya anlaşılır hata mesajları verir.
- **Küme İşlemleri:** İki küme üzerinde Birleşim (`A ∪ B`), Kesişim (`A ∩ B`) ve Fark (`A - B` ve `B - A`) işlemlerini uygular.
- **Hassas Süre Ölçümü:** `time.perf_counter()` kullanarak her bir küme işleminin çalışma süresini saniye cinsinden ayrı ayrı hesaplar.
- **JSON Çıktısı:** Elde edilen sonuçları sıralı listelere dönüştürerek işlem süreleriyle birlikte `cikti.json` dosyasına düzenli formatta kaydeder.

## Dosya Yapısı
- `proje1.py`: Ana Python kaynak kodu.
- `girdi.json`: `liste1` ve `liste2` sayı listelerini barındıran örnek girdi dosyası.
- `cikti.json`: Program çalıştırıldıktan sonra oluşturulan, işlem sonuçlarını ve sürelerini içeren çıktı dosyası.

## Nasıl Çalıştırılır?
1. Terminalde proje klasörünün bulunduğu dizine gidin.
2. Aşağıdaki komutla programı çalıştırın:
   ```bash
   python3 proje1.py
   ```
