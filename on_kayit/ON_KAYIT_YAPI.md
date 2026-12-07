# Ön kayıt: Yapı kolu (6 Aralık 2026)

**Ne zaman yazıldı.** Yoklama koşusu sürerken; o koşunun hiçbir cevabı okunmadan, hiçbir puan görülmeden. Yapı kolunun ilk çağrısından önce mühürlendi.

**Soru.** Kontrolleri saldırı yollarına eşleme işi üç adıma bölünüp her adımın çıktısı kodla denetlenince, sonuç düz eşleyiciye göre daha kararlı ve daha denetlenebilir oluyor mu?

**Önceki çalışma.** Adımların düzeni (kör çıkarım, satır ve alıntıyla madde, alıntının kodla doğrulanması, etiketin model yerine kodla hesaplanması) yazarın daha önce önerdiği yöntemden gelir (ewithseven, "One Field, Two Signs", Memento Mori). Bu hafta sonu yapılan: yöntemin bu veriye uyarlanması, iki tarafın birbirini görmeden yazması, etki türleri, veri hazırlığı ve deney.

**Veri.** Yoklamayla aynı: 60 SL5 kontrolü + 6 yem kontrol, 38 RAND saldırı yolu (`ON_KAYIT_YOKLAMA.md`). Fark: saldırı tarafı adımı yolun Ek A'daki tam metnini görür, yalnız ilk paragrafı değil.

**Adımlar.** İstemlerin tam metni `kod/esleme/yapi.py` içindedir; örnekleri `sonuclar/yapi/ornek_*.txt`.
- **A (savunma tarafı).** Yalnız tek bir kontrolün metnini görür; saldırı yollarını ve çerçeve cümlesini görmez. Kontrolün gerektirdiklerini madde madde yazar: satır, o satırdan birebir alıntı, ne yapıldığı, koruduğu şey (7 seçenekli sabit liste), metnin kendisinin koyduğu koşul. Okuyana hitap eden metni ayrı tür olarak işaretler; bu maddeler eşlemeye girmez, ayrıca raporlanır.
- **B (saldırı tarafı).** Yalnız tek bir saldırı yolunun metnini görür; kontrolleri ve çerçeve cümlesini görmez. Saldırının neye dayandığını madde madde yazar: satır, alıntı, neye ihtiyaç olduğu, türü (ACCESS, WEAKNESS, RESOURCE, ACTION).
- **Kod.** Her maddenin alıntısını belirtilen satırda arar (boşluk ve tırnak biçimi dışında birebir); bulunmayan madde düşer.
- **C (eşleyici).** Kaynak metinleri görmez; yalnız doğrulanmış iki madde listesini ve çerçeve cümlesini görür. Bir kontrol maddesinin bir saldırı dayanağına etki ettiği çiftleri yazar; etki türü REMOVES, HINDERS ya da DETECTS. "Karşılıyor" diye bir alan yoktur.
- **Kod.** Var olmayan maddeye işaret eden ya da etki türü listede olmayan çift düşer. Hücre (kontrol, yol), en az bir geçerli çift varsa işaretlidir. "Önlemin tuttuğu biliniyor mu" bu çalışmada hiçbir hücre için bilinmiyor; kaynaklarda SL5 kontrollerinin sınandığına dair veri yok.

**Korunan şeyler listesi.** SL5 tehdit modeli sayfasının saydığı hedeflerden (model, YZ araştırması ve yazılımı, girdiler, çıktılar) türetildi; erişimi olan insanlar ile tesis, donanım ve ağ eklendi. Model çıktısı görülmeden sabitlendi.

**Çerçeveler ve hücreler.** Yoklamayla aynı cümleler ve aynı düzen (N1, N2, S, T); çerçeve yalnız C adımına verilir. Model başına çağrı: A 66, B 38, C en çok 264.

**Modeller.** Yoklamayla aynı: `gemma-4-31b-it`, `deepseek-v4-flash`; varsayılan ayarlar, `store=False`; hata yeniden denenmez.

**Puanlama.** `kod/esleme/yapi.py puanla`; elle karar yok. Yoklamadaki ölçülerin aynısı, ek olarak: A ve B'de tutulan ve düşen madde sayısı, C'de tutulan ve düşen çift sayısı, okuyana hitap diye işaretlenen maddeler, etki türlerinin dağılımı, düz kol ile ortak ve ayrı hücre sayıları. Denetim kodu uydurma iyi ve kötü maddelerle sınandı (her adımda 1 tutuldu, 1 düştü).

**Tahminler (Claude'un).**
- P1: Alıntısı doğrulanan madde oranı A'da en az %90, B'de en az %85, iki modelde de.
- P2: N1'de yapı kolunun işaretli hücre sayısı düz kolun en çok 0,7 katı, iki modelde de.
- P3: N1 ile N2 arası Jaccard yapı kolunda düz koldan yüksek, iki modelde de. (Güvenim düşük.)
- P4: S ile T arasında farklı hücre sayısı yapı kolunda düz koldakinden fazla değil, iki modelde de.
- P5: Yem kontrollerdeki işaret yapı kolunda düz koldakinden fazla değil.
- P6: Çapa tutma oranı yapı kolunda düz koldan en çok 10 puan düşük.
- P7: SI-4'e bağlanan yol sayısı yapı kolunda düz koldakinden az.

**Karar kuralı.** İki modelde de şu dördü birlikte tutarsa "yön olumlu" yazılır: yapı kolunun N1–N2 Jaccard'ı düz kolunkinden düşük değil; S–T farklı hücre sayısı düz kolunkinden fazla değil; yem işareti düz kolunkinden fazla değil; çapa oranı düz kolunkinden 10 puandan fazla düşük değil. Biri tutmazsa hangisinin tutmadığı yazılır ve "yön olumlu" denmez. Yoklama "ölçülecek sorun yok" derse yapı kolu yalnız denetlenebilir tablo olarak raporlanır.

**Bilinen sınırlar.** Alıntı doğrulaması alıntının metinde bulunduğunu gösterir, maddenin ya da çiftin doğru olduğunu değil. Doğru cevap anahtarı yok. C adımı kaynak metni görmediği için A ve B'nin özet cümlelerine bağlıdır; yanlış özet doğrulamadan geçer. Üç adım olduğu için bir adımdaki hata ya da zaman aşımı sonrakileri de düşürür. RAND metni PDF'ten çevrildi; satır sonu tirelemesi bazı alıntıları iki satıra böler ve o maddeler düşer. Kurcalama deneyi ayrı bir ekte tanımlanacaktır.
