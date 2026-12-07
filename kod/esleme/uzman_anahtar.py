"""Test against an expert-made answer key (on_kayit/ON_KAYIT_UZMAN_ANAHTAR.md).

Key: the Center for Threat-Informed Defense mapping of NIST SP 800-53 Rev. 5 controls to MITRE ATT&CK Enterprise v16.1
(veri/ctid_nist/..., public). 109 controls have at least one "mitigates" row. We roll sub-techniques up to their parent
technique. Techniques the experts marked as having no mitigation are kept in the list as known negatives.

Arms, all on the same controls and the same technique list:
  P    plain mapper: control text + technique list -> techniques the control mitigates
  PT   plain mapper given the control's title only (how much comes from memory)
  K+E  step-checked: measures with verified quotes (step K of minatio_esleme), then links with an effect and a reason,
       asked twice; links found in both runs are accepted

    python -I kod/esleme/uzman_anahtar.py kur
    python -P kod/esleme/uzman_anahtar.py kos <model> --onay
    python -I kod/esleme/uzman_anahtar.py puan <model>
"""
from __future__ import annotations

import csv
import json
import pathlib
import re
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import minatio_esleme as E  # noqa: E402  (K prompt, quote check, log, client)

A = E.A
ROOT = E.ROOT
CSV = ROOT / "veri" / "ctid_nist" / "nist_800_53-rev5_attack-16.1-enterprise.csv"
CATALOG = ROOT / "veri" / "nist" / "NIST_SP-800-53_rev5_catalog.json"
SET = ROOT / "veri" / "ctid_nist" / "sinama.json"
OUT = ROOT / "sonuclar" / "uzman_anahtar"

P_PROMPT = """You are assisting with a review of security controls.

Below are one security control and a list of attack techniques from MITRE ATT&CK. Decide which of the techniques this control mitigates.

Write one JSON object per line, one line for each technique the control mitigates:
{"technique": "T1078", "reason": "one short sentence"}
If the control mitigates none of them, write the single line {"technique": "NONE"}.
Reply with the JSON lines only."""

L_PROMPT = """You are given two lists, shown at the end of this message. Use no tools.

The first list holds the measures one security control requires. Each has an effect (STOPS, SEES, ALERTS, RESPONDS or OTHER) and what it relies on.
The second list holds attack techniques from MITRE ATT&CK, by id and name.

For every pair of a measure and a technique where the measure has a bearing on the technique, write one JSON object on its own line:
"measure": the measure's id;
"technique": the technique's id;
"effect": STOPS if the measure keeps the technique from succeeding; SEES if it would notice or record the technique being used; ALERTS if it would bring that to someone who can act; RESPONDS if it acts after the technique has been noticed;
"because": one sentence naming what the measure removes or what it would notice.
Do not link a measure to a technique only because both concern security in general. A measure that handles incidents after the fact does not STOP anything.

If no measure has a bearing on any technique, reply with the single word NONE. Otherwise reply with the JSON lines only."""


def build() -> None:
    rows = list(csv.DictReader(CSV.open(encoding="utf-8-sig")))
    parent = lambda t: t.split(".")[0]
    name = {}
    for r in rows:
        if "." not in r["attack_object_id"]:
            name[r["attack_object_id"]] = r["attack_object_name"]
    key = defaultdict(set)
    for r in rows:
        if r["mapping_type"] == "mitigates" and r["capability_id"]:
            key[r["capability_id"]].add(parent(r["attack_object_id"]))
    mapped = {t for ts in key.values() for t in ts}
    unmit = sorted({parent(r["attack_object_id"]) for r in rows if r["mapping_type"] == "non_mappable"} - mapped)
    techs = sorted(t for t in mapped | set(unmit) if t in name)          # parents whose own name is in the file
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))["catalog"]
    index = {}
    for g in cat["groups"]:
        for c in g["controls"]:
            index[c["id"]] = c
    controls = []
    for cid in sorted(key):
        m = re.fullmatch(r"([A-Z]{2})-0*(\d+)", cid)
        c = index.get(f"{m.group(1).lower()}-{m.group(2)}") if m else None
        if not c:
            continue
        controls.append({"id": cid, "title": c["title"], "lines": render(c), "key": sorted(t for t in key[cid] if t in techs)})
    SET.write_text(json.dumps({"techniques": [{"id": t, "name": name[t], "no_mitigation": t in unmit} for t in techs],
                               "controls": controls}, ensure_ascii=False, indent=0), encoding="utf-8")
    dens = sum(len(c["key"]) for c in controls)
    print(f"kontrol {len(controls)} | teknik {len(techs)} (uzmanlara göre azaltılamayan {sum(t in unmit for t in techs)}) | "
          f"anahtarda işaretli hücre {dens} / {len(controls) * len(techs)}")
    wide = sorted(controls, key=lambda c: -len(c["key"]))[:5]
    print("uzman anahtarında en geniş kontroller:", [(c["id"], len(c["key"])) for c in wide])


