# Ön kayıt: uzman anahtarına karşı sınama (7 Aralık 2026)

**Ne zaman yazıldı.** Hiçbir çağrı yapılmadan; yalnız veri kuruldu ve sayıldı.

**Soru.** Düz eşleyici ile alıntıya bağlı yapıdan hangisi, uzmanların elle yaptığı bir eşlemeye daha yakın; ve düz eşleyicinin cevabının ne kadarı kontrolün metninden değil adından geliyor?

**Anahtar.** Center for Threat-Informed Defense'in NIST SP 800-53 Rev. 5 kontrollerini MITRE ATT&CK Enterprise v16.1 tekniklerine eşlemesi (açık veri; `veri/ctid_nist`). "mitigates" satırı olan 109 kontrol. Alt teknikler üst tekniğe toplandı: 162 teknik; bunların 17'si uzmanlarca "azaltılamaz" işaretli ve hiçbir kontrolün anahtarında yok (bilinen olumsuzlar). Anahtarda 2.039 işaretli hücre (17.658 hücrenin %12'si). Kontrol metinleri NIST kataloğundan (açıklama bölümüyle), SL5 eki olmadan.

**Kollar** (`kod/esleme/uzman_anahtar.py`; model `gemma-4-31b-it`; 545 çağrı).
- P: düz eşleyici, kontrol metni + teknik listesi (kimlik ve ad).
- PT: düz eşleyici, yalnız kontrolün başlık satırı.
- K+E: K adımı (`minatio_esleme.py` içindeki istemin aynısı), ardından önlem maddeleri + teknik listesi ile bağlama adımı, iki kez; iki koşunun ortak bağları kabul. Bu sınamada saldırı tarafı adımı yok (elimizde teknik açıklamaları yok; iki kol da yalnız teknik adını görür).

**Ölçüler.** Anahtara karşı kesinlik, duyarlılık, F1 (hücre düzeyi); azaltılamayan 17 tekniğe konan işaret; tekniklerin yarısından fazlasına bağlanan kontrol sayısı; PT ile P'nin örtüşmesi. Yapı için üç okuma: ortak bağlar (her etki), iki koşudan herhangi biri, yalnız "durdurur".

**Tahminler (Claude'un).**
- U1: P'nin duyarlılığı yapının (ortak, her etki) duyarlılığından yüksek.
- U2: yapının (ortak, her etki) kesinliği P'ninkinden yüksek.
- U3: F1'de P, yapıdan (ortak, her etki) düşük değil.
- U4: PT'nin F1'i P'nin F1'inin en çok 0,05 altında (cevabın çoğu addan geliyor).
- U5: azaltılamayan tekniklere işaret: yapı (ortak) P'den az.

**Yorum.** Uzman anahtarı kusursuz doğru değildir: "mitigates" görmeyi ve müdahaleyi de içerir ve uzmanların kendileri bazı kontrolleri çok geniş eşlemiştir (SI-4: 122 teknik). Model bu açık veriyi ezberlemiş olabilir; PT kolu bunu ölçer. U3 tutar ve U2 tutmazsa: yapı bu anahtara göre düz yoldan iyi değildir; öyle yazılır.
