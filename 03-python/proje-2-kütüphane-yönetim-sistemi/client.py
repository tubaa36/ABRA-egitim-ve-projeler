import sys

import zmq
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QTabWidget, QTableWidget, QTableWidgetItem,
                             QLineEdit, QPushButton, QFormLayout, QMessageBox,
                             QSpinBox, QHeaderView)

ADRES = "tcp://localhost:5555"


class Istemci:
    """ZeroMQ REQ soketiyle sunucuya JSON istek gönderir."""

    def __init__(self, adres):
        self.adres = adres
        self.context = zmq.Context()
        self.soket = None
        self._baglan()

    def _baglan(self):
        if self.soket is not None:
            self.soket.close(linger=0)
        self.soket = self.context.socket(zmq.REQ)
        self.soket.setsockopt(zmq.RCVTIMEO, 3000)
        self.soket.setsockopt(zmq.SNDTIMEO, 3000)
        self.soket.setsockopt(zmq.LINGER, 0)
        self.soket.connect(self.adres)

    def gonder(self, istek):
        try:
            self.soket.send_json(istek)
            return self.soket.recv_json()
        except zmq.Again:
            # REQ soketi cevap gelmeyince kilitlenir, yeniden kuruyoruz
            self._baglan()
            return {"basarili": False,
                    "hata": "Sunucuya ulaşılamadı. server.py çalışıyor mu?"}


class Pencere(QWidget):
    def __init__(self):
        super().__init__()
        self.istemci = Istemci(ADRES)
        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(780, 500)

        ana = QVBoxLayout(self)
        sekmeler = QTabWidget()
        ana.addWidget(sekmeler)
        sekmeler.addTab(self.kitaplar_sekmesi(), "Kitaplar")
        sekmeler.addTab(self.ekle_sekmesi(), "Kitap Ekle")
        sekmeler.addTab(self.odunc_sekmesi(), "Ödünç Al")
        sekmeler.addTab(self.iade_sekmesi(), "İade Et")

        self.listele(sessiz=True)

    # ---------- Sekmeler ----------
    def kitaplar_sekmesi(self):
        sayfa = QWidget()
        düzen = QVBoxLayout(sayfa)

        ust = QHBoxLayout()
        self.arama_kutusu = QLineEdit()
        self.arama_kutusu.setPlaceholderText("Kitap adı veya yazar ara...")
        self.arama_kutusu.returnPressed.connect(self.ara)
        ara_btn = QPushButton("Ara")
        ara_btn.clicked.connect(self.ara)
        listele_btn = QPushButton("Tümünü Listele")
        listele_btn.clicked.connect(lambda: self.listele())
        ust.addWidget(self.arama_kutusu)
        ust.addWidget(ara_btn)
        ust.addWidget(listele_btn)
        düzen.addLayout(ust)

        self.tablo = QTableWidget(0, 5)
        self.tablo.setHorizontalHeaderLabels(["ISBN", "Kitap Adı", "Yazar", "Toplam", "Mevcut"])
        self.tablo.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        düzen.addWidget(self.tablo)
        return sayfa

    def ekle_sekmesi(self):
        sayfa = QWidget()
        form = QFormLayout(sayfa)
        self.ekle_ad = QLineEdit()
        self.ekle_yazar = QLineEdit()
        self.ekle_isbn = QLineEdit()
        self.ekle_adet = QSpinBox()
        self.ekle_adet.setRange(1, 1000)
        btn = QPushButton("Kitabı Ekle")
        btn.clicked.connect(self.ekle)
        form.addRow("Kitap adı:", self.ekle_ad)
        form.addRow("Yazar:", self.ekle_yazar)
        form.addRow("ISBN:", self.ekle_isbn)
        form.addRow("Adet:", self.ekle_adet)
        form.addRow(btn)
        return sayfa

    def odunc_sekmesi(self):
        sayfa = QWidget()
        form = QFormLayout(sayfa)
        self.odunc_isbn = QLineEdit()
        self.odunc_kisi = QLineEdit()
        btn = QPushButton("Ödünç Al")
        btn.clicked.connect(self.odunc_al)
        form.addRow("Kitap ISBN:", self.odunc_isbn)
        form.addRow("Ad soyad:", self.odunc_kisi)
        form.addRow(btn)
        return sayfa

    def iade_sekmesi(self):
        sayfa = QWidget()
        form = QFormLayout(sayfa)
        self.iade_isbn = QLineEdit()
        self.iade_kisi = QLineEdit()
        btn = QPushButton("İade Et")
        btn.clicked.connect(self.iade_et)
        form.addRow("Kitap ISBN:", self.iade_isbn)
        form.addRow("Ad soyad:", self.iade_kisi)
        form.addRow(btn)
        return sayfa

    # ---------- Yardımcılar ----------
    def tabloyu_doldur(self, kitaplar):
        self.tablo.setRowCount(len(kitaplar))
        for satir, k in enumerate(kitaplar):
            for sutun, anahtar in enumerate(["isbn", "ad", "yazar", "adet", "mevcut"]):
                self.tablo.setItem(satir, sutun, QTableWidgetItem(str(k[anahtar])))

    def sonucu_goster(self, yanit):
        """Hata varsa uyarı, başarılıysa bilgi kutusu gösterir."""
        if yanit.get("basarili"):
            QMessageBox.information(self, "Başarılı", yanit.get("mesaj", "İşlem tamamlandı."))
        else:
            QMessageBox.warning(self, "Hata", yanit.get("hata", "Bilinmeyen hata."))

    # ---------- İşlemler ----------
    def listele(self, sessiz=False):
        yanit = self.istemci.gonder({"islem": "listele"})
        if yanit.get("basarili"):
            self.tabloyu_doldur(yanit["veri"])
        elif not sessiz:
            self.sonucu_goster(yanit)

    def ara(self):
        yanit = self.istemci.gonder({"islem": "ara", "aranan": self.arama_kutusu.text()})
        if yanit.get("basarili"):
            self.tabloyu_doldur(yanit["veri"])
        else:
            self.sonucu_goster(yanit)

    def ekle(self):
        yanit = self.istemci.gonder({
            "islem": "ekle",
            "ad": self.ekle_ad.text(),
            "yazar": self.ekle_yazar.text(),
            "isbn": self.ekle_isbn.text(),
            "adet": self.ekle_adet.value(),
        })
        self.sonucu_goster(yanit)
        if yanit.get("basarili"):
            self.ekle_ad.clear()
            self.ekle_yazar.clear()
            self.ekle_isbn.clear()
            self.ekle_adet.setValue(1)
            self.listele(sessiz=True)

    def odunc_al(self):
        yanit = self.istemci.gonder({"islem": "odunc_al",
                                     "isbn": self.odunc_isbn.text(),
                                     "alan": self.odunc_kisi.text()})
        self.sonucu_goster(yanit)
        if yanit.get("basarili"):
            self.listele(sessiz=True)

    def iade_et(self):
        yanit = self.istemci.gonder({"islem": "iade_et",
                                     "isbn": self.iade_isbn.text(),
                                     "alan": self.iade_kisi.text()})
        self.sonucu_goster(yanit)
        if yanit.get("basarili"):
            self.listele(sessiz=True)


def main():
    uygulama = QApplication(sys.argv)
    pencere = Pencere()
    pencere.show()
    sys.exit(uygulama.exec_())


if __name__ == "__main__":
    main()