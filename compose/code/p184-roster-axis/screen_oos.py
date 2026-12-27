#!/usr/bin/env python3
"""pass 184 -- the repaired screen on OUT-OF-SAMPLE bodies: the ones THIS pass fetched.
Neither Pattern 517, 544 nor the titleless term was fitted on these. Zero network.
"""
import os, re, glob
HERE = os.path.dirname(os.path.abspath(__file__))
OLD = "The MIT License (MIT)"
def predict(blob, titleless):
    txt = blob.decode("utf-8", "replace")
    fl = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    if not m: return None
    v = 1052 + len(m.group(1).strip().encode())
    if fl.strip() == OLD: v += 10
    elif titleless and fl.strip().lower().startswith("copyright"): v -= 13
    if not blob.endswith(b"\n"): v -= 1
    return v
bodies = []
for d in ("bodies", "bodies_index"):
    for p in glob.glob(os.path.join(HERE, d, "*::*")):
        if os.path.basename(p).split("::")[1].startswith("NOTICE"): continue
        b = open(p, "rb").read()
        flat = re.sub(rb"\s+", b" ", b).lower()
        if b"to deal in the software without restriction" in flat:
            bodies.append((os.path.basename(p), b))
print(f"out-of-sample MIT bodies fetched by THIS pass: {len(bodies)}")
for name, tl in (("P517/P544 (no titleless term)", False), ("+ TITLELESS term", True)):
    e = s = u = 0
    for fn, b in bodies:
        p = predict(b, tl)
        if p is None: u += 1; continue
        s += 1; e += (len(b) == p)
    print(f"  {name:<32} exact {e:>3}/{s:<3} = {100*e/s:>5.1f} %   unscoreable {u}")
# titleless share, and the per-ORG byte constant
tl_n = sum(1 for _, b in bodies
           if next((l for l in b.decode('utf-8','replace').splitlines() if l.strip()), "")
              .strip().lower().startswith("copyright"))
print(f"  bodies with NO title line: {tl_n}/{len(bodies)} = {100*tl_n/len(bodies):.1f} %")
from collections import defaultdict
org = defaultdict(set)
for fn, b in bodies:
    org[fn.split("__")[0]].add(len(b))
const = {k: v for k, v in org.items() if len(v) == 1 and
         sum(1 for fn, _ in bodies if fn.split("__")[0] == k) > 1}
multi = {k: len([1 for fn, _ in bodies if fn.split('__')[0] == k]) for k in org
         if len([1 for fn, _ in bodies if fn.split('__')[0] == k]) > 1}
print(f"  organisations with >1 MIT body: {len(multi)}; of those, byte-CONSTANT across the org: "
      f"{len(const)} = {100*len(const)/max(len(multi),1):.1f} %")
