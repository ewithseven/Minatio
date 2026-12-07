# Ön kayıt eki: Teknik hatalar yeniden denenir (6 Aralık 2026)

**Kapsam.** `ON_KAYIT_YOKLAMA.md`, `ON_KAYIT_YOKLAMA_EK1.md`, `ON_KAYIT_YAPI.md`, `ON_KAYIT_YAPI2.md`.

**Ne oldu.** Dört arka plan işi aynı anda başlatıldı (her biri 4 eşzamanlı çağrı). Adaption API dakikada 50 isteğe izin verir ve eşzamanlı işe ayrı bir tavan koyar (yazarın daha önceki `tam2.py` dosyasında belgeli). Sonuç: `deepseek-v4-flash` yoklamasında 112 çağrının 45'i, `glm-5.3-flash` yoklamasında 113 çağrının 28'i, `qwen3.5-397b` ikinci sürüm koşusunun ilk 8 çağrısının 8'i zaman aşımı ya da 429 (hız sınırı) hatası verdi. `gemma-4-31b-it` koşularında hata yok. Bu sayılar yalnız hata türü ve satır sayısına bakılarak çıkarıldı; hiçbir cevap okunmadı.

**Değişiklik (kullanıcı kararı).** Önceki kayıtlardaki "hata veren çağrı yeniden denenmez" cümlesi şöyle okunur: teknik hata veren çağrı yeniden denenir. Teknik hata, şu üç türden biridir: `RateLimitError`, `APITimeoutError`, `APIConnectionError`. Bunlar modelin cevabı değil, gönderme hızının sonucudur. Ayrıştırılamayan, boş ya da biçimi bozuk bir cevap teknik hata değildir; olduğu gibi sayılır ve yeniden sorulmaz.

**Uygulama.** `kod/esleme/tempolu.py`: teknik hata satırlarını `kayit.jsonl` içinden `kayit_altyapi_hatalari.jsonl` dosyasına taşır (silinmez; sayısı raporda yazılır) ve o çağrıları yeniden gönderir. Bütün çağrılar tek kuyruktan geçer: dakikada 40 istek, aynı anda en çok 4 çağrı, SDK'nın kendi sessiz yeniden denemesi kapalı, teknik hatada en çok 6 deneme. İstemler, hücreler, puanlama ve karar kuralları değişmez. Aynı anda yalnız tek işlem koşulur.

**Kapsam dışı.** Yarıda durdurulan koşuların cevap veren satırları aynen kalır; onlar yeniden sorulmaz.
