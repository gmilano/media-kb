#!/usr/bin/env python3
"""182-P1: Pattern 517 restricted to the sub-1,500 B band, scored as a RATE on each half
separately, with the trailing-byte term BOTH ways. Zero network — reads committed bodies only.
"""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
rows = json.load(open(os.path.join(HERE, "preseal.json")))

OLD = "The MIT License (MIT)"

def mit_predict(blob: bytes, trailing_term: bool):
    txt = blob.decode("utf-8", "replace")
    first = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    if not m:
        return None                      # unscoreable — SAID, never rounded in
    rest = m.group(1).strip()
    v = 1052 + len(rest.encode()) + 10 * (first.strip() == OLD)
    if trailing_term:
        v -= 1 * (not blob.endswith(b"\n"))
    return v

def score(subset, trailing_term):
    exact = near = off = unscoreable = 0
    deltas = []
    for r in subset:
        with open(os.path.join(ROOT, r["dir"], r["file"]), "rb") as fh:
            blob = fh.read()
        p = mit_predict(blob, trailing_term)
        if p is None:
            unscoreable += 1
            continue
        d = len(blob) - p
        deltas.append((d, r["file"], len(blob)))
        if d == 0:   exact += 1
        elif abs(d) <= 2: near += 1
        else: off += 1
    return exact, near, off, unscoreable, deltas

mit = [r for r in rows if r["mit_verb"]]
band = [r for r in mit if r["bytes"] < 1500]
old  = [r for r in band if "p181" not in r["dir"]]
new  = [r for r in band if "p181" in r["dir"]]

print("=== 182-P1 — Pattern 517 on the sub-1,500 B band, as a RATE, both halves apart ===")
print(f"band population: {len(band)}  (174-180: {len(old)}   181: {len(new)})")
print()
for term in (True, False):
    label = "WITH trailing-byte term" if term else "WITHOUT trailing-byte term"
    print(f"--- {label} ---")
    for name, sub in (("174-180 (older half, THE SEALED BAR)", old),
                      ("181 (fresh half)", new),
                      ("band, both halves", band)):
        e, n, o, u, _ = score(sub, term)
        scoreable = e + n + o
        pct = 100 * e / scoreable if scoreable else 0
        print(f"  {name:38s} exact {e:3d}/{scoreable:3d} = {pct:5.1f} %   within±2 {e+n:3d}   off {o:3d}   unscoreable {u:2d}")
    print()

print("=== the sealed clause, stated plainly ===")
e_old, n_old, o_old, u_old, d_old = score(old, True)
s_old = e_old + n_old + o_old
e_new, n_new, o_new, u_new, _ = score(new, True)
s_new = e_new + n_new + o_new
r_old = 100 * e_old / s_old
r_new = 100 * e_new / s_new
print(f"older half exact rate : {r_old:.1f} %   (bar was >= 85 %)  -> {'MET' if r_old >= 85 else 'NOT MET'}")
print(f"fresh half exact rate : {r_new:.1f} %")
print(f"fresh minus older     : {r_new - r_old:+.1f} points  (bar was >= +8)  -> {'MET' if r_new - r_old >= 8 else 'NOT MET'}")
print()
print("=== worst misses in the band (the screen's residual) ===")
for d, f, b in sorted(d_old, key=lambda t: -abs(t[0]))[:8]:
    print(f"  delta {d:+6d} B   file {b:5d} B   {f[:55]}")
