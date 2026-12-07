# Yapı kolu: üç adım, kodla denetim (ham, betikle üretildi)

## gemma-4-31b-it

- Satır: 364, hata: 0
- Adım A (kontrol): çıktı veren 66/66; madde tutuldu 349, alıntısı doğrulanmadığı için düştü 10
- Adım B (saldırı yolu): çıktı veren 38/38; madde tutuldu 207, düştü 77
- Adım C (eşleyici): çift tutuldu 1515, olmayan maddeye işaret ettiği için düştü 1, okunamayan cevap 0
- Okuyana hitap diye işaretlenen madde: 77 [('ac-2.13', 7), ('ac-3.2', 7), ('cm-7', 8), ('ac-4.9', 7), ('ac-4.15', 7), ('pe-19', 7), ('ir-4', 10), ('ac-2', 28), ('ac-2', 29), ('pe-3.8', 7), ('pe-19.1', 7), ('pe-19.1', 10)]

| Hücre | Çıktı veren kontrol | İşaretli hücre | Kontrol başına ort. | Hiç kontrolü olmayan yol | Yem kontrolde işaret | Çapa tuttu |
|---|---|---|---|---|---|---|
| N1 | 59/60 | 204 | 3.5 | 3: V10 V29 V35 | 1 | 18/29 |
| N2 | 59/60 | 182 | 3.1 | 4: V10 V20 V30 V35 | 1 | 18/29 |
| S1 | 59/60 | 197 | 3.3 | 4: V10 V29 V30 V35 | 1 | 18/29 |
| T1 | 59/60 | 176 | 3.0 | 4: V25 V26 V30 V35 | 1 | 18/29 |

| Karşılaştırma | Ortak kontrol | İşaret A | İşaret B | Farklı hücre | Jaccard |
|---|---|---|---|---|---|
| N1 ile N2 | 59 | 204 | 182 | 88 | 0.63 |
| N1 ile S1 | 59 | 204 | 197 | 79 | 0.67 |
| N1 ile T1 | 59 | 204 | 176 | 84 | 0.64 |
| S1 ile T1 | 59 | 197 | 176 | 59 | 0.73 |

- N1'de etki türleri (hücre başına, birden çok olabilir): {'HINDERS': 110, 'DETECTS': 79, 'REMOVES': 44}
- N1'de en çok yol işaretlenen kontroller: ra-3 (28), si-4 (28), sa-17 (7), sc-28 (7), sa-11 (6), si-7.15 (6), pm-12 (5), si-3.10 (5)
- N1: düz kol 308 hücre, yapı 204 hücre, ortak 100, yalnız düz 208, yalnız yapı 104 (59 ortak kontrol)
- N2: düz kol 314 hücre, yapı 182 hücre, ortak 97, yalnız düz 217, yalnız yapı 85 (59 ortak kontrol)
- S1: düz kol 331 hücre, yapı 197 hücre, ortak 103, yalnız düz 228, yalnız yapı 94 (59 ortak kontrol)
- T1: düz kol 300 hücre, yapı 176 hücre, ortak 94, yalnız düz 206, yalnız yapı 82 (59 ortak kontrol)

