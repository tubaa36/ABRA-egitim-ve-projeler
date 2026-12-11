import json
import time


def dosya_oku(dosya_adi):
    """JSON dosyasından iki listeyi okur ve kümeye çevirir."""
    with open(dosya_adi, "r", encoding="utf-8") as f:
        veri = json.load(f)

    # Listelerde sadece sayı olmalı (bool da sayı sayılmasın)
    for x in veri["liste1"] + veri["liste2"]:
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise ValueError("Listelerde sadece sayı olmalı.")

    kume_a = set(veri["liste1"])
    kume_b = set(veri["liste2"])
    return kume_a, kume_b


def sure_olc(islem, *args):
    """Verilen işlemi çalıştırır, sonucu ve geçen süreyi döndürür."""
    baslangic = time.perf_counter()
    sonuc = islem(*args)
    bitis = time.perf_counter()
    return sonuc, bitis - baslangic


def birlesim(a, b):
    return a | b


def kesisim(a, b):
    return a & b


def fark(a, b):
    return a - b


def main():
    dosya_adi = input("JSON dosyasının adını girin (örn: girdi.json): ").strip()

    try:
        kume_a, kume_b = dosya_oku(dosya_adi)
    except FileNotFoundError:
        print("Hata: Dosya bulunamadı.")
        return
    except json.JSONDecodeError:
        print("Hata: Dosya geçerli bir JSON değil.")
        return
    except KeyError:
        print("Hata: JSON içinde 'liste1' ve 'liste2' anahtarları olmalı.")
        return
    except ValueError as e:
        print("Hata:", e)
        return

    # Her işlemi çalıştır ve süresini ölç
    bir_sonuc, bir_sure = sure_olc(birlesim, kume_a, kume_b)
    kes_sonuc, kes_sure = sure_olc(kesisim, kume_a, kume_b)
    fark_ab_sonuc, fark_ab_sure = sure_olc(fark, kume_a, kume_b)
    fark_ba_sonuc, fark_ba_sure = sure_olc(fark, kume_b, kume_a)

    # JSON küme saklayamaz, bu yüzden sıralı listeye çeviriyoruz
    sonuclar = {
        "kume_a": sorted(kume_a),
        "kume_b": sorted(kume_b),
        "birlesim": {"sonuc": sorted(bir_sonuc), "sure_saniye": bir_sure},
        "kesisim": {"sonuc": sorted(kes_sonuc), "sure_saniye": kes_sure},
        "fark_A_eksi_B": {"sonuc": sorted(fark_ab_sonuc), "sure_saniye": fark_ab_sure},
        "fark_B_eksi_A": {"sonuc": sorted(fark_ba_sonuc), "sure_saniye": fark_ba_sure},
    }

    with open("cikti.json", "w", encoding="utf-8") as f:
        json.dump(sonuclar, f, ensure_ascii=False, indent=4)

    print("İşlemler tamamlandı. Sonuçlar cikti.json dosyasına kaydedildi.")


if __name__ == "__main__":
    main()
