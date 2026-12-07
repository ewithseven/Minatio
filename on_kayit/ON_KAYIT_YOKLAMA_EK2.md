# Ön kayıt eki 2: Yoklamaya Claude Sonnet, 10 kontrol (6 Aralık 2026)

**Ne zaman yazıldı.** `gemma-4-31b-it` yoklaması ve yapı kolunun ilk sürümü görüldükten sonra; Claude'a ilk çağrıdan önce.

**Neden.** Kullanıcı istedi. Soru: düz eşleyicide görülen "tek bir genel kontrol bütün yollara bağlanıyor" durumu zayıf bir modele mi özgü, yoksa güçlü bir modelde de çıkıyor mu?

**Hakem.** Claude Sonnet (oturumun `sonnet` takma adı), düşünme ayarı medium, alt ajan olarak. İstem `yoklama.py` `prompt_plain` çıktısıyla bayt bayt aynıdır, N çerçevesi; nötr adlı dosyaya yazılır ve alt ajana yalnız dosyayı okuyup içindeki görevi yapması söylenir. Düzen farkı: Adaption modelleri istemi doğrudan alır, Claude dosyadan okur ve bir alt ajan sistem isteminin içindedir.

**Alt küme (10 kontrol, tek koşu).** Sabit beş: ir-4, si-4, ra-3 (ilk modelde en çok yola bağlanan genel kontroller), pe-13 ve pt-5 (yem). Tohum 2026 ile rastgele beş: cm-7, sa-11, sc-32, si-3.10, sr-9.

**Tahminler (Claude'un).**
- C1: IR-4, 38 yolun en az 25'ine bağlanır.
- C2: SI-4, en az 15 yola bağlanır.
- C3: İki yem kontrole hiçbir yol bağlanmaz.

**Sınır.** 10 kontrol, tek koşu, tek çerçeve. Hakem, istemleri ve veriyi kuran modelle aynı aileden.
