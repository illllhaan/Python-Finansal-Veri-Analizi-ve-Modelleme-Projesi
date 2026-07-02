# Kişisel Finans ve Harcama Takip Sistemi

## Öğrenci Bilgileri

- Ad Soyad: İlhan Yiğit Kocadere
- Öğrenci No: 24903001
- Bölüm: Yönetim Bilişim Sistemleri
- GitHub Repo Linki: https://github.com/illllhaan/24903001-IlhanYigitKocadere-PythonProje

## Projenin Amacı

Bu proje Python Programlama II dersi final ödevi kapsamında hazırlanmıştır. Kullanıcıların gelir ve gider kayıtlarını tutmasını, CSV dosyasına kaydetmesini, Pandas ve NumPy ile analiz yapmasını ve Matplotlib ile görselleştirmesini sağlayan modüler bir konsol uygulamasıdır.

## Proje Dosya Yapısı

```
Ad_Soyad_OgrenciNo_Bolum/
├── main.ipynb
├── finans_modeli.py
├── islem_yonetimi.py
├── dosya_islemleri.py
├── analiz.py
├── gorsellestirme.py
├── utils.py
├── veriler.csv
├── requirements.txt
├── grafikler/
│   ├── aylik_grafik.png
│   ├── gelir_gider_bar.png
│   └── pasta_grafik.png
└── ciktilar/
    └── analiz_ciktisi.txt
```

## Modüllerin Görevleri

| Dosya | Açıklama |
|---|---|
| finans_modeli.py | Islem sınıfı tanımlanmıştır. |
| islem_yonetimi.py | Gelir/gider ekleme, listeleme ve silme işlemleri yapılır. |
| dosya_islemleri.py | CSV okuma ve yazma işlemleri yapılır. |
| analiz.py | Pandas ve NumPy ile veri analizi yapılır. |
| gorsellestirme.py | Matplotlib ile grafikler oluşturulur. |
| utils.py | Yardımcı fonksiyonlar (ID üretme, girdi alma, menü) bulunur. |
| main.ipynb | Proje açıklaması, örnek çalışma çıktıları ve konsol uygulaması bulunur. |

## Kullanılan Veri Yapıları

Projede iki temel liste kullanılmıştır:

```python
gelirler = []
giderler = []
```

Her eleman `Islem` sınıfından oluşturulmuş bir nesnedir.

## Kullanılan Kütüphaneler

- csv
- datetime
- os
- pandas
- numpy
- matplotlib

## Çalıştırma

1. Gerekli kütüphaneleri kurun: `pip install -r requirements.txt`
2. `main.ipynb` dosyasını Jupyter Notebook ile açın.
3. Hücreleri sırayla çalıştırın.
4. Konsol uygulamasını başlatmak için son hücredeki `# uygulamayi_calistir()` satırının yorumunu kaldırın.