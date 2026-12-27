#!/usr/bin/env python3
"""168-R1: a zero is not a finding until the probe is shown able to hit. Without this control a
wrong trunk and a genuinely closed stem axis look IDENTICAL."""
import os, json, subprocess, random, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
rf = json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/json/refingerprint.json")))
nofile = [r for r in rf if not r.get("hits")]
def trunk_of(r):
    for k in r.get("probe_status", {}):
        p = k.split(":")
        if len(p) >= 3: return p[1]
pop = [(r["slug"], trunk_of(r)) for r in nofile if trunk_of(r)]
random.seed(180); sample = pop[:0] + random.sample(pop, min(60, len(pop)))
V = json.load(open(os.path.join(HERE,"verify180.json")))
sample = [(s, V["trunks"][s]) for s in V["trunks"] if s not in V["results"]] + sample

def code(u):
    return subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","--max-time","25",u],
                          capture_output=True, text=True).stdout.strip()
def ctl(a):
    slug, t = a
    return slug, t, code(f"https://raw.githubusercontent.com/{slug}/{t}/README.md"), \
                   code(f"https://raw.githubusercontent.com/{slug}/{t}/zzqq-must-miss-180")
ok = bad = 0; miss_ok = 0
rows = []
with cf.ThreadPoolExecutor(20) as ex:
    for slug, t, c_readme, c_miss in ex.map(ctl, sample):
        rows.append((slug, t, c_readme, c_miss))
        if c_readme == "200": ok += 1
        else: bad += 1
        if c_miss == "404": miss_ok += 1
print(f"POSITIVE CONTROL  README.md reachable : {ok} of {len(sample)} slug+trunk pairs")
print(f"NEGATIVE CONTROL  must-miss = 404     : {miss_ok} of {len(sample)}")
print(f"slug+trunk pairs where README.md is NOT 200 (probe cannot be trusted for these): {bad}")
for s, t, a, b in rows:
    if a != "200": print(f"    {s:46s} trunk={t:14s} README={a} miss={b}")
json.dump({"positive": ok, "negative_404": miss_ok, "n": len(sample),
           "unreachable": [[s,t,a] for s,t,a,b in rows if a != "200"]},
          open(os.path.join(HERE,"stemcontrol.json"),"w"), indent=1)
