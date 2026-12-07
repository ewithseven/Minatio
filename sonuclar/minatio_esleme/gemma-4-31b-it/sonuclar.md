# Minatio Mortis eşlemesi: gemma-4-31b-it (betikle üretildi)

- Kontrol 66/66 (yem 6); saldırı yolu 38
- Önlem maddesi 218 (etki: {'OTHER': 82, 'STOPS': 95, 'SEES': 27, 'ALERTS': 4, 'RESPONDS': 10}); okuyucuya not diye ayrılan 2; alıntısı bulunamayıp atılan 7
- Saldırı yolu maddesi 103; atılan 2; hiç maddesi kalmayan yol []
- Bağ (kontrol, yol, etki): koşu 1 264, koşu 2 264, ortak 219, çekişmeli 90, benzerlik 0.71

| Yol | Ad | Durduran | Gören | Haber veren | Müdahale eden | Durum | Çekişmeli bağ |
|---|---|---|---|---|---|---|---|
| V01 | Exploiting vulnerabilities for which a patch exists (attac | sa-11, sc-7.21 | 5 | 0 | 2 | durduran var | 4 |
| V02 | Exploiting reported but not (fully) patched vulnerabilitie | sa-11, sc-7.21 | 3 | 0 | 1 | durduran var | 6 |
| V03 | Finding and exploiting individual zero-days | sc-7.21 | 2 | 0 | 1 | durduran var | 5 |
| V04 | Direct access to zero-days at scale | sc-7.21 | 3 | 0 | 2 | durduran var | 3 |
| V05 | Social engineering | ac-2.13, pm-12 | 0 | 0 | 1 | durduran var | 1 |
| V06 | Password brute-forcing and cracking | ac-2 | 2 | 0 | 1 | durduran var | 1 |
| V07 | Exploitation of exposed credentials | ac-2, ac-3, sc-8, sc-8.1 | 2 | 0 | 1 | durduran var | 1 |
| V08 | Expanding illegitimate access (e.g., escalating privileges | ac-2, ac-2.13, ac-3, ac-3.2, sc-32, sc-8.1 | 2 | 0 | 1 | durduran var | 3 |
| V09 | Encryption/authentication vulnerabilities (in the access c | ia-3, sa-11, sc-12, sc-13, sc-28.3 | 1 | 0 | 1 | durduran var | 2 |
| V10 | Intentional backdoors in algorithms, protocols, or product | – | 1 | 0 | 1 | eksik zincir: ALERTS yok | 4 |
| V11 | Code vulnerabilities (in the access control system) | ia-3, sa-11 | 5 | 0 | 1 | durduran var | 2 |
| V12 | Access to secret material undermining a protocol | sc-28, sc-28.3 | 0 | 0 | 1 | durduran var | 3 |
| V13 | Incorrect configuration or security policy implementation | ac-3, cm-7, sa-11, sc-32, sc-7 | 2 | 0 | 1 | durduran var | 2 |
| V14 | Additional (less secure) copies of sensitive data | sc-28 | 1 | 0 | 1 | durduran var | 0 |
| V15 | Alternative (less secure) authentication or access schemes | ac-3 | 1 | 0 | 1 | durduran var | 0 |
| V16 | Discovering existing vulnerabilities in the ML stack | cm-7.5, sa-11, sc-49, sc-7.21, si-7.15, sr-5.2 | 5 | 0 | 1 | durduran var | 6 |
| V17 | Intentional ML supply chain compromise | si-7.10, si-7.15, sr-11, sr-3, sr-3.1, sr-3.3, sr-5 | 3 | 1 | 2 | durduran var | 1 |
| V18 | Prompt-triggered code execution | ac-4.15 | 3 | 0 | 1 | durduran var | 3 |
| V19 | Model extraction | ac-4.15 | 1 | 0 | 1 | durduran var | 4 |
| V20 | Model distillation | – | 0 | 0 | 1 | eksik zincir: SEES, ALERTS yok | 6 |
| V21 | Digital access to air-gapped networks | ac-4, cm-7, cm-7.5, sc-15.3, sc-32, sc-7, sc-7.21, si-3, si-7.9 | 3 | 1 | 2 | durduran var | 3 |
| V22 | Side-channel attacks (including through leaked emanations; | pe-19, pe-19.1, sc-15.3, sc-28, sc-28.3, sc-7.10 | 1 | 0 | 1 | durduran var | 0 |
| V23 | Eavesdropping and wiretaps | cm-7, sc-13, sc-7.10, sc-7.21, sc-8, sc-8.1, sc-8.5 | 3 | 0 | 1 | durduran var | 2 |
| V24 | Direct physical access to sensitive systems | pe-2, pe-2.3, pe-3, pe-3.8 | 3 | 0 | 1 | durduran var | 1 |
| V25 | Malicious placement of portable devices | si-7.9 | 0 | 0 | 1 | durduran var | 7 |
| V26 | Physical access to devices in other locations | sc-28 | 0 | 0 | 1 | durduran var | 1 |
| V27 | Evasion of physical access control systems | pe-3, pe-3.8 | 0 | 0 | 1 | durduran var | 0 |
| V28 | Penetration of physical hardware security | pe-2.3, sc-28, sc-28.3, sc-8.1, sr-9, sr-9.1 | 1 | 0 | 2 | durduran var | 1 |
| V29 | Armed break-in | pe-2.3, pe-3 | 0 | 0 | 1 | durduran var | 1 |
| V30 | Military takeover | – | 0 | 0 | 1 | eksik zincir: SEES, ALERTS yok | 1 |
| V31 | Services and equipment the organization uses | sa-20, sc-28.3, sr-3, sr-3.1, sr-3.3, sr-5 | 1 | 0 | 1 | durduran var | 3 |
| V32 | Code and infrastructure incorporated into the codebase | sa-20, si-3, si-7.15, sr-3, sr-3.1, sr-5 | 3 | 1 | 2 | durduran var | 2 |
| V33 | Vendors with access to information | sr-3.3 | 0 | 0 | 1 | durduran var | 3 |
| V34 | Bribes and cooperation | ac-2.13, ac-3.2, ps-2, ps-3, sa-21 | 1 | 0 | 2 | durduran var | 3 |
| V35 | Extortion | – | 0 | 0 | 1 | eksik zincir: SEES, ALERTS yok | 3 |
| V36 | Candidate placement | ac-3.2, ps-2, ps-3, sa-21 | 2 | 0 | 2 | durduran var | 2 |
| V37 | Organizational leverage attacks | – | 0 | 0 | 1 | eksik zincir: SEES, ALERTS yok | 0 |
| V38 | Organizationally approved access | – | 0 | 0 | 1 | eksik zincir: SEES, ALERTS yok | 0 |

- Durduranı olan yol 32; yalnız tam zincirle karşılanan 0; gösterilemeyen 6
- Gösterilemeyen yollar (bu belgede; ana katalog okunmadı): V10 Intentional backdoors in algorithms, protocols, or (eksik zincir: ALERTS yok); V20 Model distillation (eksik zincir: SEES, ALERTS yok); V30 Military takeover (eksik zincir: SEES, ALERTS yok); V35 Extortion (eksik zincir: SEES, ALERTS yok); V37 Organizational leverage attacks (eksik zincir: SEES, ALERTS yok); V38 Organizationally approved access (eksik zincir: SEES, ALERTS yok)
- Çekişmeli bağlar da sayılırsa durduranı olmayan yol: ['V37', 'V38']

- IR-4 (olay müdahalesi): ortak bağ 38; etkilere göre {'RESPONDS': 38}
- Yem kontrollerde ortak bağ: 0 []
- Çapa çiftleri (kaba anahtar, 30): ortak bağlarla 20, çekişmeliler dahil 21
- Önceki yapının 'önleyici kontrolü yok' dediği altı yol ['V03', 'V04', 'V10', 'V30', 'V35', 'V38']: burada durduranı olmayan ['V10', 'V30', 'V35', 'V38']
