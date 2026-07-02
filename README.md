# 📊 Python Finansal Veri Analizi ve Modelleme Projesi

Bu proje, bir işletmenin veya kurumun finansal verilerini analiz etmek, modellemek ve sonuçları anlamlı grafiklere dönüştürmek amacıyla Python ile geliştirilmiş kapsamlı bir veri analizi çalışmasıdır. 

Modüler bir yaklaşımla tasarlanan bu sistem; veri setlerinin okunmasından finansal hesaplamalara, sonuçların metin tabanlı raporlanmasından görselleştirilmesine kadar uçtan uca bir analiz süreci sunar.

---

## 🚀 Öne Çıkan Özellikler

- **Modüler Mimari:** Proje; dosya işlemleri, analiz, finansal modelleme ve görselleştirme olarak ayrı modüllere bölünerek temiz kod (clean code) prensiplerine uygun yazılmıştır.
- **Otomatik Raporlama:** Analiz sonuçları sistem tarafından otomatik olarak `ciktilar` klasörüne metin belgesi (`analiz_ciktisi.txt`) olarak aktarılır.
- **Detaylı Görselleştirme:** Veriler üzerinden aylık trend grafikleri, gelir-gider bar grafikleri ve oranları gösteren pasta grafikler oluşturularak `grafikler` klasörüne kaydedilir.
- **Jupyter Notebook Desteği:** Kodların adım adım çalıştırılıp test edilebilmesi için `main.ipynb` dosyası içerir.

---

## 📂 Proje Yapısı ve Dosyalar

Proje içerisindeki dizin ve dosyaların görevleri aşağıda listelenmiştir:

```text
ilhan_yigit_kocadere_YBS_24903001_PythonProje/
│
├── 📄 main.ipynb              # Projenin adım adım test edildiği ve çalıştırıldığı ana defter
├── 📄 analiz.py               # Veri setleri üzerindeki temel istatistiksel analiz fonksiyonları
├── 📄 finans_modeli.py        # Finansal metriklerin ve algoritmaların hesaplandığı modül
├── 📄 dosya_islemleri.py      # CSV dosyalarının okunması ve raporların kaydedilmesi
├── 📄 gorsellestirme.py       # Matplotlib/Seaborn kullanılarak grafiklerin oluşturulması
├── 📄 islem_yonetimi.py       # Modüller arası koordinasyonu sağlayan yönetim dosyası
├── 📄 utils.py                # Sistemin genelinde kullanılan yardımcı fonksiyonlar
├── 📄 verileri.csv            # Projede kullanılan örnek ham finansal veri seti
├── 📄 requirements.txt        # Projenin çalışması için gereken Python kütüphaneleri
│
├── 📁 ciktilar/               # Programın ürettiği analiz raporları
│   └── analiz_ciktisi.txt
│
└── 📁 grafikler/              # Oluşturulan görsel çıktıların kaydedildiği dizin
    ├── aylik_grafik.png
    ├── gelir_gider_bar.png
    └── pasta_grafik.png
