#!/usr/bin/env python3
"""pass 186 -- `186-P2`: re-score the MIT byte screen on the population CLEANED by `Pattern 552`.

Zero network; every body is committed. `148-R3`: the byte formula is a SCREEN, not an oracle.
`178-D1`: bytes, never text. `167-R5`: flatten before matching. `168-R1`: controls PRINTED.
`176-R2`: the instrument must not count this pass's OWN output -- pass 186's bodies live in
p186-publication-debt/bodies and are EXCLUDED from the re-score population, and the exclusion is
printed rather than assumed.
"""
import os, re, json, hashlib
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

GRANT  = b"to deal in the software without restriction"
APACHE = b"apache license version 2.0, january 2004"
def flat(b): return re.sub(rb"\s+", b" ", b).lower()

bodies, own = {}, {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    if not os.path.basename(dp).startswith(("bodies", "exhibits", "nt_bodies")):
        continue
    mine = "p186-publication-debt" in dp
    for fn in fns:
        p = os.path.join(dp, fn)
        if os.path.isfile(p):
            with open(p, "rb") as fh:
                (own if mine else bodies)[os.path.relpath(p, ROOT)] = fh.read()
print(f"=== CONTROLS (168-R1) ===")
print(f"  prior-pass bodies on disk      : {len(bodies)}")
print(f"  THIS pass's own bodies excluded: {len(own)}   (176-R2)")

def pop(src, clean):
    out = {}
    for rel, b in src.items():
        if os.path.basename(rel).split("::")[-1].startswith("NOTICE"):
            continue
        f = flat(b)
        if GRANT not in f:
            continue
        if clean and APACHE in f and len(b) >= 3000:     # Pattern 552
            continue
        out[rel] = b
    return out

def distinct(p):
    u = {}
    for rel, b in p.items():
        u.setdefault((os.path.basename(rel).split("::")[0], hashlib.sha256(b).hexdigest()), rel)
    return {v: p[v] for v in u.values()}

OLD_TITLE = "The MIT License (MIT)"
def predict(blob):
    """Pattern 547: 1052 + len(holder bytes), +10 for the long title, -13 for a titleless body,
    -1 for no trailing newline."""
    txt = blob.decode("utf-8", "replace")
    fl = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    if not m:
        return None, fl, None
    v = 1052 + len(m.group(1).strip().encode())
    if fl.strip() == OLD_TITLE:            v += 10
    elif fl.strip().lower().startswith("copyright"): v -= 13
    if not blob.endswith(b"\n"):           v -= 1
    return v, fl, m.group(1).strip()

def score(p):
    e = s = u = 0; res = []
    for rel, b in p.items():
        pr, fl, h = predict(b)
        if pr is None:
            u += 1; continue
        s += 1
        if len(b) == pr: e += 1
        else: res.append((rel, b, len(b) - pr, fl, h))
    return {"exact": e, "scoreable": s, "unscoreable": u,
            "rate": round(100 * e / s, 1) if s else None}, res

print()
print(f"{'population':<46} {'n':>5} {'scoreable':>10} {'exact':>7} {'rate':>8}")
results = {}
for label, clean in (("grant-verb only (CONTAMINATED, 167-R5)", False),
                     ("Pattern 552 CLEANED", True)):
    for pl, fn in (("all committed", lambda x: x), ("distinct (repo,content)", distinct)):
        p = fn(pop(bodies, clean))
        sc, res = score(p)
        key = f"{label} :: {pl}"
        results[key] = sc
        print(f"{key:<46} {len(p):>5} {sc['scoreable']:>10} {sc['exact']:>7} {sc['rate']:>7.1f} %")
        if clean and pl == "distinct (repo,content)":
            residual = res

a = results["grant-verb only (CONTAMINATED, 167-R5) :: distinct (repo,content)"]["rate"]
b = results["Pattern 552 CLEANED :: distinct (repo,content)"]["rate"]
print()
print(f"  MOVEMENT from cleaning the population, distinct corpus: {a} % -> {b} %  = {b-a:+.1f} points")
a2 = results["grant-verb only (CONTAMINATED, 167-R5) :: all committed"]["rate"]
b2 = results["Pattern 552 CLEANED :: all committed"]["rate"]
print(f"  MOVEMENT, all committed:                                {a2} % -> {b2} %  = {b2-a2:+.1f} points")

# ---------------------------------------------------------------- residual decomposition
print()
print(f"=== residual on the CLEANED distinct population: {len(residual)} bodies ===")
CANON = {"MIT License", "The MIT License (MIT)", "The MIT License", "MIT LICENSE", ""}
causes = Counter(); examples = {}
for rel, b, delta, fl, h in residual:
    txt = b.decode("utf-8", "replace")
    c = None
    if re.search(r"Copyright \(c\)[^\n]*\n[^\n]*Copyright \(c\)", txt): c = "second copyright line"
    elif "  " in txt.split("Permission is hereby")[0]:                  c = "double space before the grant"
    elif re.search(r"\\n|\\t", txt):                                    c = "literal backslash escape"
    elif fl.strip() not in CANON:                                       c = "non-canonical TITLE line"
    elif re.search(r"[ \t]\n", txt):                                    c = "trailing space on a line"
    elif "\r\n" in txt:                                                 c = "CRLF line endings"
    else:                                                               c = "unexplained"
    causes[c] += 1
    examples.setdefault(c, (rel, delta))
for c, n in causes.most_common():
    print(f"  {c:<34} {n:>4}  ({100*n/len(residual):>5.1f} %)  e.g. {examples[c][0].split('/')[-1][:46]} delta={examples[c][1]:+}")

# the sealed clause asks how many DISTINCT LITERAL CAUSES the whitespace class decomposes into
ws = [c for c in causes if c in ("double space before the grant", "trailing space on a line",
                                 "CRLF line endings", "literal backslash escape")]
print()
print(f"  whitespace-class literal causes present: {len(ws)}  -> {ws}   (sealed bar: <= 3)")
json.dump({"results": results, "causes": dict(causes), "whitespace_causes": ws},
          open(os.path.join(HERE, "rescore.json"), "w"), indent=1, sort_keys=True)
