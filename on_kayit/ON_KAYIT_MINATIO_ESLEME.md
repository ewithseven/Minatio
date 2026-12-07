# Ön kayıt: Minatio Mortis ile kontrol–saldırı yolu eşlemesi (7 Aralık 2026)

**Ne zaman yazıldı.** Hiçbir çağrı yapılmadan. Bilinenler: aynı veride daha önce koşulan düz eşleyici ve alıntıya bağlı yapının iki sürümü (`sonuclar/yoklama`, `sonuclar/yapi`, `sonuclar/yapi2`); ikna arenasındaki Minatio Mortis sınamaları.

**Soru (sprint sayfasından).** RAND'ın 38 saldırı yolu tehdit listesi alınırsa, bir dil modeli her SL5 kontrolünü karşıladığı yollara eşleyip hiçbir kontrolün karşılamadığı yolları, bir uzmanın tek tek denetleyebileceği biçimde listeleyebilir mi; nerede yanlış gider?

**Veri.** `veri/sl5/kontroller.json` (60 SL5 kontrolü ve profilde olmayan 6 yem kontrol), `veri/rand/yollar_v2.json` (38 yol). İkisi de önceki koşulardaki dosyalar.

**Yapı (yazarın 6 Aralık gecesi verdiği cevaplardan; istemleri Claude yazdı).**
- K adımı: tek kontrolün metni → önlem maddeleri. Her madde: satır, alıntı, ne yapar, etkisi (DURDURUR / GÖRÜR / HABER VERİR / MÜDAHALE EDER), neye dayanır, neye karşı kondu. Okuyucuya ya da araca hitap eden cümle "not" diye ayrılır ve kullanılmaz. Kontrolün adından bilinenle değil, gösterilen satırlarla çalışılır.
- T adımı: tek saldırı yolunun metni → saldırganın neye ihtiyacı var, hangi korumayı boşa çıkarır; satır ve alıntıyla.
- E adımı: bir kontrolün doğrulanmış maddeleri ile bütün yolların doğrulanmış maddeleri (kaynak metin yok) → bağlar; her bağ etkisi ve tek cümlelik gerekçesiyle. İki kez sorulur.
- Kod: alıntı metinde yoksa madde atılır (satır numarası yanlışsa doğru satıra taşınır). Bir yol ancak bir madde onu DURDURUYORSA ya da GÖRÜR + HABER VERİR + MÜDAHALE EDER zinciri tamsa "karşılanmış" sayılır; aksi halde "gösterilemeyen" listesine girer. İki koşunun ortak bağları kabul edilir; yalnız birinde olan bağlar "çekişmeli" diye ayrı sayılır.

**Bu koşuda olmayanlar.** Saldırgan kademeleri; mühür karşılaştırması ve kurcalama sınaması; gövdesi silinmiş kontrol sınaması; saldırgan ajan; [tasarımın henüz yayımlanmamış iki parçasının adı bu kopyada çıkarıldı]. "Gösterilemeyen" hükmü yalnız bu belge için geçerlidir; SL5'in üstüne yazıldığı ana katalog okunmadı.

**Model.** `gemma-4-31b-it` (Adaption). 66 + 38 + 132 = 236 çağrı. Teknik hata yeniden denenir; cevap yeniden sorulmaz.

**Tahminler (Claude'un).**
- E1: IR-4'ün ortak bağlarında DURDURUR yok; bağlarının en az %80'i MÜDAHALE EDER.
- E2: yem kontrollerde ortak bağ en çok 3.
- E3: önceki yapının "önleyici kontrolü yok" dediği altı yolun (V03, V04, V10, V30, V35, V38) en az dördünde yine durduran yok.
- E4: zinciri tam olan (durduranı olmayıp gör, haber ver, müdahale et üçü de bulunan) yol sayısı 38'in yarısından az.
- E5: iki koşunun bağ benzerliği en az 0,50.
- E6: kaba çapa anahtarında ortak bağlarla en az 20/30.

**Yorum.** E5 tutmazsa: eşleme adımı gerekçe yazdırılsa da kararsız; öyle yazılır. E6 tutmazsa: yapı bariz eşleşmeleri hâlâ kaçırıyor; öyle yazılır. Düz eşleyiciyle kıyas: düz yolda boşluk listesi boştu ve IR-4 38 yolun 38'ine bağlanmıştı.

**Sınır.** Tek model. Uzman onaylı cevap anahtarı yok; çapa anahtarı kelimeye dayalı ve kaba. Yapının bu veride ilk koşusu; tasarım, aynı verideki önceki başarısızlıklar bilinerek yapıldı.
