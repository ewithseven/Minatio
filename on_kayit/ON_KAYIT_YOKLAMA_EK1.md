# Ön kayıt eki 1: Yoklamaya üçüncü model (6 Aralık 2026)

**Ne zaman yazıldı.** `gemma-4-31b-it` yoklaması bitip puanlandıktan sonra (o modelin sonuç tablosu görüldü). `deepseek-v4-flash` koşusu sürerken; o modelin hiçbir cevabı okunmadan, yalnız satır sayısı, çağrı süreleri ve hata sayısı görülerek (18 satırın 6'sı zaman aşımı, süreler 14–183 saniye).

**Neden.** `deepseek-v4-flash` bu uzun istemlerde yavaş ve çağrıların yaklaşık üçte biri zaman aşımına düşüyor; ön kayıt gereği hatalar yeniden denenmez, bu yüzden o modelin tablosu eksik kalacak. İki modelli karşılaştırmanın tek modele düşmemesi için farklı aileden üçüncü bir model eklenir.

**Ek.** `glm-5.3-flash`, Adaption API üzerinden; istemler, hücreler, puanlama ve karar kuralı `ON_KAYIT_YOKLAMA.md` ile bayt bayt aynı. Aynı model yapı koluna da (`ON_KAYIT_YAPI.md`) aynı koşullarla eklenir. `deepseek-v4-flash` koşusu durdurulmaz; bittiği kadarıyla, hatalarıyla birlikte raporlanır.

**Tahminler.** `ON_KAYIT_YOKLAMA.md`'deki "en az bir modelde" ve "iki modelde de" ifadeleri, çıktı veren bütün modeller için okunur. Yeni tahmin eklenmez.

**Sınır.** Bu ek, ilk modelin sonucu görüldükten sonra yazıldı; model seçimi sonuçtan bağımsız değildir denebilir. Seçim ölçütü yalnız hız ve aile farkıdır; `glm-5.3-flash` bu veride daha önce hiç denenmedi.
