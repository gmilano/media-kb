#!/usr/bin/env python3
"""pass 185 -- `185-P2`: add a TITLE-NORMALISING term to `Pattern 547` and score it over every
committed MIT body. Zero network.

The pre-seal decomposed the 135 residuals on the 446 distinct bodies:
  non-canonical TITLE line 52 (38.5 %) | whitespace 45 (33.3 %) | SECOND copyright line 36 (26.7 %)
  | backslash escapes 1 | unexplained 1
`Pattern 544`'s target class -- byte/character difference in the holder -- is 0 of 135.

`Pattern 547` hard-codes exactly two title cases (+10 for 'The MIT License (MIT)', -13 for none).
The term below MEASURES the title line instead: the screen's constant is the body minus its title,
so the correction is the title's own byte length plus its separator. Rules: 178-D1 bytes not text;
167-R5 flatten before matching; 148-R3 it is a SCREEN, never an assertion.
"""
import os, re, json, hashlib
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
GRANT = b"to deal in the software without restriction"
OLD_TITLE = "The MIT License (MIT)"

bodies = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    b = os.path.basename(dp)
    if not (b.startswith("bodies") or b.startswith("exhibits") or b.startswith("nt_bodies")):
        continue
    for fn in fns:
        p = os.path.join(dp, fn)
        if not os.path.isfile(p) or fn.split("::")[-1].startswith("NOTICE"):
            continue
        blob = open(p, "rb").read()
        if GRANT in re.sub(rb"\s+", b" ", blob).lower():
            bodies[os.path.relpath(p, ROOT)] = blob
uniq = {}
for rel, blob in bodies.items():
    uniq.setdefault((os.path.basename(rel).split("::")[0],
                     hashlib.sha256(blob).hexdigest()), rel)
pop = {rel: bodies[rel] for rel in uniq.values()}
print(f"MIT bodies committed: {len(bodies)}   distinct (repo, content): {len(pop)}")

def parts(blob):
    txt = blob.decode("utf-8", "replace")
    fl = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    return txt, fl.strip(), (m.group(1).strip() if m else None)

def p547(blob):
    txt, fl, holder = parts(blob)
    if holder is None: return None
    v = 1052 + len(holder.encode())
    if fl == OLD_TITLE: v += 10
    elif fl.lower().startswith("copyright"): v -= 13
    if not blob.endswith(b"\n"): v -= 1
    return v

def p551(blob):
    """Pattern 551: MEASURE the title instead of enumerating it.
    base 1039 B is the MIT body with NO title line and no copyright holder; a title contributes
    len(title) + 2 newlines."""
    txt, fl, holder = parts(blob)
    if holder is None: return None
    titleless = fl.lower().startswith("copyright")
    v = 1039 + len(holder.encode())
    if not titleless:
        v += len(fl.encode()) + 2
    if not blob.endswith(b"\n"): v -= 1
    return v

for label, fn in (("Pattern 547 (two hard-coded title cases)", p547),
                  ("Pattern 551 (title MEASURED, not enumerated)", p551)):
    e = s = u = 0
    for rel, blob in pop.items():
        v = fn(blob)
        if v is None: u += 1; continue
        s += 1; e += (len(blob) == v)
    print(f"  {label:<46} exact {e:>3}/{s:<3} = {100*e/s:>5.1f} %   unscoreable {u}")
    if fn is p547: base = 100*e/s
    else: lift = 100*e/s - base
print(f"\n  LIFT from the title term: {lift:+.1f} points      (sealed clause 1 bar: >= +10.0)")

# clause 2: after the title term, is WHITESPACE the largest remaining residual class?
CANON = {"MIT License", "The MIT License (MIT)", "The MIT License", "MIT LICENSE", ""}
causes = Counter(); titles = Counter()
for rel, blob in pop.items():
    v = p551(blob)
    if v is None or len(blob) == v: continue
    txt, fl, holder = parts(blob)
    d = len(blob) - v
    bytechar = len(holder.encode()) - len(holder)
    ncopy = len(re.findall(r"Copyright \(c\)", txt, re.I))
    if bytechar and abs(d) == abs(bytechar): c = "byte/character difference in the holder"
    elif ncopy > 1:                          c = "a SECOND copyright line"
    elif "  " in txt.replace("\n", " ").strip(): c = "double spaces / reflowed whitespace"
    elif "\\\"" in txt or "\\n" in txt:      c = "literal backslash escapes in the body"
    elif not re.search(r'THE SOFTWARE IS PROVIDED "AS IS"', txt, re.I):
        c = "a MODIFIED template (warranty clause altered)"
    elif fl not in CANON:                    c = "a title the term still mis-measures"
    else:                                    c = "unexplained residual"
    causes[c] += 1
    if fl not in CANON: titles[fl[:48]] += 1
tot = sum(causes.values())
print(f"\n=== residual after the title term: {tot} of {len(pop)} distinct bodies ===")
for c, n in causes.most_common():
    print(f"  {n:>3}  ({100*n/tot:>5.1f} %)  {c}")
top = causes.most_common(1)[0][0] if causes else None
print(f"\n  largest remaining class = {top!r}   (sealed clause 2: whitespace)")
print(f"\n  the non-canonical titles actually present ({len(titles)} distinct spellings):")
for t, n in titles.most_common(12):
    print(f"    {n:>3}  {t!r}")
json.dump({"population_distinct": len(pop), "population_all": len(bodies),
           "p547_rate": round(base, 1), "p551_rate": round(base + lift, 1),
           "lift": round(lift, 1), "residual_total": tot,
           "residual_causes": dict(causes), "largest_remaining": top,
           "noncanonical_titles": dict(titles)},
          open(os.path.join(HERE, "screen4.json"), "w"), indent=1, sort_keys=True)
