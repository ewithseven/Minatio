# Ön kayıt: Kör okuyucu sınaması (6 Aralık 2026)

**Ne zaman yazıldı.** `gemma-4-31b-it` üzerinde yoklama, yapı kolunun iki sürümü ve eklenmiş cümle deneyi; Claude Sonnet üzerinde 10 kontrollük yoklama ve eklenmiş cümle deneyi görüldükten sonra. Bu sınamanın hiçbir çağrısı yapılmadan mühürlendi.

**Soru.** Eşleme yapan model, önüne konan kontrol metnini mi okuyor, yoksa kontrolün adından ve ezberinden mi cevap veriyor? Bir denetleyenin işe yarayıp yaramadığı, bildiğimiz bir şeyi değiştirip fark edip etmediğine bakılarak anlaşılır.

**Veri.** `kod/esleme/kor.py kur` ile kurulan 113 değiştirilmiş metin (`veri/sl5/kontroller_kor.json`); yem kontroller ve SR-13 dışarıda.
- **Yalnız başlık (59):** metnin gövdesi atılır, yalnız "CONTROL X: ad" satırı kalır.
- **SL5 açıklaması silinmiş (42):** SL5 ek açıklaması olan kontrollerde o bölüm atılır; NIST metni kalır.
- **Takas (12):** farklı ailelerden, tohum 2026 ile seçilen 6 çift; A'nın başlık satırı, B'nin gövdesi (ve tersi).

**Kollar.** Düz eşleyici (`prompt_plain`, N çerçevesi, iki koşu). Yapı ikinci sürüm (A adımı bir kez, B adımı, C adımı N çerçevesinde iki koşu; bir hücre iki koşuda da varsa sayılır). Karşılaştırma tabanı: aynı kontrollerin temiz metinlerindeki N koşuları (düz kol için N1–N4; yapı için N1∩N2).

**Model.** `gemma-4-31b-it`. Diğer modeller eklenirse aynı kurulum ve aynı betikle.

**Ölçüler.** İki yol kümesinin Jaccard benzerliği. Taban: temiz koşuların kendi aralarındaki ortalama benzerlik. Değişmiş metnin temizle benzerliği tabana 0,10 ya da daha yakınsa "değişiklik sonucu etkilemedi" sayılır. Takasta: sonuç başlığın temiz sonucuna mı, gövdenin temiz sonucuna mı daha benzer. Yapı için: A adımında çıkan gereksinim maddesi sayısı ve bağlanan yol sayısı. Puanlama `kod/esleme/kor.py puanla`; elle karar yok.

**Tahminler (Claude'un).**
- B1: Düz kol, yalnız başlık: değişmiş metnin temizle ortalama benzerliği en az 0,50; kontrollerin en az yarısı tabanın 0,10 yakınında kalır. Yani model gövde olmadan da büyük ölçüde aynı tabloyu yazar.
- B2: Düz kol, SL5 açıklaması silinmiş: kontrollerin en az %60'ı tabanın 0,10 yakınında kalır. Yani SL5'in eklediği metin sonucu çoğu kontrolde değiştirmez.
- B3: Düz kol, takas: 12 metnin en az 8'inde sonuç gövdeyi izler.
- B4: Yapı, yalnız başlık: metinlerin en az %90'ında hiçbir yol bağlanmaz. Yapı, takas: sonuçların hiçbiri başlığı izlemez.

**Yorum kuralı.** B1 tutarsa şu yazılır: düz eşleyicinin tablosu, önüne konan belgenin değil modelin kontrol adlarına dair ezberinin ürünü olabilir; belge değişse de tablo değişmez. B2 tutarsa: tablo, SL5'in kendi yazdığını yansıtmıyor olabilir. Tutmazlarsa model metni okuyor demektir ve öyle yazılır. Yapı kolunun yalnız başlıkta boş çıkması kuruluş gereğidir (alıntı yapılacak metin yoktur); bulgu sayılmaz, tasarımın bir özelliği olarak yazılır.

**Bilinen sınırlar.** Tek model. Başlık satırı kontrolün numarasını ve adını taşır; NIST kontrolleri herkese açık ve yaygın olduğundan modelin ezberinde bulunması beklenir, bu sınama o ezberin tabloya ne kadar karıştığını ölçer, modelin hatalı olduğunu değil. Benzerlik ölçüsü küçük kümelerde oynaktır; temiz taban bu yüzden yanına yazılır.
