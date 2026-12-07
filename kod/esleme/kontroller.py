"""Builds one text per control: the 60 controls of the SL5 profile plus a few unrelated NIST controls used as decoys.

    python -I kod/esleme/kontroller.py veri/sl5/sl5-profile.json veri/nist/NIST_SP-800-53_rev5_catalog.json veri/sl5/kontroller.json

Each control's text is: title, NIST control statement (parameters filled with the SL5 value where the profile sets
one, otherwise shown as an open assignment), NIST discussion, and the SL5 supplemental guidance where it exists.
Decoys are real NIST controls that the SL5 profile does not select and that concern safety or privacy notices,
not theft of information; they are listed in DECOYS and flagged in the output.
"""
import json
import re
import sys

DECOYS = ["pe-12", "pe-13", "pe-14", "pe-15", "pt-5", "pt-6"]


def walk(controls):
    for c in controls:
        yield c
        yield from walk(c.get("controls", []))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    prof = json.load(open(sys.argv[1], encoding="utf-8"))["profile"]
    cat = json.load(open(sys.argv[2], encoding="utf-8"))["catalog"]
    byid = {c["id"]: c for g in cat["groups"] for c in walk(g.get("controls", []))}
    params = {p["id"]: p for c in byid.values() for p in c.get("params", [])}
    setp = {s["param-id"]: s.get("values", []) for s in prof["modify"].get("set-parameters", [])}
    sl5 = {}
    for a in prof["modify"].get("alters", []):
        sl5[a["control-id"]] = [p["prose"] for ad in a.get("adds", []) for p in ad.get("parts", []) if p.get("prose")]
    selected = [i for imp in prof["imports"] for inc in imp["include-controls"] for i in inc["with-ids"]]

    def fill(text: str, depth: int = 0) -> str:
        def rep(m):
            pid = m.group(1)
            if pid in setp:
                return "[SL5 value: " + "; ".join(setp[pid]) + "]"
            p = params.get(pid)
            if p is None or depth > 3:
                return "[Assignment: organization-defined]"
            if "select" in p:
                how = " (one or more)" if p["select"].get("how-many") == "one-or-more" else ""
                return f"[Selection{how}: " + "; ".join(fill(c, depth + 1) for c in p["select"].get("choice", [])) + "]"
            return f"[Assignment: organization-defined {p.get('label', 'value')}]"
        return re.sub(r"\{\{\s*insert:\s*param,\s*([^\s}]+)\s*\}\}", rep, text)

    def statement(part, out, indent=0):
        lab = next((p["value"] for p in part.get("props", []) if p.get("name") == "label"), "")
        if part.get("prose"):
            out.append("  " * indent + (lab + " " if lab else "") + fill(part["prose"]))
        for q in part.get("parts", []):
            statement(q, out, indent + (1 if part.get("prose") or lab else 0))

    def label(c) -> str:
        return next(p["value"] for p in c["props"] if p.get("name") == "label" and "class" not in p)

    out, missing = [], []
    for cid in selected + DECOYS:
        c = byid.get(cid)
        lines = []
        if c is None:
            missing.append(cid)
            lab, title = cid.upper(), "(control text not in the NIST SP 800-53 catalog)"
        else:
            lab, title = label(c), c["title"]
        lines.append(f"CONTROL {lab}: {title}")
        if c is not None:
            st = []
            for p in c.get("parts", []):
                if p.get("name") == "statement":
                    statement(p, st)
            lines += ["", "[NIST control text]"] + st
            g = [p["prose"] for p in c.get("parts", []) if p.get("name") == "guidance" and p.get("prose")]
            if g:
                lines += ["", "[NIST discussion]"] + [x for para in g for x in fill(para).split("\n") if x.strip()]
        if sl5.get(cid):
            lines += ["", "[SL5 supplemental guidance]"] + [x for para in sl5[cid] for x in para.split("\n") if x.strip()]
        out.append({"id": cid, "label": lab, "title": title, "family": cid.split("-")[0].upper(),
                    "decoy": cid in DECOYS, "has_sl5_text": bool(sl5.get(cid)), "lines": lines})
    json.dump(out, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    n = [sum(len(l.split()) for l in c["lines"]) for c in out]
    print("kontrol:", len(out), "| yem:", sum(c["decoy"] for c in out), "| katalogda olmayan:", missing)
    print("kelime: toplam", sum(n), "en kısa", min(n), "en uzun", max(n))
    left = sum(l.count("{{") for c in out for l in c["lines"])
    print("doldurulmamış yer tutucu:", left)
    for cid in sys.argv[4:]:
        print("\n".join(next(c for c in out if c["id"] == cid)["lines"]), "\n")


if __name__ == "__main__":
    main()
