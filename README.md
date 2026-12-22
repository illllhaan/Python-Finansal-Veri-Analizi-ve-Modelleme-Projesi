# Kişisel Finans ve Harcama Takip Sistemi

Gelir ve giderleri kaydeden, CSV'de saklayan, analiz edip grafiğe döken modüler Python konsol uygulaması. Python Programlama II dersi final projesidir.

![Gelir gider grafiği](Python%20Finansal%20Veri%20Analizi%20ve%20Modelleme%20Projesi/grafikler/aylik_grafik.png)

## Özellikler

- Gelir ve gider ekleme, listeleme, silme
- CSV'ye kaydetme ve CSV'den okuma
- pandas ile toplam, bakiye ve aylık analiz
- NumPy ile ortalama, minimum, maksimum ve standart sapma
- Matplotlib ile aylık, gelir-gider ve pasta grafikleri

## Modüller

| Dosya | Görevi |
|---|---|
| `main.ipynb` | Örnek çalışma ve uygulamanın başlatılması |
| `finans_modeli.py` | `Islem` sınıfı |
| `islem_yonetimi.py` | Ekleme, listeleme, silme |
| `dosya_islemleri.py` | CSV okuma ve yazma |
| `analiz.py` | pandas ve NumPy analizleri |
| `gorsellestirme.py` | Grafikler |
| `utils.py` | Menü, girdi kontrolü, ID üretme |

## Çalıştırma

```bash
cd "Python Finansal Veri Analizi ve Modelleme Projesi"
pip install -r requirements.txt notebook
jupyter notebook main.ipynb
```

Hücreleri sırayla çalıştır. Konsol menüsü için son hücredeki `uygulamayi_calistir()` satırının yorumunu kaldır.

## Geliştirici

İlhan Yiğit Kocadere, Kapadokya Üniversitesi, Yönetim Bilişim Sistemleri
