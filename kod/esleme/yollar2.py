"""Second version of the attack-vector texts: one paragraph per line, so that a quote is not split by PDF line breaks.

    python -I kod/esleme/yollar2.py veri/rand/yollar.json veri/rand/yollar_v2.json

Page headers, page numbers and footnote blocks are removed. Each paragraph keeps the range of original line numbers
it came from ("src"), so a quote can still be traced to the converted report text.
"""
import json
import re
import sys

HEADERS = ("Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models", "Detailed List of Attack Vectors")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    vectors = json.load(open(sys.argv[1], encoding="utf-8"))
    out, npar, nfoot = [], 0, 0
    for v in vectors:
        paras, cur, in_foot = [], [], False

        def flush():
            nonlocal cur
            if cur:
                text = cur[0][1].strip()
                for _, l in cur[1:]:
                    l = l.strip()
                    text = text[:-1] + l if text.endswith("-") and l[:1].islower() else text + " " + l
                paras.append({"src": [cur[0][0], cur[-1][0]], "text": re.sub(r"\s+", " ", text)})
                cur = []

        for n, l in v["lines"]:
            s = l.strip()
            if s in HEADERS or re.fullmatch(r"\d{1,3}", s):          # page header or page number: footnotes end here
                flush()
                in_foot = False
                continue
            if not in_foot and re.match(r"^\d{1,3} [A-Z“\"]", l):  # a footnote starts at the left margin
                flush()
                in_foot = True
            if in_foot:
                nfoot += bool(s)
                continue
            if not s:
                flush()
                continue
            if re.match(r"^(•|–|\d+\.)\s", s):               # a bullet or numbered item starts a new paragraph
                flush()
            cur.append((n, l))
        flush()
        npar += len(paras)
        out.append({"id": v["id"], "category": v["category"], "name": v["name"],
                    "lines": [[i, p["text"]] for i, p in enumerate(paras, 1)], "src": [p["src"] for p in paras]})
    json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    w = [sum(len(t.split()) for _, t in v["lines"]) for v in out]
    print("yol:", len(out), "| paragraf:", npar, "| atılan dipnot satırı:", nfoot, "| kelime en az", min(w), "en çok", max(w))
    v = out[28]
    for n, t in v["lines"]:
        print(f"{n:>3}| {t[:150]}")


if __name__ == "__main__":
    main()
