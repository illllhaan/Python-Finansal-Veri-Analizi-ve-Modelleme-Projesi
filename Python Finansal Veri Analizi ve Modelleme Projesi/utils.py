# utils.py - yardimci fonksiyonlari buraya yazdim
from datetime import datetime


def yeni_id_olustur(liste):
    # listedeki en buyuk id yi bulup 1 artiriyorum
    if len(liste) == 0:
        return 1
    enBuyukId = 0
    for islem in liste:
        if islem.id > enBuyukId:
            enBuyukId = islem.id
    return enBuyukId + 1


def tarih_kontrol(tarih):
    # tarihin YYYY-MM-DD formatinda olup olmadigini kontrol ediyorum
    try:
        datetime.strptime(tarih, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def sayi_kontrol(deger):
    # sayiya donusturulebilir mi kontrol ediyorum
    try:
        float(deger)
        return True
    except ValueError:
        return False


def menu_goster():
    print(20*"-")
    print("KISISEL FINANS VE HARCAMA TAKIP SISTEMI")
    print(20*"-")
    print("1. Gelir Ekle")
    print("2. Gider Ekle")
    print("3. Listele")
    print("4. Analiz Yap")
    print("5. Grafik Goster")
    print("6. CSV Kaydet")
    print("7. Cikis")
    print(20*"-")


def tutar_al():
    while True:
        try:
            tutar = float(input("Tutar giriniz: "))
            if tutar > 0:
                return tutar
            else:
                print("Tutar sifirdan buyuk olmalidir.")
        except ValueError:
            print("Lutfen gecerli bir sayi giriniz.")


def tarih_al():
    while True:
        tarih = input("Tarih giriniz (YYYY-MM-DD): ")
        if tarih_kontrol(tarih):
            return tarih
        else:
            print("Hatali format. Ornek: 2026-06-01")