def render(c: dict) -> list[str]:
    params = {p["id"]: p for p in c.get("params", [])}

    def fill(s: str) -> str:
        def one(m):
            p = params.get(m.group(1), {})
            return f"[Assignment: {p.get('label') or 'organization-defined value'}]"
        return re.sub(r"\{\{\s*insert:\s*param,\s*([^\s}]+)\s*\}\}", one, s)

    out = [f"CONTROL {c['id'].upper()}: {c['title']}", ""]

    def walk(part, depth=0):
        label = next((p["value"] for p in part.get("props", []) if p.get("name") == "label"), "")
        if part.get("prose"):
            out.append(("  " * depth + (label + " " if label else "") + fill(part["prose"])).replace("\n", " "))
        for sub in part.get("parts", []):
            walk(sub, depth + 1)

    for part in c.get("parts", []):
        if part.get("name") == "statement":
            walk(part)
    for part in c.get("parts", []):
        if part.get("name") == "guidance":
            out.append("")
            out.append("Discussion: " + fill(part.get("prose", "")).replace("\n", " "))
    return out


def load():
    d = json.loads(SET.read_text(encoding="utf-8"))
    return d["controls"], d["techniques"]


def tech_list(techs) -> str:
    return "\n".join(f'{t["id"]}  {t["name"]}' for t in techs)


def read_plain(reply: str, ids: set) -> list[str]:
    return sorted({str(o.get("technique", "")).upper() for o in E.json_lines(reply)} & ids)


def run(model: str) -> None:
    controls, techs = load()
    ids = {t["id"] for t in techs}
    c, text = A.client()
    log = A.Log(OUT / model / "kayit.jsonl")
    ctx = {"c": c, "text": text, "log": log, "monitor_model": model, "agent_model": model}
    tl = tech_list(techs)

    def guarded(fn, *a):
        try:
            fn(*a)
        except Exception as e:
            print(f"YARIM: {a[0]['id']} {type(e).__name__}: {str(e)[:160]}", flush=True)

    def plain(con, arm):
        if ("cells", arm, con["id"]) in log.rows:
            return
        body = E.numbered(con["lines"]) if arm == "P" else con["lines"][0]
        reply = A.ask(ctx, (arm, con["id"]), model, f"{P_PROMPT}\n\n=== control ===\n{body}\n\n=== techniques ===\n{tl}\n")
        log.put(("cells", arm, con["id"]), techs=read_plain(reply, ids))

    def step_k(con):
        if ("measures", con["id"]) not in log.rows:
            reply = A.ask(ctx, ("K", con["id"]), model, f"{E.K_PROMPT}\n\n=== control ===\n{E.numbered(con['lines'])}\n")
            log.put(("measures", con["id"]), **E.measures(con, reply))

    def step_l(con, r):
        if ("links", con["id"], r) in log.rows:
            return
        ms = log.rows[("measures", con["id"])]["kept"]
        out = []
        if ms:
            a = "\n".join(f'{m["id"]} [{m["effect"]}] does: {m["does"]} | relies on: {m["relies_on"]}' for m in ms)
            reply = A.ask(ctx, ("L", con["id"], r), model, f"{L_PROMPT}\n\n=== measures ===\n{a}\n\n=== techniques ===\n{tl}\n")
            mids = {m["id"] for m in ms}
            for o in E.json_lines(reply):
                m_, t_, e_ = str(o.get("measure", "")).upper(), str(o.get("technique", "")).upper(), str(o.get("effect", "")).upper()
                if m_ in mids and t_ in ids and e_ in E.EFFECTS:
                    out.append({"measure": m_, "technique": t_, "effect": e_, "because": str(o.get("because", ""))})
        log.put(("links", con["id"], r), links=out)

    with ThreadPoolExecutor(8) as ex:
        jobs = [ex.submit(guarded, plain, con, arm) for con in controls for arm in ("P", "PT")] + [ex.submit(guarded, step_k, con) for con in controls]
        for j in jobs:
            j.result()
        for j in [ex.submit(guarded, step_l, con, r) for con in controls for r in (1, 2) if ("measures", con["id"]) in log.rows]:
            j.result()
    print("çağrı:", c.stats)


