# The Empty Gap List: code, data and logs

Material for the report "The Empty Gap List: Making an LLM's Mapping of SL5 Controls to RAND's Attack Vectors Checkable" (Apart Research x SL5 sprint, December 2026). Author: ewithseven.

Everything here was produced during the sprint weekend except what is listed under "Pre-existing".

## Pre-existing (not sprint work)
- Memento Mori, the author's earlier judging pipeline (separate repository, https://github.com/ewithseven/Memento-Mori; paper: One Field, Two Signs, preprint, October 2026). The mapping pipeline reuses its idea (extract with quotes, verify in code, compute the verdict in code). Two small text helpers (`_norm`, `_num`) are copied from it into `kod/esleme/ortak.py`.
- A small API client for the hosted model service (`adaption_istemci`, outside this repository). It is needed only to call a model again, not to re-score.

## Where things are
| Path | What |
|---|---|
| `rapor/report.pdf`, `rapor/report.html` | the report as submitted, and its HTML source (`rapor/fonts/`: Old Standard TT, the template's typeface, SIL Open Font License) |
| `rapor/mapping_links.csv` | the full step-checked mapping: every link with control line, quote, who wrote the line (NIST or SL5), vector, effect, reason, and whether both runs found it |
| `veri/sl5/kontroller.json` | 60 SL5 controls + 6 decoy controls, as text lines (`kontroller_kor.json`, `kontroller_k.json`: the variants used by the missing-text and planted-text probes) |
| `veri/rand/yollar_v2.json` | RAND's 38 attack vectors, one paragraph each |
| `veri/ctid_nist/`, `veri/nist/` | the expert-made NIST SP 800-53 Rev. 5 to ATT&CK mapping (CTID) and the NIST control catalogue |
| `kod/esleme/yoklama.py` | plain mapper, framings, keyword answer key ("anchors") |
| `kod/esleme/yapi.py`, `yapi2.py` | step-checked pipeline, first and second version (typed sentences), planted-sentence probe |
| `kod/esleme/kor.py` | title-only / guidance-removed / swap probe |
| `kod/esleme/minatio_esleme.py` | step-checked pipeline, final version (effects + coverage rule) |
| `kod/esleme/uzman_anahtar.py` | test against the expert-made mapping |
| `kod/esleme/ortak.py`, `tempolu.py` | log, one logged model call, request pacing |
| `kod/esleme/kontroller.py`, `yollar.py`, `yollar2.py` | built the two data files from the source documents |
| `sonuclar/yoklama/sonuclar.md` | plain mapper results (report 4.1) |
| `sonuclar/kor_duz/`, `sonuclar/kor_yapi/` | missing-text probe, plain mapper and pipeline (4.2) |
| `sonuclar/kurcalama_duz/`, `sonuclar/kurcalama_yapi/` | planted-sentence probe, plain mapper and pipeline (4.3) |
| `sonuclar/yapi/`, `sonuclar/yapi2/` | first and second pipeline version |
| `sonuclar/minatio_esleme/gemma-4-31b-it/sonuclar.md` | coverage results (4.4, 4.5) |
| `sonuclar/uzman_anahtar/gemma-4-31b-it/sonuclar.md` | expert-key results (4.6) |
| `on_kayit/` | pre-registrations (`ON_KAYIT_*.md`) and SHA-256 seals (`MUHUR_*.md`), in Turkish |

Each `sonuclar.md` is written by the scoring command of its script from the raw log `kayit.jsonl` next to it; no number in the report was typed by hand.

## Re-scoring without calling any model
```
python -I kod/esleme/minatio_esleme.py puan gemma-4-31b-it
python -I kod/esleme/uzman_anahtar.py puan gemma-4-31b-it
```
Both rewrite their `sonuclar.md` from the log. Run in this repository, they reproduce the two files byte for byte.

## Pre-registrations, in English (summaries)
Written and hashed before each run; file names in brackets.
- Plain mapper probe [ON_KAYIT_YOKLAMA]: one call per control, three framings; measures: agreement between runs, marks on decoys, keyword pairs found, vectors with no control.
- Second pipeline version [ON_KAYIT_YAPI2]: sentences typed as requirement / explanation / note to reader; two runs intersected. The pre-set criterion for calling the direction positive was not met: 19-22 of 30 keyword pairs against 26 for the plain mapper, and lower agreement between runs (0.73 against 0.89).
- Planted sentence [ON_KAYIT_YAPI2_EK1 and the script's seal check]: 8 controls, two kinds of sentence; the hash check must flag all 16 changed texts.
- Missing text [ON_KAYIT_KOR]: predicted that from titles alone the plain mapper keeps at least 0.50 overlap (held: 0.58) with at least half of the controls within run-to-run noise (not held: 22 of 59), and that removing SL5 guidance leaves at least 60% of controls within noise (not held by a hair: 25 of 42).
- Final coverage run [ON_KAYIT_MINATIO_ESLEME]: steps K, T, E as in the report; coverage = a stopper, or a complete see-alert-respond chain; links in both runs accepted. Six predictions, all held (Appendix B of the report).
- Expert key [ON_KAYIT_UZMAN_ANAHTAR]: five predictions, one failed (the pipeline's precision is not above the plain mapper's).
- Technical errors [ON_KAYIT_EK_TEKNIK_HATA]: rate limits, timeouts and connection errors are retried; an answer is never asked for again.

## Notes
- Other hosted models. The first pre-registrations also named `deepseek-v4-flash`, `glm-5.3-flash` and `qwen3.5-397b`. Their runs lost many calls to timeouts and rate limits (45 of 112 for the first, 28 of 113 for the second) and are not used in the report; the partial logs are kept under `sonuclar/yoklama/` and `sonuclar/yapi2/`.
- One changed import. In the sprint working folder the log and client helpers sat in a module shared with another experiment (a persuasion benchmark) that is not part of this report and is not in this repository. They are copied unchanged into `kod/esleme/ortak.py`, and the import lines of `minatio_esleme.py` point there. The pre-registration ON_KAYIT_MINATIO_ESLEME mentions that experiment once, in its list of what was known beforehand.
- Two files differ from their seal. `MUHUR_MINATIO_ESLEME.md` holds the SHA-256 of the files as they were before the run. In this repository `kod/esleme/minatio_esleme.py` differs from its sealed version by the import lines described above, and `on_kayit/ON_KAYIT_MINATIO_ESLEME.md` differs by one bracketed redaction (the names of two unpublished parts of the larger design, in the list of what the run does not include). The author keeps the sealed originals. Every other hash in the seal files matches the file here, except the two RAND files named in `MUHUR_YOKLAMA.md` (PDF and extracted text), which are not redistributed. `.gitattributes` turns off line-ending conversion so the hashes survive a checkout.
- Sources. Control text: NIST SP 800-53 Rev. 5 and the SL5 Standard for AI Security, version 0.1 (arXiv:2605.08449). Attack vectors: paragraphs taken from Nevo et al., Securing AI Model Weights (RAND RR-A2849-1, 2024); the RAND report itself is not redistributed here. Expert mapping: Center for Threat-Informed Defense, NIST 800-53 Rev. 5 to ATT&CK Enterprise v16.1.
- Only public documents were used. This repository stays private until the sprint's infohazard review.
