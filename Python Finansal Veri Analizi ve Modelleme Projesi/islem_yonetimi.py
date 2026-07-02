# islem_yonetimi.py - gelir gider ekleme listeleme ve silme islemlerini yazdim
from finans_modeli import Islem
from utils import yeni_id_olustur, tutar_al, tarih_al


def gelir_ekle(gelirler, giderler=None):
    print(20*"-", "Gelir Ekleme Ekrani", 20*"-")

    tumListe = gelirler
    if giderler is not None:
        tumListe = gelirler + giderler

    yeniId = yeni_id_olustur(tumListe)
    tutar = tutar_al()
    tarih = tarih_al()
    aciklama = input("Aciklama giriniz: ")

    yeniGelir = Islem(yeniId, tutar, tarih, aciklama, "gelir")
    gelirler.append(yeniGelir)
    print("Gelir basariyla eklendi!")


def gider_ekle(giderler, gelirler=None):
    print(20*"-", "Gider Ekleme Ekrani", 20*"-")

    tumListe = giderler
    if gelirler is not None:
        tumListe = gelirler + giderler

    yeniId = yeni_id_olustur(tumListe)
    tutar = tutar_al()
    tarih = tarih_al()
    aciklama = input("Aciklama giriniz: ")

    yeniGider = Islem(yeniId, tutar, tarih, aciklama, "gider")
    giderler.append(yeniGider)
    print("Gider basariyla eklendi!")


def islemleri_listele(gelirler, giderler):
    tumIslemler = gelirler + giderler

    if len(tumIslemler) == 0:
        print("Kayitli islem bulunmamaktadir.")
        return

    # tarihe gore siraliyorum
    tumIslemler.sort(key=lambda x: x.tarih)

    print("\n" + 20*"*", "TUM ISLEMLER", 20*"*")
    print("{:<5} {:<12} {:<8} {:<12} {}".format("ID", "Tarih", "Tip", "Tutar", "Aciklama"))
    print(65*"-")
    for islem in tumIslemler:
        print("{:<5} {:<12} {:<8} {:<12.2f} {}".format(
            islem.id, islem.tarih, islem.tip, islem.tutar, islem.aciklama
        ))
    print(65*"-")


def islem_sil(gelirler, giderler, id):
    try:
        id = int(id)
    except ValueError:
        print("ID sayisal olmalidir.")
        return False

    for islem in gelirler:
        if islem.id == id:
            gelirler.remove(islem)
            print("Gelir kaydi silindi.")
            return True

    for islem in giderler:
        if islem.id == id:
            giderler.remove(islem)
            print("Gider kaydi silindi.")
            return True

    print("Bu ID ye ait islem bulunamadi.")
    return False
