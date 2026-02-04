# Satış Verisi Analizi ve Görselleştirme Projesi

Bu proje, satış verilerini analiz etmek, veri setini işlemek ve önemli metrikleri görselleştirmek amacıyla geliştirildi. Python programlama dili ve veri analizi kütüphaneleri kullanılarak oluşturulan bu çalışma, ham veriyi anlamlı içgörülere dönüştürmeyi hedefler.

## Projenin Amacı

Proje, `data.csv` dosyasında bulunan satış verilerini kullanarak aşağıdaki analizleri gerçekleştirir:
1.  **Zaman Serisi Analizi**: Aylık bazda toplam satış trendlerinin incelenmesi.
2.  **Konum Bazlı Analiz**: En yüksek satış geliri elde edilen ülkelerin belirlenmesi ve sıralanması.
3.  **Ürün Analizi**: Miktar bazında en çok talep gören ürünlerin tespit edilmesi.

## Kullanılan Kütüphaneler

Projenin geliştirilmesinde aşağıdaki Python kütüphanelerinden yararlanıldı:

*   **pandas**: Veri manipülasyonu ve analizi için temel yapı taşı olarak kullanıldı. Dosya okuma (`read_csv`), veriyi temizleme, zaman serisi dönüşümleri (`to_datetime`) ve gruplama (`groupby`) işlemleri bu kütüphane ile gerçekleştirildi.
*   **matplotlib**: Verilerin görselleştirilmesi sürecinde temel grafik çizim aracı olarak kullanıldı. Şekil boyutlandırma, eksen etiketleri, başlıklar ve grafik yerleşim düzenlemeleri için `pyplot` modülünden faydalanıldı.
*   **seaborn**: İstatistiksel veri görselleştirmesi için kullanıldı. `matplotlib` kütüphanesine dayalı olarak çalışan bu paket, verilerin estetik ve anlaşılır grafiklerle (örneğin; `barplot`, `lineplot`) sunulmasını sağladı.
*   **os**: İşletim sistemi ile etkileşim kurarak dosya yollarının kontrol edilmesi ve veri dosyasının varlığının doğrulanması amacıyla kullanıldı.

## Dosya Yapısı

*   **`dataloader.py`**: Veri setini yükleyen ve ön işleme tabi tutan yardımcı modüldür. Eksik veri kontrolü yapar, tarih formatlarını düzenler ve toplam fiyat gibi türetilmiş sütunları hesaplar.
*   **`trends.py`**: Aylık satış verilerini zaman ekseninde görselleştirerek satış trendlerini analiz eder.
*   **`country.py`**: Toplam satış tutarına göre en iyi performansı gösteren 10 ülkeyi sütun grafiği ile gösterir.
*   **`product.py`**: Satış adedine göre en popüler 10 ürünü analiz eder ve görselleştirir.

## Kurulum ve Çalıştırma

```bash
pip install pandas matplotlib seaborn
```

```bash
python trends.py
python country.py
python product.py
```
