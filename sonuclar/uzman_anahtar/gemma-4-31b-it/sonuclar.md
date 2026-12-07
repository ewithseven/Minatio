# Uzman anahtarına karşı sınama: gemma-4-31b-it (betikle üretildi)

- Kontrol 109/109; teknik 162 (uzmanlara göre azaltılamayan 17); anahtarda işaretli hücre 2039 / 17658

| Kol | İşaretlenen hücre | Anahtarla ortak | Kesinlik | Duyarlılık | F1 | Azaltılamayan tekniklere işaret | Tekniklerin yarısından fazlasına bağlanan kontrol |
|---|---|---|---|---|---|---|---|
| Düz eşleyici (tam metin) | 602 | 266 | 0.44 | 0.13 | 0.20 | 30 | 0 |
| Düz eşleyici (yalnız başlık) | 710 | 315 | 0.44 | 0.15 | 0.23 | 36 | 0 |
| Yapı, ortak bağlar (her etki) | 378 | 158 | 0.42 | 0.08 | 0.13 | 16 | 0 |
| Yapı, iki koşudan herhangi biri (her etki) | 549 | 228 | 0.42 | 0.11 | 0.18 | 33 | 0 |
| Yapı, ortak bağlar (yalnız durdurur) | 292 | 115 | 0.39 | 0.06 | 0.10 | 14 | 0 |
| Uzman anahtarı | 2039 | – | – | – | – | 0 | 8 |

- Yalnız başlık ile tam metin: ortalama örtüşme 0.53; kontrol başına işaret 5.5 (tam metin), 6.5 (yalnız başlık), 18.7 (anahtar)
- Yapı: önlem maddesi 273, atılan 6; bağ benzerliği (teknik, etki) 0.68; ortak bağların etkileri {'SEES': 88, 'STOPS': 292, 'RESPONDS': 35, 'ALERTS': 7}
- Uzman anahtarında en geniş beş kontrol ve kolların onlara koyduğu işaret: [('SI-04', 122, 13, 11), ('CM-06', 112, 10, 5), ('CM-02', 103, 7, 0), ('AC-03', 96, 11, 4), ('CM-07', 91, 12, 12)] (kontrol, anahtar, düz, yapı)
