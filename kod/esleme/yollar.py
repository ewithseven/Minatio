"""Splits Appendix A of the RAND report text into the 38 attack vectors of its Table 5.1.

    python -I kod/esleme/yollar.py veri/rand/metin/RAND_RRA2849-1.txt veri/rand/yollar.json

Names and categories are copied from Table 5.1. Each vector's text is the appendix section under its heading,
kept with the original line numbers so that any quote can be traced back to the converted report text.
"""
import json
import re
import sys

TABLE = [
    ("Running Unauthorized Code", [
        "Exploiting vulnerabilities for which a patch exists (attacking non-updated software)",
        "Exploiting reported but not (fully) patched vulnerabilities",
        "Finding and exploiting individual zero-days",
        "Direct access to zero-days at scale"]),
    ("Compromising Existing Credentials", [
        "Social engineering",
        "Password brute-forcing and cracking",
        "Exploitation of exposed credentials",
        "Expanding illegitimate access (e.g., escalating privileges)"]),
    ("Undermining the Access Control System Itself", [
        "Encryption/authentication vulnerabilities (in the access control system)",
        "Intentional backdoors in algorithms, protocols, or products (in the access control system)",
        "Code vulnerabilities (in the access control system)",
        "Access to secret material undermining a protocol"]),
    ("Bypassing Primary Security System Altogether", [
        "Incorrect configuration or security policy implementation",
        "Additional (less secure) copies of sensitive data",
        "Alternative (less secure) authentication or access schemes"]),
    ("AI-Specific Attack Vectors", [
        "Discovering existing vulnerabilities in the ML stack",
        "Intentional ML supply chain compromise",
        "Prompt-triggered code execution",
        "Model extraction",
        "Model distillation"]),
    ("Nontrivial Access to Data or Networks", [
        "Digital access to air-gapped networks",
        "Side-channel attacks (including through leaked emanations; i.e., TEMPEST attacks)",
        "Eavesdropping and wiretaps"]),
    ("Unauthorized Physical Access to Systems", [
        "Direct physical access to sensitive systems",
        "Malicious placement of portable devices",
        "Physical access to devices in other locations",
        "Evasion of physical access control systems",
        "Penetration of physical hardware security",
        "Armed break-in",
        "Military takeover"]),
    ("Supply Chain Attacks", [
        "Services and equipment the organization uses",
        "Code and infrastructure incorporated into the codebase",
        "Vendors with access to information"]),
    ("Human Intelligence", [
        "Bribes and cooperation",
        "Extortion",
        "Candidate placement",
        "Organizational leverage attacks",
        "Organizationally approved access"]),
]


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    lines = open(sys.argv[1], encoding="utf-8").read().split("\n")
    a = max(i for i, l in enumerate(lines) if l.strip() == "APPENDIX A")
    b = max(i for i, l in enumerate(lines) if l.strip() == "APPENDIX B")

    def find(title: str, start: int) -> int | None:
        # the appendix spells out "ML" as "Machine Learning" in its headings
        keys = (norm(title)[:26], norm(title.replace("ML", "machine learning"))[:26])
        for i in range(start, b):
            s = lines[i].strip()
            if s and len(s) < 95 and not s.startswith(("•", "–")) and not re.match(r"^\d+ ", s) and norm(s).startswith(keys):
                return i
        return None

    marks, pos, missing = [], a, []
    for cat, names in TABLE:
        c = find(cat, pos)
        if c is None:
            missing.append("CATEGORY " + cat)
        else:
            marks.append((c, "cat", cat, cat))
            pos = c + 1
        for n in names:
            v = find(n, pos)
            if v is None:
                missing.append(n)
            else:
                marks.append((v, "vec", cat, n))
                pos = v + 1
    marks.sort()
    out = []
    for j, (i, kind, cat, name) in enumerate(marks):
        if kind != "vec":
            continue
        end = marks[j + 1][0] if j + 1 < len(marks) else b
        body = [(k + 1, lines[k]) for k in range(i, end)]
        out.append({"id": f"V{len(out) + 1:02d}", "category": cat, "name": name, "first_line": i + 1, "last_line": end,
                    "lines": body})
    json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("bulunan yol:", len(out), "| bulunamayan:", missing)
    for v in out:
        print(f"{v['id']} {v['first_line']:>5}-{v['last_line']:<5} {v['last_line'] - v['first_line'] + 1:>4} satır | "
              f"{lines[v['first_line'] - 1].strip()[:70]}")


if __name__ == "__main__":
    main()
