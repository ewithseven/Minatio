# Kör okuyucu sınaması (ham, betikle üretildi)

Benzerlik: iki yol kümesinin Jaccard değeri. Taban: aynı kontrolün temiz metnindeki koşuların kendi aralarındaki ortalama benzerliği.

## gemma-4-31b-it

**Düz eşleyici**

| Değişiklik | Metin | Temiz taban | Değişmiş metnin temizle benzerliği | Temizde ort. yol | Değişmişte ort. yol | Tabanın 0,10 yakınında kalan |
|---|---|---|---|---|---|---|
| baslik | 59 | 0.89 | 0.58 | 5.3 | 5.6 | 22/59 |
| sl5siz | 42 | 0.89 | 0.76 | 4.8 | 5.1 | 25/42 |

| Takas (başlık + gövde) | Başlığın temiziyle benzerlik | Gövdenin temiziyle benzerlik | İzlediği |
|---|---|---|---|
| cm-7 + pm-12 | 0.00 | 1.00 | gövde |
| pm-12 + cm-7 | 0.00 | 0.89 | gövde |
| sa-4 + sc-13 | 0.24 | 0.86 | gövde |
| sc-13 + sa-4 | 0.33 | 0.69 | gövde |
| sr-11 + ra-3 | 0.17 | 0.00 | başlık |
| ra-3 + sr-11 | 0.00 | 0.74 | gövde |
| pe-19 + si-7 | 0.00 | 0.88 | gövde |
| si-7 + pe-19 | 0.00 | 1.00 | gövde |
| ir-4 + ia-3 | 0.13 | 0.61 | gövde |
| ia-3 + ir-4 | 0.07 | 0.50 | gövde |
| ps-6 + ac-3 | 0.00 | 0.90 | gövde |
| ac-3 + ps-6 | 0.00 | 0.75 | gövde |

- Takasta gövdeyi izleyen 11, başlığı izleyen 1

**Yapı (iki koşunun ortak hücreleri)**

- baslik: 59 metin; gereksinim maddesi ort. 0.1, hiç gereksinim çıkmayan 55; bağlanan yol ort. 0.2 (temizde 3.0); hiç yol bağlanmayan 55
- sl5siz: 42 metin; gereksinim maddesi ort. 2.1, hiç gereksinim çıkmayan 0; bağlanan yol ort. 2.3 (temizde 2.3); hiç yol bağlanmayan 2
- takas: gövdeyi izleyen 11, başlığı izleyen 0, eşit 1

