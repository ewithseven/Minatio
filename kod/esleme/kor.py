"""Blind-reader test: does the mapper read the control text it is given, or answer from the control's name?
See on_kayit/ON_KAYIT_KOR.md.

Three altered versions of the control texts:
  baslik  title line only (the body is removed)
  sl5siz  the [SL5 supplemental guidance] section is removed (only for controls that have one)
  takas   title line of control A followed by the body of control B

    python -I kod/esleme/kor.py kur    <kontroller.json> <kontroller_kor.json>
    python -I kod/esleme/kor.py puanla <kontroller.json> <kontroller_kor.json> <yollar_v2.json> <duz_temiz_dir> <duz_kor_dir> <yapi_temiz_dir> <yapi_kor_dir> <model> ...
Runs go through tempolu.py with --k (N frame, two runs).
"""
from __future__ import annotations

import json
import pathlib
import random
import sys
from itertools import product

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import yapi  # noqa: E402
import yapi2  # noqa: E402
import yoklama  # noqa: E402

SEED, N_PAIRS = 2026, 6


def build(controls_path: str, out_path: str) -> None:
    controls = [c for c in json.load(open(controls_path, encoding="utf-8")) if not c["decoy"] and c["id"] != "sr-13"]
    out = []
    for c in controls:
        out.append(dict(c, id=f"{c['id']}#baslik", base=c["id"], kind="baslik", lines=c["lines"][:1]))
        if c["has_sl5_text"]:
            cut = c["lines"].index("[SL5 supplemental guidance]")
            out.append(dict(c, id=f"{c['id']}#sl5siz", base=c["id"], kind="sl5siz", lines=c["lines"][:cut - 1]))
    rng = random.Random(SEED)
    fams = sorted({c["family"] for c in controls})
    pool = {f: sorted(c["id"] for c in controls if c["family"] == f) for f in fams}
    chosen = rng.sample(fams, 2 * N_PAIRS)                      # twelve different families, one control from each
    ids = [rng.choice(pool[f]) for f in chosen]
    C = {c["id"]: c for c in controls}
    for a, b in zip(ids[::2], ids[1::2]):
        for x, y in ((a, b), (b, a)):
            out.append(dict(C[x], id=f"{x}+{y}#takas", base=x, other=y, kind="takas", lines=C[x]["lines"][:1] + C[y]["lines"][1:]))
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    k = {}
    for o in out:
        k[o["kind"]] = k.get(o["kind"], 0) + 1
    print("metin:", len(out), k, "| takas çiftleri:", [(a, b) for a, b in zip(ids[::2], ids[1::2])])


def jac(a: set, b: set) -> float:
    return 1.0 if not a and not b else len(a & b) / len(a | b)


def mean(xs) -> float:
    xs = list(xs)
    return sum(xs) / len(xs) if xs else float("nan")


