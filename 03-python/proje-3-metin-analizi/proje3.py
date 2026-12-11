import re
import time
from collections import Counter

# Kelime = sadece harflerden oluşan dizi (rakam ve noktalama kelime sayılmaz)
KELIME_DESENI = re.compile(r"[^\W\d_]+")


def turkce_kucuk(s):
    """Türkçe'ye uygun küçük harfe çevirir (I -> ı, İ -> i)."""
    return s.replace("I", "ı").replace("İ", "i").lower()


def sure_olc(islem, *args):
    """İşlemi çalıştırır, sonucu ve geçen süreyi döndürür."""
    baslangic = time.perf_counter()
    sonuc = islem(*args)
    bitis = time.perf_counter()
    return sonuc, bitis - baslangic


def metin_al():
    """Metni dosyadan okur veya kullanıcıdan alır."""
    dosya = input("Metin dosyasının adı (dosya yoksa boş bırakıp Enter'a bas): ").strip()
    if dosya:
        with open(dosya, "r", encoding="utf-8") as f:
            return f.read(), dosya
    metin = input("Metni yazın: ")
    return metin, "kullanici_girdisi"


def metin_analiz(metin):
    """Kelime sayısı, en sık kelime, cümle sayısı, ortalama kelime uzunluğu."""
    kelimeler = [turkce_kucuk(k) for k in KELIME_DESENI.findall(metin)]
    toplam = len(kelimeler)

    # Cümle = . ! ? işaretlerine göre bölünen, boş olmayan parçalar
    cumleler = [c for c in re.split(r"[.!?…]+", metin) if c.strip()]

    if toplam == 0:
        return {"toplam_kelime": 0, "en_sik_kelime": "-", "en_sik_adet": 0,
                "cumle_sayisi": len(cumleler), "ortalama_uzunluk": 0.0}

    en_sik, adet = Counter(kelimeler).most_common(1)[0]
    ortalama = sum(len(k) for k in kelimeler) / toplam

    return {"toplam_kelime": toplam, "en_sik_kelime": en_sik, "en_sik_adet": adet,
            "cumle_sayisi": len(cumleler), "ortalama_uzunluk": ortalama}


def kelime_ara(metin, aranan):
    """Aranan kelimenin kaç kez geçtiğini bulur (büyük/küçük harf fark etmez)."""
    hedef = turkce_kucuk(aranan)
    kelimeler = [turkce_kucuk(k) for k in KELIME_DESENI.findall(metin)]
    return kelimeler.count(hedef)


def kelime_degistir(metin, aranan, yeni):
    """Aranan kelimeyi yeni kelimeyle değiştirir. (yeni_metin, değişen_sayı) döndürür."""
    hedef = turkce_kucuk(aranan)
    sayac = 0

    def degistir(eslesme):
        nonlocal sayac
        if turkce_kucuk(eslesme.group()) == hedef:
            sayac += 1
            # Orijinal kelime büyük harfle başlıyorsa yeni kelime de öyle başlasın
            if eslesme.group()[0].isupper():
                return yeni[:1].upper() + yeni[1:]
            return yeni
        return eslesme.group()

    yeni_metin = KELIME_DESENI.sub(degistir, metin)
    return yeni_metin, sayac


def main():
    try:
        metin, kaynak = metin_al()
    except FileNotFoundError:
        print("Hata: Dosya bulunamadı.")
        return

    if not metin.strip():
        print("Hata: Metin boş.")
        return

    # 1) Analiz
    analiz, analiz_sure = sure_olc(metin_analiz, metin)
    print("\n--- Metin Analizi ---")
    print(f"Toplam kelime sayısı : {analiz['toplam_kelime']}")
    print(f"En sık kullanılan    : {analiz['en_sik_kelime']} ({analiz['en_sik_adet']} kez)")
    print(f"Cümle sayısı         : {analiz['cumle_sayisi']}")
    print(f"Ortalama kelime uzun.: {analiz['ortalama_uzunluk']:.2f}")

    # 2) Arama
    aranan = input("\nAranacak kelime: ").strip()
    adet, arama_sure = sure_olc(kelime_ara, metin, aranan)
    print(f"'{aranan}' kelimesi {adet} kez geçiyor.")

    # 3) Değiştirme (kullanıcı onay verirse)
    degisen = 0
    degistirme_sure = 0.0
    yeni_kelime = "-"
    yapildi = False

    if adet > 0:
        onay = input("Bu kelime değiştirilsin mi? (e/h): ").strip().lower()
        if onay == "e":
            yeni_kelime = input("Yeni kelime: ").strip()
            (yeni_metin, degisen), degistirme_sure = sure_olc(
                kelime_degistir, metin, aranan, yeni_kelime)
            with open("guncel_metin.txt", "w", encoding="utf-8") as f:
                f.write(yeni_metin)
            yapildi = True
            print(f"{degisen} kelime değiştirildi. Yeni metin guncel_metin.txt dosyasına kaydedildi.")

    # 4) Rapor
    with open("operation_report.txt", "w", encoding="utf-8") as f:
        f.write("=== OPERATION REPORT ===\n\n")
        f.write(f"Kaynak: {kaynak}\n\n")
        f.write("-- Metin Analizi --\n")
        f.write(f"Toplam kelime sayısı     : {analiz['toplam_kelime']}\n")
        f.write(f"En sık kullanılan kelime : {analiz['en_sik_kelime']} ({analiz['en_sik_adet']} kez)\n")
        f.write(f"Cümle sayısı             : {analiz['cumle_sayisi']}\n")
        f.write(f"Ortalama kelime uzunluğu : {analiz['ortalama_uzunluk']:.2f}\n")
        f.write(f"Analiz süresi            : {analiz_sure:.8f} saniye\n\n")
        f.write("-- Arama --\n")
        f.write(f"Aranan kelime            : {aranan}\n")
        f.write(f"Eşleşme sayısı           : {adet}\n")
        f.write(f"Arama süresi             : {arama_sure:.8f} saniye\n\n")
        f.write("-- Değiştirme --\n")
        if yapildi:
            f.write(f"Yeni kelime              : {yeni_kelime}\n")
            f.write(f"Değiştirilen kelime sayısı: {degisen}\n")
            f.write(f"Değiştirme süresi        : {degistirme_sure:.8f} saniye\n")
        else:
            f.write("Değiştirme işlemi yapılmadı.\n")

    print("Rapor operation_report.txt dosyasına yazıldı.")


if __name__ == "__main__":
    main()