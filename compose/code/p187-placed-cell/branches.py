#!/usr/bin/env python3
"""pass 187 -- `187-P4`: the byte-screen residual scored against ALL SIX branches INDEPENDENTLY.

`Trend 909`: a residual class named by a classifier whose branches are ordered wrong is not a class.
Pass 186 decomposed the residual with an if/elif CHAIN, so every body was attributed to the FIRST
branch that matched and to no other -- which is why two defensible orderings of the same six branches
moved the largest class by 10 points. Here each branch is a predicate evaluated on EVERY body.

`178-D1` bytes, never text. `148-R3` the formula is a SCREEN, not an oracle. `168-R1` controls
PRINTED. `176-R2` this pass has written no bodies, so nothing of its own is in the population.
Zero network.
"""
import os, re, json, hashlib
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
GRANT  = b"to deal in the software without restriction"
APACHE = b"apache license version 2.0, january 2004"
def flat(b): return re.sub(rb"\s+", b" ", b).lower()

bodies = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    if not os.path.basename(dp).startswith(("bodies", "exhibits", "nt_bodies")): continue
    for fn in fns:
        p = os.path.join(dp, fn)
        if os.path.isfile(p):
            with open(p, "rb") as fh: bodies[os.path.relpath(p, ROOT)] = fh.read()

pop = {}
for rel, b in bodies.items():
    if os.path.basename(rel).split("::")[-1].startswith("NOTICE"): continue
    f = flat(b)
    if GRANT not in f: continue
    if APACHE in f and len(b) >= 3000: continue                 # Pattern 552
    pop[rel] = b
u = {}
for rel, b in pop.items():
    u.setdefault((os.path.basename(rel).split("::")[0], hashlib.sha256(b).hexdigest()), rel)
pop = {v: pop[v] for v in u.values()}

OLD_TITLE = "The MIT License (MIT)"
CANON = {"MIT License", "The MIT License (MIT)", "The MIT License", "MIT LICENSE", ""}
def predict(blob):
    txt = blob.decode("utf-8", "replace")
    fl = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    if not m: return None, fl
    v = 1052 + len(m.group(1).strip().encode())
    if fl.strip() == OLD_TITLE:                       v += 10
    elif fl.strip().lower().startswith("copyright"):  v -= 13
    if not blob.endswith(b"\n"):                      v -= 1
    return v, fl

# ----- the SIX branches, as independent predicates in pass 186's own chain order
def b_second_copyright(txt, fl): return bool(re.search(r"Copyright \(c\)[^\n]*\n[^\n]*Copyright \(c\)", txt))
def b_double_space(txt, fl):     return "  " in txt.split("Permission is hereby")[0]
def b_backslash(txt, fl):        return bool(re.search(r"\\n|\\t", txt))
def b_noncanon_title(txt, fl):   return fl.strip() not in CANON
def b_trailing_space(txt, fl):   return bool(re.search(r"[ \t]\n", txt))
def b_crlf(txt, fl):             return "\r\n" in txt
BRANCHES = [("second copyright line", b_second_copyright),
            ("double space before the grant", b_double_space),
            ("literal backslash escape", b_backslash),
            ("non-canonical TITLE line", b_noncanon_title),
            ("trailing space on a line", b_trailing_space),
            ("CRLF line endings", b_crlf)]

resid, exact, unscore = [], 0, 0
for rel, b in pop.items():
    pr, fl = predict(b)
    if pr is None: unscore += 1; continue
    if len(b) == pr: exact += 1
    else: resid.append((rel, b, len(b) - pr, fl))

chain, indep, memb = Counter(), Counter(), Counter()
rows = []
for rel, b, delta, fl in resid:
    txt = b.decode("utf-8", "replace")
    hits = [name for name, fn in BRANCHES if fn(txt, fl)]
    for h in hits: indep[h] += 1
    memb[len(hits)] += 1
    chain[hits[0] if hits else "unexplained"] += 1
    rows.append({"body": rel, "delta": delta, "first_line": fl[:70], "n_classes": len(hits),
                 "classes": hits})

print("=== CONTROLS (168-R1: printed, never asserted) ===")
print(f"  committed bodies on disk              : {len(bodies)}")
print(f"  population after Pattern 552 + distinct: {len(pop)}")
print(f"  scoreable / exact / residual          : {len(pop)-unscore} / {exact} / {len(resid)}")
print(f"  byte-exact rate                       : {100*exact/(len(pop)-unscore):.1f} %")
print(f"  branch predicate control, CRLF        : a body with \\r\\n -> {sum(1 for r in rows if 'CRLF line endings' in r['classes'])} of {len(resid)}")
print(f"  must-miss control, impossible branch  : {sum(1 for _, b, _, _ in resid if b'ZZZ-NO-SUCH-TOKEN' in b)} (must be 0)")
print()
print(f"=== THE SAME SIX BRANCHES, CHAINED (pass 186) vs INDEPENDENT (this pass) ===")
print(f"{'branch':<34} {'chained (first match)':>22} {'independent':>13} {'inflation':>11}")
for name, _ in BRANCHES:
    c, i = chain.get(name, 0), indep.get(name, 0)
    print(f"{name:<34} {c:>22} {i:>13} {('x%.2f' % (i/c)) if c else 'n/a':>11}")
print(f"{'unexplained (chained)':<34} {chain.get('unexplained', 0):>22} {memb.get(0,0):>13} {'=':>11}")
print()
multi = sum(v for k, v in memb.items() if k >= 2)
print("=== MULTI-CLASS MEMBERSHIP (the sealed clause) ===")
for k in sorted(memb):
    print(f"  bodies matching exactly {k} branch(es) : {memb[k]:>4}  ({100*memb[k]/len(resid):>5.1f} %)")
print(f"  bodies matching >= 2 branches         : {multi}   (sealed bar: >= 30)")
print(f"  bodies matching NO branch (= the true 'unexplained') : {memb.get(0,0)}   (sealed bar: < 30)")
print()
print("  the most common CO-OCCURRENCES:")
for combo, n in Counter(tuple(r["classes"]) for r in rows if r["n_classes"] >= 2).most_common(8):
    print(f"      {n:>3}x  {' + '.join(combo)}")
json.dump({"chained": dict(chain), "independent": dict(indep), "membership": dict(memb),
           "multi_class": multi, "no_branch": memb.get(0, 0), "residual": len(resid),
           "exact": exact, "scoreable": len(pop)-unscore, "population": len(pop),
           "rows": rows}, open(os.path.join(HERE, "branches.json"), "w"), indent=1, sort_keys=True)
