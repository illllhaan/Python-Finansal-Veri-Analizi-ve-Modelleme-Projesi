# finans_modeli.py - Islem sinifini tanimladim

class Islem:
    def __init__(self, id, tutar, tarih, aciklama, tip):
        self.id = int(id)
        self.tutar = float(tutar)
        self.tarih = tarih
        self.aciklama = aciklama
        self.tip = tip  # gelir veya gider olacak

    def bilgi_goster(self):
        print(f"ID: {self.id} | Tarih: {self.tarih} | Tip: {self.tip} | Tutar: {self.tutar} | Aciklama: {self.aciklama}")

    def sozluk_yap(self):
        # csv islemleri icin sozluge cevirdim
        return {
            "id": self.id,
            "tutar": self.tutar,
            "tarih": self.tarih,
            "aciklama": self.aciklama,
            "tip": self.tip
        }

    def __str__(self):
        return "{} | {} | {} | {} | {}".format(self.id, self.tarih, self.tip, self.tutar, self.aciklama)