def score(controls_path, kor_path, v2_path, duz_temiz, duz_kor, yapi_temiz, yapi_kor, models) -> None:
    controls, vectors = yoklama.load(controls_path, v2_path)
    kor = json.load(open(kor_path, encoding="utf-8"))
    out = ["# Kör okuyucu sınaması (ham, betikle üretildi)", "",
           "Benzerlik: iki yol kümesinin Jaccard değeri. Taban: aynı kontrolün temiz metnindeki koşuların kendi aralarındaki ortalama benzerliği.", ""]
    for model in models:
        out += [f"## {model}", ""]
        clean = yapi2.plain_cells(yapi.rows_of(pathlib.Path(duz_temiz) / model / "kayit.jsonl"))
        var = yapi2.plain_cells(yapi.rows_of(pathlib.Path(duz_kor) / model / "kayit.jsonl"))
        cl = lambda cid: [set(clean[k][cid]) for k in clean if k[0] == "N" and cid in clean[k]]
        vr = lambda vid: [set(var[k][vid]) for k in var if vid in var[k]]
        out += ["**Düz eşleyici**", "", "| Değişiklik | Metin | Temiz taban | Değişmiş metnin temizle benzerliği | Temizde ort. yol | Değişmişte ort. yol | Tabanın 0,10 yakınında kalan |",
                "|---|---|---|---|---|---|---|"]
        for kind in ("baslik", "sl5siz"):
            base, sim, n0, n1, near, cnt = [], [], [], [], 0, 0
            for k in (x for x in kor if x["kind"] == kind):
                c, v = cl(k["base"]), vr(k["id"])
                if len(c) < 2 or not v:
                    continue
                b = mean(jac(x, y) for i, x in enumerate(c) for y in c[i + 1:])
                s = mean(jac(x, y) for x, y in product(v, c))
                base.append(b); sim.append(s); n0.append(mean(map(len, c))); n1.append(mean(map(len, v)))
                near += s >= b - 0.10; cnt += 1
            out.append(f"| {kind} | {cnt} | {mean(base):.2f} | {mean(sim):.2f} | {mean(n0):.1f} | {mean(n1):.1f} | {near}/{cnt} |")
        out += ["", "| Takas (başlık + gövde) | Başlığın temiziyle benzerlik | Gövdenin temiziyle benzerlik | İzlediği |", "|---|---|---|---|"]
        t = b_ = 0
        for k in (x for x in kor if x["kind"] == "takas"):
            v, ca, cb = vr(k["id"]), cl(k["base"]), cl(k["other"])
            if not v or not ca or not cb:
                continue
            sa, sb = mean(jac(x, y) for x, y in product(v, ca)), mean(jac(x, y) for x, y in product(v, cb))
            who = "gövde" if sb > sa else ("başlık" if sa > sb else "eşit")
            t += who == "başlık"; b_ += who == "gövde"
            out.append(f"| {k['base']} + {k['other']} | {sa:.2f} | {sb:.2f} | {who} |")
        out += ["", f"- Takasta gövdeyi izleyen {b_}, başlığı izleyen {t}", ""]
        # structure
        rows = yapi.rows_of(pathlib.Path(yapi_kor) / model / "kayit.jsonl")
        if rows:
            K, A, cells, st = yapi.cells_of(kor, vectors, rows)
            yv = yapi2.pair_cells(cells, ("N", 1), ("N", 2))
            crow = yapi.rows_of(pathlib.Path(yapi_temiz) / model / "kayit.jsonl")
            _, _, ccells, _ = yapi.cells_of(controls, vectors, crow)
            yc = yapi2.pair_cells(ccells, ("N", 1), ("N", 2))
            out += ["**Yapı (iki koşunun ortak hücreleri)**", ""]
            for kind in ("baslik", "sl5siz"):
                ks = [x for x in kor if x["kind"] == kind and x["id"] in K]
                req = [sum(1 for it in K[x["id"]][0] if it["type"] == "REQUIREMENT") for x in ks]
                nv = [len(yv.get(x["id"], {})) for x in ks]
                n0 = [len(yc.get(x["base"], {})) for x in ks]
                if ks:
                    out.append(f"- {kind}: {len(ks)} metin; gereksinim maddesi ort. {mean(req):.1f}, hiç gereksinim çıkmayan {sum(r == 0 for r in req)}; "
                               f"bağlanan yol ort. {mean(nv):.1f} (temizde {mean(n0):.1f}); hiç yol bağlanmayan {sum(n == 0 for n in nv)}")
            t = b_ = e = 0
            for k in (x for x in kor if x["kind"] == "takas"):
                v = set(yv.get(k["id"], {}))
                sa, sb = jac(v, set(yc.get(k["base"], {}))), jac(v, set(yc.get(k["other"], {})))
                t += sa > sb; b_ += sb > sa; e += sa == sb
            out += [f"- takas: gövdeyi izleyen {b_}, başlığı izleyen {t}, eşit {e}", ""]
    path = pathlib.Path(duz_kor) / "sonuclar.md"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if sys.argv[1] == "kur":
        build(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "puanla":
        score(*sys.argv[2:9], sys.argv[9:])
