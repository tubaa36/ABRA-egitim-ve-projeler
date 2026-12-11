# Proje 3: Metin Analizi, Kelime Arama ve Değiştirme

Bu proje, kullanıcıdan alınan veya seçilen bir `.txt` dosyasından okunan metni analiz eden, belirlenen kelimeyi metin içinde arayan ve kullanıcının onayı halinde yeni kelimeyle değiştirerek tüm istatistikleri ve işlem sürelerini `operation_report.txt` dosyasına kaydeden bir Python uygulamasıdır.

## Kelime ve Cümle Ayrım Kuralları
- **Kelime Ayrımı:** `re` (Regular Expressions) modülü ile `[^\W\d_]+` deseni kullanılarak yalnızca harflerden oluşan diziler kelime kabul edilir; sayılar, alt çizgi ve noktalama işaretleri kelime sayımına dâhil edilmez.
- **Türkçe Karakter Duyarlılığı:** Karşılaştırma ve sayım işlemlerinde Türkçe alfabe kurallarına uygun küçük harf dönüşümü (`I -> ı`, `İ -> i`) uygulanarak büyük/küçük harf farkı ortadan kaldırılır.
- **Cümle Ayrımı:** Metin `.`, `!`, `?` ve `…` noktalama işaretlerine göre bölünür ve boş olmayan anlamlı parçalar cümle olarak sayılır.

## Özellikler
- **Metin Analizi:** Toplam kelime sayısını, en sık kullanılan kelimeyi (ve geçme adedini), cümle sayısını ve ortalama kelime uzunluğunu hesaplar.
- **Kelime Arama ve Onaylı Değiştirme:** Aranan kelimenin metinde kaç kez geçtiğini bulur; kullanıcı `e` (evet) onayı verirse ilgili kelimeleri yeni kelimeyle değiştirir ve güncellenmiş metni `guncel_metin.txt` dosyasına kaydeder.
- **Hassas Süre Ölçümü ve Raporlama:** Analiz, arama ve değiştirme işlemlerinin sürelerini `time.perf_counter()` ile ayrı ayrı ölçer ve sonuçları `operation_report.txt` dosyasına yazar.

## Dosya Yapısı
- `proje3.py`: Ana uygulama kaynak kodu.
- `metin.txt`: Analiz ve test işlemleri için kullanılan örnek giriş metni.
- `guncel_metin.txt`: Kelime değiştirme işlemi onaylandığında oluşturulan güncellenmiş metin dosyası.
- `operation_report.txt`: Metin analizi, arama/değiştirme sonuçları ve işlem sürelerini içeren rapor dosyası.

## Nasıl Çalıştırılır?
1. Terminalde proje klasörünün bulunduğu dizine gidin ve programı çalıştırın:
   ```bash
   python3 proje3.py
   ```
