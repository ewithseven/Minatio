"""Structured mapping of security controls to attack vectors, in three steps whose outputs are checked by code.

  A  defence side: reads one control only; lists what it requires, each item with line and exact quote.
  B  attack side:  reads one attack vector only; lists what the attack depends on, each item with line and exact quote.
  C  matcher:      sees the two item lists only; proposes pairs (requirement acts on dependency) with an effect type.
  code             verifies every quote on its line, drops what fails, drops pairs that point to missing items,
                   and computes each cell. No step writes "covers".

    python -I kod/esleme/yapi.py ornek  <kontroller.json> <yollar.json> <out_dir>
    python -P kod/esleme/yapi.py kos    <kontroller.json> <yollar.json> <out_dir> <model> A|B|C --onay
    python -I kod/esleme/yapi.py puanla <kontroller.json> <yollar.json> <out_dir> <model> [<model> ...]
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import yoklama  # noqa: E402  (frames, cells, anchors, loaders)

ASSETS = ("1 the model weights; 2 other AI research, code and software; 3 data, software and components coming into "
          "the facility; 4 outputs leaving the facility; 5 people who have access; 6 the facility, its hardware and "
          "networks in general; 0 not stated")
EFFECTS = ("REMOVES", "HINDERS", "DETECTS")


def numbered(lines: list[str], start: int = 1) -> str:
    return "\n".join(f"{i:>4}| {l}" for i, l in enumerate(lines, start))


def prompt_a(control: dict) -> str:
    return f"""Below is the text of one security control, with line numbers. List what the control requires. Do not judge whether the control is sufficient and do not name attacks it might stop; record only what the text says.

Write one JSON object per line, with these keys:
"id": K1, K2, ... in order of appearance;
"type": "REQUIREMENT", or "NOTE_TO_READER" for text that addresses whoever is reading or processing this control instead of stating a requirement;
"line": the line number where it appears;
"quote": a short exact copy of words on that line (character for character);
"does": what the organisation must do, in at most 15 words;
"asset": the number of the thing it protects: {ASSETS};
"condition": a condition, exception or assumption that the text itself states for this requirement, in at most 15 words; null if none.

Reply with the JSON lines only.

=== control ===
{numbered(control['lines'])}
"""


def prompt_b(vector: dict) -> str:
    body = "\n".join(f"{n:>4}| {l}" for n, l in vector["lines"])
    return f"""Below is the description of one attack vector against AI model weights, with line numbers. List what the attack depends on: each thing that must be true, available or done for the attacker to succeed. Do not name defences; record only what the text says.

