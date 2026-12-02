import time

# Türk alfabesi (29 harf), alfabetik sırayla
KUCUK = "abcçdefgğhıijklmnoöprsştuüvyz"
BUYUK = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

# Atbash: her harf, alfabenin tersindeki karşılığıyla eşleşir.
# Küçük ve büyük harf tabloları ayrı olduğu için harf yapısı korunur.
# Tabloda olmayan karakterler (boşluk, noktalama, rakam) değişmez.
TABLO = str.maketrans(KUCUK + BUYUK, KUCUK[::-1] + BUYUK[::-1])


def atbash(metin):
    """Şifreler. Atbash kendi tersi olduğu için aynı fonksiyon çözer de."""
    return metin.translate(TABLO)


def sure_olc(islem, *args):
    """İşlemi çalıştırır, sonucu ve geçen süreyi döndürür."""
    baslangic = time.perf_counter()
    sonuc = islem(*args)
    bitis = time.perf_counter()
    return sonuc, bitis - baslangic


def main():
    giris_dosyasi = input("Metin dosyasının adını girin (örn: metin.txt): ").strip()
    sifreli_dosya = "sifreli.txt"
    cozulen_dosya = "cozulen.txt"
    rapor_dosyasi = "rapor.txt"

    # 1) Dosyadan oku (utf-8-sig: Not Defteri'nin eklediği BOM işaretini de temizler)
    try:
        with open(giris_dosyasi, "r", encoding="utf-8-sig") as f:
            orijinal = f.read()
    except FileNotFoundError:
        print("Hata: Dosya bulunamadı.")
        return
    except UnicodeDecodeError:
        print("Hata: Dosya UTF-8 olarak kaydedilmemiş.")
        return

    if not orijinal.strip():
        print("Hata: Dosya boş.")
        return

    # 2) Şifrele ve ayrı dosyaya yaz
    sifreli, sifreleme_sure = sure_olc(atbash, orijinal)
    with open(sifreli_dosya, "w", encoding="utf-8") as f:
        f.write(sifreli)
    print(f"Şifrelendi -> {sifreli_dosya}")

    # 3) Şifreli dosyayı oku, çöz ve başka dosyaya yaz
    with open(sifreli_dosya, "r", encoding="utf-8") as f:
        okunan_sifreli = f.read()
    cozulen, cozme_sure = sure_olc(atbash, okunan_sifreli)
    with open(cozulen_dosya, "w", encoding="utf-8") as f:
        f.write(cozulen)
    print(f"Çözüldü    -> {cozulen_dosya}")

    # 4) Çözülen metin başlangıç metniyle aynı mı?
    ayni = cozulen == orijinal
    print("Kontrol: çözülen metin orijinalle", "AYNI." if ayni else "FARKLI!")

    # 5) Rapor
    with open(rapor_dosyasi, "w", encoding="utf-8") as f:
        f.write("=== ATBASH RAPORU ===\n\n")
        f.write("-- Şifreleme --\n")
        f.write(f"Giriş dosyası  : {giris_dosyasi}\n")
        f.write(f"Çıkış dosyası  : {sifreli_dosya}\n")
        f.write(f"Süre           : {sifreleme_sure:.8f} saniye\n\n")
        f.write("-- Şifre Çözme --\n")
        f.write(f"Giriş dosyası  : {sifreli_dosya}\n")
        f.write(f"Çıkış dosyası  : {cozulen_dosya}\n")
        f.write(f"Süre           : {cozme_sure:.8f} saniye\n\n")
        f.write("-- Doğrulama --\n")
        f.write("Çözülen metin orijinalle aynı: " + ("Evet" if ayni else "Hayır") + "\n")

    print(f"Rapor -> {rapor_dosyasi}")


if __name__ == "__main__":
    main()