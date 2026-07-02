# gorsellestirme.py - matplotlib ile grafik olusturuyorum
import os
import matplotlib.pyplot as plt
from analiz import toplam_gelir_gider, aylik_analiz


def aylik_grafik(df):
    if len(df) == 0:
        print("Grafik icin veri bulunmamaktadir.")
        return

    if not os.path.exists("grafikler"):
        os.mkdir("grafikler")

    aylik = aylik_analiz(df)

    plt.figure(figsize=(8, 5))
    plt.plot(aylik.index, aylik["gelir"], marker="o", label="Gelir", color="green")
    plt.plot(aylik.index, aylik["gider"], marker="o", label="Gider", color="red")
    plt.title("Aylik Gelir ve Gider Grafigi")
    plt.xlabel("Ay")
    plt.ylabel("Tutar (TL)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("grafikler/aylik_grafik.png")
    plt.show()
    print("Grafik kaydedildi: grafikler/aylik_grafik.png")


def gelir_gider_bar(df):
    if len(df) == 0:
        print("Grafik icin veri bulunmamaktadir.")
        return

    if not os.path.exists("grafikler"):
        os.mkdir("grafikler")

    toplamGelir, toplamGider, bakiye = toplam_gelir_gider(df)

    plt.figure(figsize=(6, 4))
    plt.bar(["Gelir", "Gider"], [toplamGelir, toplamGider], color=["green", "red"])
    plt.title("Toplam Gelir ve Gider")
    plt.xlabel("Islem Tipi")
    plt.ylabel("Tutar (TL)")
    plt.tight_layout()
    plt.savefig("grafikler/gelir_gider_bar.png")
    plt.show()
    print("Grafik kaydedildi: grafikler/gelir_gider_bar.png")


def pasta_grafik(df):
    if len(df) == 0:
        print("Grafik icin veri bulunmamaktadir.")
        return

    if not os.path.exists("grafikler"):
        os.mkdir("grafikler")

    toplamGelir, toplamGider, bakiye = toplam_gelir_gider(df)

    if toplamGelir == 0 and toplamGider == 0:
        print("Pasta grafigi icin uygun veri bulunmamaktadir.")
        return

    plt.figure(figsize=(6, 6))
    plt.pie([toplamGelir, toplamGider], labels=["Gelir", "Gider"],
            autopct="%1.1f%%", colors=["green", "red"])
    plt.title("Gelir ve Gider Oranlari")
    plt.tight_layout()
    plt.savefig("grafikler/pasta_grafik.png")
    plt.show()
    print("Grafik kaydedildi: grafikler/pasta_grafik.png")
