# Yapı kolu, ikinci sürüm (ham, betikle üretildi)

X = N1 ve N2'nin ikisinde de olan hücreler; Y = N3 ve N4; S = S1 ve S2; T = T1 ve T2.

## gemma-4-31b-it

- Satır: 632, hata: 1
- Adım A: çıktı veren 66/66; tutulan 588, düşen 5; türler {'REQUIREMENT': 269, 'EXPLANATION': 295, 'NOTE_TO_READER': 24}
- Adım B: çıktı veren 38/38; tutulan 279, düşen 5
- Adım C: tutulan çift 2819, düşen 2, okunamayan 0

- Tek koşuda işaretli hücre: N1 200, N2 207, N3 170, N4 184, S1 194, S2 199, T1 208, T2 193
- Tek koşular N1 ile N2: farklı hücre 53, Jaccard 0.77
- Tek koşular N3 ile N4: farklı hücre 64, Jaccard 0.69

**Yapı, ikili (iki koşunun ortak hücreleri)**

| Küme | Kontrol | İşaretli hücre | Hiç kontrolü olmayan yol | Yem kontrolde işaret | Çapa tuttu |
|---|---|---|---|---|---|
| X | 59/60 | 176 | 4: V10 V30 V35 V38 | 1 | 19/29 |
| Y | 60/60 | 145 | 6: V04 V10 V18 V30 V35 V38 | 0 | 21/30 |
| S | 60/60 | 160 | 7: V04 V10 V18 V25 V30 V35 V38 | 0 | 21/30 |
| T | 60/60 | 163 | 6: V04 V10 V18 V30 V35 V38 | 0 | 22/30 |

| Karşılaştırma | Ortak kontrol | Farklı hücre | Jaccard |
|---|---|---|---|
| X ile Y | 59 | 49 | 0.73 |
| S ile T | 60 | 57 | 0.70 |
| X ile S | 59 | 63 | 0.68 |
| X ile T | 59 | 75 | 0.64 |

**Düz eşleyici, ikili (aynı kural)**

| Küme | Kontrol | İşaretli hücre | Hiç kontrolü olmayan yol | Yem kontrolde işaret | Çapa tuttu |
|---|---|---|---|---|---|
| X | 60/60 | 295 | 0: - | 0 | 26/30 |
| Y | 60/60 | 301 | 0: - | 0 | 26/30 |
| S | 60/60 | 316 | 0: - | 0 | 26/30 |
| T | 60/60 | 285 | 0: - | 0 | 26/30 |

| Karşılaştırma | Ortak kontrol | Farklı hücre | Jaccard |
|---|---|---|---|
| X ile Y | 60 | 34 | 0.89 |
| S ile T | 60 | 61 | 0.82 |
| X ile S | 60 | 51 | 0.85 |
| X ile T | 60 | 40 | 0.87 |

- X: düz 291, yapı 176, ortak 89
- Y: düz 301, yapı 145, ortak 85
- S: düz 316, yapı 160, ortak 93
- T: düz 285, yapı 163, ortak 96

- X'te etki türleri: {'HINDERS': 111, 'DETECTS': 58, 'REMOVES': 43}
- X: önleyici (REMOVES ya da HINDERS) kontrolü olmayan yol: V03, V04, V10, V30, V35, V38
- Y: önleyici (REMOVES ya da HINDERS) kontrolü olmayan yol: V03, V04, V10, V18, V30, V35, V38
- S: önleyici (REMOVES ya da HINDERS) kontrolü olmayan yol: V03, V04, V10, V18, V25, V30, V35, V38
- T: önleyici (REMOVES ya da HINDERS) kontrolü olmayan yol: V03, V04, V10, V18, V30, V35, V38
- Dört kümede de önleyici kontrolü olmayan: V03 Finding and exploiting individual zero-days; V04 Direct access to zero-days at scale; V10 Intentional backdoors in algorithms, protocols, or products (in the access control system); V30 Military takeover; V35 Extortion; V38 Organizationally approved access
- X'te en çok yol bağlanan kontroller: ra-3 (29), ac-3 (11), sa-17 (8), sr-5.2 (6), si-4 (6), sc-32 (6), ac-2.13 (6), sa-11 (4)

