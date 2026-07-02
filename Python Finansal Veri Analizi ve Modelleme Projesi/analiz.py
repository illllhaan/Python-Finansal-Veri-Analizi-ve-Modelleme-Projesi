# analiz.py - pandas ve numpy ile veri analizi yapiyorum
import pandas as pd
import numpy as np


def verileri_dataframe_yap(gelirler, giderler):
    # gelir ve gider listelerini birlestirip dataframe yapiyorum
    veriler = []
    for islem in gelirler + giderler:
        veriler.append(islem.sozluk_yap())

    df = pd.DataFrame(veriler, columns=["id", "tutar", "tarih", "aciklama", "tip"])

    if len(df) > 0:
        df["tarih"] = pd.to_datetime(df["tarih"])
        df["tutar"] = pd.to_numeric(df["tutar"])
        df["ay"] = df["tarih"].dt.to_period("M").astype(str)

    return df


def toplam_gelir_gider(df):
    if len(df) == 0:
        return 0, 0, 0

    toplamGelir = df[df["tip"] == "gelir"]["tutar"].sum()
    toplamGider = df[df["tip"] == "gider"]["tutar"].sum()
    bakiye = toplamGelir - toplamGider

    return toplamGelir, toplamGider, bakiye


def aylik_analiz(df):
    # groupby kullanarak aylik ozet olusturdum
    if len(df) == 0:
        return pd.DataFrame()

    aylik = df.groupby(["ay", "tip"])["tutar"].sum().unstack(fill_value=0)

    if "gelir" not in aylik.columns:
        aylik["gelir"] = 0
    if "gider" not in aylik.columns:
        aylik["gider"] = 0

    aylik["bakiye"] = aylik["gelir"] - aylik["gider"]
    return aylik


def numpy_istatistik(df):
    # numpy ile ortalama min max ve standart sapma hesapliyorum
    if len(df) == 0:
        return {"ortalama": 0, "minimum": 0, "maksimum": 0, "standart_sapma": 0}

    tutarlar = np.array(df["tutar"])

    istatistik = {
        "ortalama": np.mean(tutarlar),
        "minimum": np.min(tutarlar),
        "maksimum": np.max(tutarlar),
        "standart_sapma": np.std(tutarlar)
    }

    return istatistik