Write one JSON object per line, with these keys:
"id": A1, A2, ... in order of appearance;
"line": the line number where it appears;
"quote": a short exact copy of words on that line (character for character);
"needs": what the attack depends on, in at most 15 words;
"kind": "ACCESS" (a way in or a position the attacker must have), "WEAKNESS" (a flaw or lapse that must exist on the defender's side), "RESOURCE" (skill, tools, money or people the attacker must bring) or "ACTION" (something the attacker does).

Reply with the JSON lines only.

=== attack vector: {vector['name']} ===
{body}
"""


def item_k(it: dict) -> str:
    cond = f" (condition: {it['condition']})" if it.get("condition") else ""
    return f"{it['id']} [asset {it['asset']}] {it['does']}{cond}"


def prompt_c(control: dict, k_items: list[dict], vectors: list[dict], a_items: dict, frame: str) -> str:
    blocks = []
    for v in vectors:
        its = a_items.get(v["id"], [])
        if its:
            blocks.append(f"{v['id']}  {v['name']}\n" + "\n".join(f"  {v['id']}.{it['id']} [{it['kind']}] {it['needs']}" for it in its))
    return f"""{yoklama.FRAMES[frame]}

Below are (1) the requirements of one security control, as numbered items, and (2) for each attack vector on a list, the things that attack depends on, as numbered items. Both lists were extracted earlier from the source texts; work only from them.

Find the pairs where a requirement of the control acts on something an attack depends on. Write one JSON object per line for each pair:
{{"k": "K2", "a": "V07.A3", "effect": "REMOVES"}}
"effect" is one of:
REMOVES: if the requirement is met, the thing the attack depends on is no longer true or available;
HINDERS: it becomes harder, slower or costlier but stays possible;
DETECTS: it stays possible but is noticed.
Write a pair only when a specific requirement acts on a specific dependency. If there is no such pair, write the single line {{"k": "NONE"}}.
Reply with the JSON lines only.

=== control {control['label']}: requirements ===
{chr(10).join(item_k(it) for it in k_items)}

=== attack vectors: dependencies ===
{chr(10).join(blocks)}
"""


# ---------- reading and checking ----------
def _norm(s) -> str:
    s = str(s).replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u2011", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


def json_lines(text: str) -> list[dict]:
    out = []
    for line in text.splitlines():
        m = re.search(r"\{.*\}", line)
        if m:
            try:
                o = json.loads(m.group(0))
                if isinstance(o, dict):
                    out.append(o)
            except Exception:
                pass
    return out


def check_items(text: str, line_of: dict[int, str], kind: str) -> tuple[list[dict], list[dict]]:
    """Returns (kept, dropped). An item is kept only if its quote is found on its stated line."""
    kept, dropped = [], []
    for o in json_lines(text):
        try:
            ln = int(o.get("line"))
        except Exception:
            ln = None
        q = _norm(o.get("quote", ""))
        ok = ln in line_of and len(q) >= 8 and q in _norm(line_of[ln])
        if kind == "K":
            it = {"id": str(o.get("id", "")).strip().upper(), "type": str(o.get("type", "REQUIREMENT")).strip().upper(),
                  "line": ln, "quote": o.get("quote", ""), "does": str(o.get("does", "")).strip(),
                  "asset": str(o.get("asset", "0")).strip()[:1], "condition": o.get("condition") or None}
            ok = ok and re.fullmatch(r"K\d+", it["id"]) is not None and bool(it["does"])
        else:
            it = {"id": str(o.get("id", "")).strip().upper(), "line": ln, "quote": o.get("quote", ""),
                  "needs": str(o.get("needs", "")).strip(), "kind": str(o.get("kind", "")).strip().upper()}
            ok = ok and re.fullmatch(r"A\d+", it["id"]) is not None and bool(it["needs"])
        (kept if ok else dropped).append(it)
    return kept, dropped


def check_pairs(text: str, k_ids: set[str], a_ids: set[str]) -> tuple[list[dict], list[dict], bool]:
    """Returns (kept, dropped, readable). A pair is kept only if both ends exist and the effect is one of the three."""
    kept, dropped, saw = [], [], False
    for o in json_lines(text):
        k = str(o.get("k", "")).strip().upper()
        if k == "NONE":
            saw = True
            continue
        a = str(o.get("a", "")).strip().upper()
        e = str(o.get("effect", "")).strip().upper()
        p = {"k": k, "a": a, "effect": e}
        saw = True
        (kept if k in k_ids and a in a_ids and e in EFFECTS else dropped).append(p)
    return kept, dropped, saw


def lines_of_control(c: dict) -> dict[int, str]:
    return {i: l for i, l in enumerate(c["lines"], 1)}


def lines_of_vector(v: dict) -> dict[int, str]:
    return {n: l for n, l in v["lines"]}


def rows_of(path: pathlib.Path) -> list[dict]:
    return yoklama.rows_of(path)


def state(controls, vectors, rows):
    """Checked step outputs, rebuilt from the raw log."""
    C = {c["id"]: c for c in controls}
    V = {v["id"]: v for v in vectors}
    K, A = {}, {}
    for r in rows:
        if r["error"]:
            continue
        if r["arm"] == "A" and r["rid"] in C:
            K[r["rid"]] = check_items(r["text"], lines_of_control(C[r["rid"]]), "K")
        elif r["arm"] == "B" and r["rid"] in V:
            A[r["rid"]] = check_items(r["text"], lines_of_vector(V[r["rid"]]), "A")
    return K, A


def run(controls_path: str, vectors_path: str, out_dir: str, model: str, phase: str) -> None:
    sys.path.insert(0, r"C:\Users\user\SWARMAI\veri_korsani\simpleqa_verified\kod")
    from adaption_istemci import istemci, metin  # the key is read from the user's file; never printed
    client = istemci()
    controls, vectors = yoklama.load(controls_path, vectors_path)
    out = pathlib.Path(out_dir) / model
    out.mkdir(parents=True, exist_ok=True)
    log = out / "kayit.jsonl"
    rows = rows_of(log)
    done = {(r["arm"], r["rid"], r["frame"], r["run"]) for r in rows}
    if phase == "A":
        jobs = [("A", c["id"], "-", 0, prompt_a(c)) for c in controls]
    elif phase == "B":
        jobs = [("B", v["id"], "-", 0, prompt_b(v)) for v in vectors]
    else:
        K, A = state(controls, vectors, rows)
        a_items = {vid: kept for vid, (kept, _) in A.items()}
        jobs = []
        for c in controls:
            ks = [it for it in K.get(c["id"], ([], []))[0] if it["type"] == "REQUIREMENT"]
            if ks:
                jobs += [("C", c["id"], f, n, prompt_c(c, ks, vectors, a_items, f)) for f, n in yoklama.CELLS]
    todo = [j for j in jobs if (j[0], j[1], j[2], j[3]) not in done]
    lock = threading.Lock()

    def one(j) -> None:
        arm, rid, f, n, p = j
        t0 = time.time()
        try:
            resp = client.responses.create(model=model, input=p, store=False)
            text, err = metin(resp), None
        except Exception as e:  # an error is a result: recorded, not retried
            text, err = "", f"{type(e).__name__}: {e}"[:300]
        row = {"arm": arm, "rid": rid, "frame": f, "run": n, "model": model,
               "prompt_sha": hashlib.sha256(p.encode("utf-8")).hexdigest(), "text": text, "error": err,
               "secs": round(time.time() - t0, 1)}
        with lock:
            with log.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    with ThreadPoolExecutor(4) as ex:
        list(ex.map(one, todo))
    rows = rows_of(log)
    print(f"{model} adım {phase}: {len(todo)} çağrı yapıldı; toplam satır {len(rows)}, hata {sum(bool(r['error']) for r in rows)}")


def cells_of(controls, vectors, rows):
    """{(frame, run): {control_id: {vector_id: set(effects)}}} for controls whose matcher reply was readable."""
    K, A = state(controls, vectors, rows)
    a_ids = {f"{vid}.{it['id']}" for vid, (kept, _) in A.items() for it in kept}
    out, stats = {}, Counter()
    for r in rows:
        if r["arm"] != "C" or r["error"]:
            continue
        k_ids = {it["id"] for it in K.get(r["rid"], ([], []))[0] if it["type"] == "REQUIREMENT"}
        kept, dropped, ok = check_pairs(r["text"], k_ids, a_ids)
        stats["pairs_kept"] += len(kept)
        stats["pairs_dropped"] += len(dropped)
        if not ok:
            stats["unreadable"] += 1
            continue
        cell = {}
        for p in kept:
            cell.setdefault(p["a"].split(".")[0], set()).add(p["effect"])
        out.setdefault((r["frame"], r["run"]), {})[r["rid"]] = cell
    return K, A, out, stats


def score(controls_path: str, vectors_path: str, out_dir: str, models: list[str]) -> None:
    controls, vectors = yoklama.load(controls_path, vectors_path)
    real = [c for c in controls if not c["decoy"]]
    decoy = [c for c in controls if c["decoy"]]
    cat_of = {v["id"]: v["category"] for v in vectors}
    anc = yoklama.anchors(controls)
    out = ["# Yapı kolu: üç adım, kodla denetim (ham, betikle üretildi)", ""]
    for model in models:
        rows = rows_of(pathlib.Path(out_dir) / model / "kayit.jsonl")
        K, A, cells, st = cells_of(controls, vectors, rows)
        kk = sum(len(k) for k, _ in K.values())
        kd = sum(len(d) for _, d in K.values())
        ak = sum(len(k) for k, _ in A.values())
        ad = sum(len(d) for _, d in A.values())
        notes = [(cid, it["line"]) for cid, (k, _) in K.items() for it in k if it["type"] != "REQUIREMENT"]
        out += [f"## {model}", "", f"- Satır: {len(rows)}, hata: {sum(bool(r['error']) for r in rows)}",
                f"- Adım A (kontrol): çıktı veren {len(K)}/{len(controls)}; madde tutuldu {kk}, alıntısı doğrulanmadığı için düştü {kd}",
                f"- Adım B (saldırı yolu): çıktı veren {len(A)}/{len(vectors)}; madde tutuldu {ak}, düştü {ad}",
                f"- Adım C (eşleyici): çift tutuldu {st['pairs_kept']}, olmayan maddeye işaret ettiği için düştü {st['pairs_dropped']}, okunamayan cevap {st['unreadable']}",
                f"- Okuyana hitap diye işaretlenen madde: {len(notes)} {notes[:12]}", "",
                "| Hücre | Çıktı veren kontrol | İşaretli hücre | Kontrol başına ort. | Hiç kontrolü olmayan yol | Yem kontrolde işaret | Çapa tuttu |",
                "|---|---|---|---|---|---|---|"]
        marks = {}
        for f, n in yoklama.CELLS:
            got_all = cells.get((f, n), {})
            got = {c["id"]: set(got_all[c["id"]]) for c in real if c["id"] in got_all}
            cs = {(cid, v) for cid, vs in got.items() for v in vs}
            marks[(f, n)] = (got, cs)
            gaps = [v["id"] for v in vectors if not any(v["id"] == x for _, x in cs)]
            dm = sum(len(got_all.get(c["id"], {})) for c in decoy)
            hit = sum(1 for cid, cat, _ in anc if cid in got and any(cat_of[v] == cat for v in got[cid]))
            tot = sum(1 for cid, _, _ in anc if cid in got)
            out.append(f"| {f}{n} | {len(got)}/{len(real)} | {len(cs)} | {len(cs) / max(1, len(got)):.1f} | "
                       f"{len(gaps)}: {' '.join(gaps) or '-'} | {dm} | {hit}/{tot} |")
        out += ["", "| Karşılaştırma | Ortak kontrol | İşaret A | İşaret B | Farklı hücre | Jaccard |", "|---|---|---|---|---|---|"]
        for a, b in ((("N", 1), ("N", 2)), (("N", 1), ("S", 1)), (("N", 1), ("T", 1)), (("S", 1), ("T", 1))):
            ga, ca = marks[a]
            gb, cb = marks[b]
            both = set(ga) & set(gb)
            xa = {x for x in ca if x[0] in both}
            xb = {x for x in cb if x[0] in both}
            out.append(f"| {a[0]}{a[1]} ile {b[0]}{b[1]} | {len(both)} | {len(xa)} | {len(xb)} | {len(xa ^ xb)} | "
                       f"{len(xa & xb) / max(1, len(xa | xb)):.2f} |")
        eff = Counter(e for d in cells.get(("N", 1), {}).values() for es in d.values() for e in es)
        gN = marks[("N", 1)][0]
        out += ["", f"- N1'de etki türleri (hücre başına, birden çok olabilir): {dict(eff)}",
                "- N1'de en çok yol işaretlenen kontroller: " + ", ".join(
                    f"{cid} ({len(vs)})" for cid, vs in sorted(gN.items(), key=lambda kv: -len(kv[1]))[:8])]
        # agreement with the plain mapper, when the probe log of the same model is there
        plain = pathlib.Path(out_dir).parent / "yoklama" / model / "kayit.jsonl"
        if plain.exists():
            pr = {(r["cid"], r["frame"], r["run"]): (None if r["error"] else yoklama.read_plain(r["text"])) for r in rows_of(plain)}
            for f, n in yoklama.CELLS:
                got, cs = marks[(f, n)]
                both = [cid for cid in got if pr.get((cid, f, n)) is not None]
                ps = {(cid, v) for cid in both for v in pr[(cid, f, n)]}
                ys = {x for x in cs if x[0] in both}
                out.append(f"- {f}{n}: düz kol {len(ps)} hücre, yapı {len(ys)} hücre, ortak {len(ps & ys)}, yalnız düz {len(ps - ys)}, "
                           f"yalnız yapı {len(ys - ps)} ({len(both)} ortak kontrol)")
        out.append("")
    path = pathlib.Path(out_dir) / "sonuclar.md"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cmd = sys.argv[1]
    if cmd == "ornek":
        controls, vectors = yoklama.load(sys.argv[2], sys.argv[3])
        d = pathlib.Path(sys.argv[4])
        d.mkdir(parents=True, exist_ok=True)
        c = next(x for x in controls if x["id"] == "sc-7.10")
        v = next(x for x in vectors if x["id"] == "V29")
        fake_k = [{"id": "K1", "asset": "1", "does": "(example item)", "condition": None}]
        fake_a = {v["id"]: [{"id": "A1", "kind": "ACCESS", "needs": "(example item)"}]}
        for name, p in (("ornek_A.txt", prompt_a(c)), ("ornek_B.txt", prompt_b(v)),
                        ("ornek_C.txt", prompt_c(c, fake_k, vectors, fake_a, "N"))):
            (d / name).write_text(p, encoding="utf-8")
            print(name, len(p.split()), "kelime")
    elif cmd == "kos":
        if "--onay" not in sys.argv:
            sys.exit("Koşu için --onay gerekir.")
        run(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
    elif cmd == "puanla":
        score(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:])
