import json
import os
from datetime import datetime

import zmq

PORT = 5555
VERI_DOSYASI = "ornek.json"


def turkce_kucuk(s):
    """Türkçe'ye uygun küçük harf (I -> ı, İ -> i)."""
    return s.replace("I", "ı").replace("İ", "i").lower()


def esnek(s):
    """Aramada ı ve i harflerini aynı sayar (VICTOR ile Victor eşleşsin diye)."""
    return turkce_kucuk(s).replace("ı", "i")


def veri_yukle():
    if not os.path.exists(VERI_DOSYASI):
        return {"kitaplar": [], "oduncler": []}
    with open(VERI_DOSYASI, "r", encoding="utf-8") as f:
        return json.load(f)


def veri_kaydet(veri):
    with open(VERI_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=4)


def hata(mesaj):
    return {"basarili": False, "hata": mesaj}


def kitap_bul(veri, isbn):
    for k in veri["kitaplar"]:
        if k["isbn"] == isbn:
            return k
    return None


def listele(istek):
    veri = veri_yukle()
    return {"basarili": True, "veri": veri["kitaplar"]}


def ara(istek):
    aranan = esnek(str(istek.get("aranan", "")).strip())
    if not aranan:
        return hata("Aranacak kelimeyi girin.")
    veri = veri_yukle()
    bulunan = [k for k in veri["kitaplar"]
               if aranan in esnek(k["ad"]) or aranan in esnek(k["yazar"])]
    return {"basarili": True, "veri": bulunan, "mesaj": f"{len(bulunan)} kitap bulundu."}


def ekle(istek):
    ad = str(istek.get("ad", "")).strip()
    yazar = str(istek.get("yazar", "")).strip()
    isbn = str(istek.get("isbn", "")).strip()
    if not ad or not yazar or not isbn:
        return hata("Kitap adı, yazar ve ISBN boş olamaz.")
    try:
        adet = int(istek.get("adet"))
    except (TypeError, ValueError):
        return hata("Adet bir sayı olmalı.")
    if adet < 1:
        return hata("Adet en az 1 olmalı.")

    veri = veri_yukle()
    if kitap_bul(veri, isbn):
        return hata("Bu ISBN ile kayıtlı bir kitap zaten var.")

    veri["kitaplar"].append({"isbn": isbn, "ad": ad, "yazar": yazar,
                             "adet": adet, "mevcut": adet})
    veri_kaydet(veri)
    return {"basarili": True, "mesaj": f"'{ad}' kitabı eklendi."}


def odunc_al(istek):
    isbn = str(istek.get("isbn", "")).strip()
    alan = str(istek.get("alan", "")).strip()
    if not isbn or not alan:
        return hata("ISBN ve ad soyad boş olamaz.")

    veri = veri_yukle()
    kitap = kitap_bul(veri, isbn)
    if kitap is None:
        return hata("Bu ISBN ile kitap bulunamadı.")
    if kitap["mevcut"] < 1:
        return hata("Bu kitabın tüm kopyaları ödünç verilmiş.")
    for o in veri["oduncler"]:
        if o["isbn"] == isbn and o["alan"] == alan:
            return hata("Bu kişi bu kitabı zaten ödünç almış.")

    kitap["mevcut"] -= 1
    veri["oduncler"].append({"isbn": isbn, "alan": alan,
                             "tarih": datetime.now().strftime("%Y-%m-%d %H:%M")})
    veri_kaydet(veri)
    return {"basarili": True, "mesaj": f"'{kitap['ad']}' {alan} adına ödünç verildi."}


def iade_et(istek):
    isbn = str(istek.get("isbn", "")).strip()
    alan = str(istek.get("alan", "")).strip()
    if not isbn or not alan:
        return hata("ISBN ve ad soyad boş olamaz.")

    veri = veri_yukle()
    kayit = None
    for o in veri["oduncler"]:
        if o["isbn"] == isbn and o["alan"] == alan:
            kayit = o
            break
    if kayit is None:
        return hata("Bu kişiye ait böyle bir ödünç kaydı bulunamadı.")

    veri["oduncler"].remove(kayit)
    kitap = kitap_bul(veri, isbn)
    if kitap is not None:
        kitap["mevcut"] = min(kitap["mevcut"] + 1, kitap["adet"])
    veri_kaydet(veri)
    return {"basarili": True, "mesaj": "Kitap iade edildi."}


ISLEMLER = {
    "listele": listele,
    "ara": ara,
    "ekle": ekle,
    "odunc_al": odunc_al,
    "iade_et": iade_et,
}


def isle(istek):
    if not isinstance(istek, dict):
        return hata("Geçersiz istek biçimi.")
    fonksiyon = ISLEMLER.get(istek.get("islem"))
    if fonksiyon is None:
        return hata("Bilinmeyen işlem.")
    return fonksiyon(istek)


def main():
    context = zmq.Context()
    soket = context.socket(zmq.REP)
    soket.bind(f"tcp://*:{PORT}")
    print(f"Sunucu {PORT} portunda dinliyor... (Durdurmak için Ctrl+C)")

    try:
        while True:
            # 500 ms'de bir uyanır, böylece Ctrl+C çalışır
            if not soket.poll(500):
                continue
            ham = soket.recv()
            try:
                istek = json.loads(ham.decode("utf-8"))
                print("İstek:", istek)
                yanit = isle(istek)
            except (json.JSONDecodeError, UnicodeDecodeError):
                yanit = hata("İstek geçerli bir JSON değil.")
            except Exception as e:
                yanit = hata(f"Sunucu hatası: {e}")
            soket.send_json(yanit)
    except KeyboardInterrupt:
        print("\nSunucu kapatıldı.")
    finally:
        soket.close(linger=0)
        context.term()


if __name__ == "__main__":
    main()