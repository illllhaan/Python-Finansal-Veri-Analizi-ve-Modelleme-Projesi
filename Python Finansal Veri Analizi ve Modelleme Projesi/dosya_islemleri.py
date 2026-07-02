# dosya_islemleri.py - csv okuma ve yazma islemlerini buraya yazdim
import csv
from finans_modeli import Islem


def csv_kaydet(dosyaAdi, gelirler, giderler):
    try:
        file = open(dosyaAdi, "w", newline="", encoding="utf-8-sig")
        alanlar = ["id", "tutar", "tarih", "aciklama", "tip"]
        writer = csv.DictWriter(file, fieldnames=alanlar)
        writer.writeheader()

        for islem in gelirler + giderler:
            writer.writerow(islem.sozluk_yap())

        file.close()
        print("Veriler CSV dosyasina kaydedildi:", dosyaAdi)
    except Exception as hata:
        print("Kaydetme sirasinda hata olustu:", hata)


def csv_oku(dosyaAdi):
    gelirler = []
    giderler = []

    try:
        file = open(dosyaAdi, "r", encoding="utf-8-sig")
        reader = csv.DictReader(file)

        for satir in reader:
            yeniIslem = Islem(
                satir["id"],
                satir["tutar"],
                satir["tarih"],
                satir["aciklama"],
                satir["tip"]
            )
            if satir["tip"] == "gelir":
                gelirler.append(yeniIslem)
            elif satir["tip"] == "gider":
                giderler.append(yeniIslem)

        file.close()
        print("CSV dosyasi okundu:", dosyaAdi)

    except FileNotFoundError:
        print("CSV dosyasi bulunamadi. Bos liste ile baslanacak.")
    except Exception as hata:
        print("Okuma sirasinda hata olustu:", hata)

    return gelirler, giderler
