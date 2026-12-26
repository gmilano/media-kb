"""
coverage_matrix.py — which statutory provisions each REAL Article 28 report actually cites.

Measured, not transcribed. The three documents are private companies' publications; this
KB does not vendor their text (see README "Rights"). What is recorded here is a MEASUREMENT
over text extracted locally with `pdftotext -layout`: which provisions each report cites, and
with what frequency. Run it against your own copy of the PDFs:

    python3 -I coverage_matrix.py /path/to/extract_dir

expecting yt-en.txt, meta.txt, lycorp.txt in that directory.

THE POINT. The three reports answer to three DIFFERENT instruments:
  * Google/YouTube keys its sections to the ACT's Article 28 items (i)-(vi).
  * Meta keys its sections to the ORDINANCE, 施行規則 art.18 paragraphs (3)/(5)/(6)/(7)
    -- which is the instrument pass 155 identified as the report's real specification.
  * LY Corporation cites NEITHER: zero occurrences of 第28条/第二十八条.
A regulator asking "is this report conformant" is therefore comparing documents built to
three different plans, which is what the 統一的な公表様式 announced 2026-12-15 is for.
"""
import re, sys, os

DOCS = {
    "Google LLC / YouTube": ("yt-en.txt", "en"),
    "Meta Platforms / FB+IG+Threads": ("meta.txt", "en"),
    "LY Corporation": ("lycorp.txt", "ja"),
}

# provision -> regex. Kept narrow on purpose; a bare number is NOT a probe (157-R1).
PROBES = [
    ("Act art.28 item (i)",      r"Article 28\s*\(i\)"),
    ("Act art.28 item (ii)",     r"Article 28\s*\(i\)\s*and\s*\(ii\)|Article 28\s*\(ii\)"),
    ("Act art.28 item (iii)",    r"Article 28\s*\(iii\)"),
    ("Act art.28 item (iv)",     r"Article 28\s*\(iv\)"),
    ("Act art.28 item (v)",      r"Article 28\s*\(v\)"),
    ("Act art.28 item (vi)",     r"Article 28\s*\(v\)\s*and\s*\(vi\)|Article 28\s*\(vi\)"),
    ("Act art.28 (JA)",          r"第二十八条|第28条"),
    ("Ord. art.18(3) notify",    r"Art(?:icle)?\.?\s*18\(3\)"),
    ("Ord. art.18(5) takedown",  r"Art(?:icle)?\.?\s*18\(5\)"),
    ("Ord. art.18(5)(ix)/(x) AI",r"Art(?:icle)?\.?\s*18\(5\)\((?:ix|x)\)"),
    ("Ord. art.18(6) self-asmt", r"Art(?:icle)?\.?\s*18\(6\)"),
    ("Ord. art.18(7)",           r"Art(?:icle)?\.?\s*18\(7\)"),
    ("Public authority section", r"Requests from Public Authorities|Government and court-ordered"),
    ("Court order section",      r"Court Ordered Content Actions"),
    ("Self-assessment section",  r"^\s*10\.\s*Self-Assessment|Efforts supporting the Information"),
]

def main(d):
    texts = {}
    for name, (fn, _) in DOCS.items():
        p = os.path.join(d, fn)
        if not os.path.exists(p):
            print(f"MISSING: {p}"); return 2
        texts[name] = open(p, encoding="utf-8", errors="replace").read()

    w = max(len(p) for p, _ in PROBES) + 2
    print(f"{'provision cited':{w}}" + "".join(f"{n.split('/')[0][:14]:>16}" for n in DOCS))
    print("-" * (w + 16 * len(DOCS)))
    tally = {n: 0 for n in DOCS}
    for label, rx in PROBES:
        row = f"{label:{w}}"
        for name in DOCS:
            c = len(re.findall(rx, texts[name], re.M))
            tally[name] += 1 if c else 0
            row += f"{(str(c) if c else '--'):>16}"
        print(row)
    print("-" * (w + 16 * len(DOCS)))
    print(f"{'provisions cited at all':{w}}" + "".join(f"{tally[n]}/{len(PROBES):>2}".rjust(16)
                                                       for n in DOCS))
    print()
    print("READING. Google cites the ACT and omits the public-authority and court-order "
          "FIGURES while citing the item that requires them. Meta cites the ORDINANCE and "
          "carries both sections plus the AI limbs 18(5)(ix)/(x) and all of 18(6). "
          "LY Corporation cites neither instrument: its report predates the duty and was "
          "never built to it. The leaf set is therefore ACHIEVABLE -- one provider does "
          "cover it -- so the other's omissions are a choice, not an infeasibility.")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