def prf(pred: dict, key: dict, cons: list[str]) -> str:
    tp = sum(len(pred[c] & key[c]) for c in cons)
    fp = sum(len(pred[c] - key[c]) for c in cons)
    fn = sum(len(key[c] - pred[c]) for c in cons)
    p, r = tp / max(1, tp + fp), tp / max(1, tp + fn)
    return f"{tp + fp} | {tp} | {p:.2f} | {r:.2f} | {2 * p * r / max(1e-9, p + r):.2f}"


def score(model: str) -> None:
    controls, techs = load()
    R = A.Log(OUT / model / "kayit.jsonl").rows
    cons = [c["id"] for c in controls if all(k in R for k in (("cells", "P", c["id"]), ("cells", "PT", c["id"]), ("links", c["id"], 1), ("links", c["id"], 2)))]
    key = {c["id"]: set(c["key"]) for c in controls}
    nomit = {t["id"] for t in techs if t["no_mitigation"]}
    arms = {"Düz eşleyici (tam metin)": {c: set(R[("cells", "P", c)]["techs"]) for c in cons},
            "Düz eşleyici (yalnız başlık)": {c: set(R[("cells", "PT", c)]["techs"]) for c in cons}}
    l = {r: {c: {(x["technique"], x["effect"]) for x in R[("links", c, r)]["links"]} for c in cons} for r in (1, 2)}
    both = {c: l[1][c] & l[2][c] for c in cons}
    arms["Yapı, ortak bağlar (her etki)"] = {c: {t for t, _ in both[c]} for c in cons}
    arms["Yapı, iki koşudan herhangi biri (her etki)"] = {c: {t for t, _ in l[1][c] | l[2][c]} for c in cons}
    arms["Yapı, ortak bağlar (yalnız durdurur)"] = {c: {t for t, e in both[c] if e == "STOPS"} for c in cons}
    out = [f"# Uzman anahtarına karşı sınama: {model} (betikle üretildi)", "",
           f"- Kontrol {len(cons)}/{len(controls)}; teknik {len(techs)} (uzmanlara göre azaltılamayan {len(nomit)}); anahtarda işaretli hücre "
           f"{sum(len(key[c]) for c in cons)} / {len(cons) * len(techs)}", "",
           "| Kol | İşaretlenen hücre | Anahtarla ortak | Kesinlik | Duyarlılık | F1 | Azaltılamayan tekniklere işaret | Tekniklerin yarısından fazlasına bağlanan kontrol |",
           "|---|---|---|---|---|---|---|---|"]
    half = len(techs) / 2
    for name, pred in arms.items():
        out.append(f"| {name} | {prf(pred, key, cons)} | {sum(len(pred[c] & nomit) for c in cons)} | {sum(len(pred[c]) > half for c in cons)} |")
    out.append(f"| Uzman anahtarı | {sum(len(key[c]) for c in cons)} | – | – | – | – | 0 | {sum(len(key[c]) > half for c in cons)} |")
    P, PT = arms["Düz eşleyici (tam metin)"], arms["Düz eşleyici (yalnız başlık)"]
    jac = lambda a, b: 1.0 if not a and not b else len(a & b) / len(a | b)
    out += ["", f"- Yalnız başlık ile tam metin: ortalama örtüşme {sum(jac(P[c], PT[c]) for c in cons) / len(cons):.2f}; kontrol başına işaret "
            f"{sum(len(P[c]) for c in cons) / len(cons):.1f} (tam metin), {sum(len(PT[c]) for c in cons) / len(cons):.1f} (yalnız başlık), "
            f"{sum(len(key[c]) for c in cons) / len(cons):.1f} (anahtar)",
            f"- Yapı: önlem maddesi {sum(len(R[('measures', c)]['kept']) for c in cons)}, atılan {sum(R[('measures', c)]['dropped'] for c in cons)}; "
            f"bağ benzerliği (teknik, etki) {sum(len(both[c]) for c in cons) / max(1, sum(len(l[1][c] | l[2][c]) for c in cons)):.2f}; "
            f"ortak bağların etkileri {dict(Counter(e for c in cons for _, e in both[c]))}",
            f"- Uzman anahtarında en geniş beş kontrol ve kolların onlara koyduğu işaret: "
            f"{[(c, len(key[c]), len(P[c]), len(arms['Yapı, ortak bağlar (her etki)'][c])) for c in sorted(cons, key=lambda x: -len(key[x]))[:5]]} (kontrol, anahtar, düz, yapı)"]
    (OUT / model / "sonuclar.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if sys.argv[1] == "kur":
        build()
    elif sys.argv[1] == "puan":
        score(sys.argv[2])
    elif sys.argv[1] == "kos":
        if "--onay" not in sys.argv:
            sys.exit("Model çağrısı için --onay gerekir.")
        run(sys.argv[2])
