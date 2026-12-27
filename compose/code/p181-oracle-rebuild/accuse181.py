#!/usr/bin/env python3
"""pass 181 / 181-P1 step 2: the ACCUSATION. Fetch EVERY 200 (179-D5 -- never return after the
first grant) and compare the family read from the FILE with the licence cell this KB PUBLISHES.

172-R3: the census is not an oracle for the prose. The cell is read out of the published table row.
An accusation is a thing to CHECK, so every one is printed with its file, line, cell and bytes.
"""
import os, re, json, subprocess, sys, collections, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "compose/code/p180-frozen-oracle"))
from family import classify, CANON

P  = json.load(open(os.path.join(HERE, "population.json")))
PR = json.load(open(os.path.join(HERE, "probe.json")))
CELLS, HIGH = P["cells"], PR["spellings"]
BD = os.path.join(HERE, "bodies"); os.makedirs(BD, exist_ok=True)

# 176-D2: COPYRIGHT is probed but never PREFERRED. Rank the recovered cells by the committed order.
rank = {c: i for i, c in enumerate(HIGH)}
jobs = []
for slug, cells in PR["hits"].items():
    for c in sorted(cells, key=lambda x: rank[x]):
        jobs.append((slug, PR["trunks"][slug], c))

def fetch(a):
    slug, t, cell = a
    dest = os.path.join(BD, slug.replace("/", "__") + "::" + cell)
    r = subprocess.run(["curl", "-s", "-o", dest, "-w", "%{http_code}", "--max-time", "40",
                        f"https://raw.githubusercontent.com/{slug}/{t}/{cell}"],
                       capture_output=True, text=True)
    if r.stdout.strip() != "200" or not os.path.exists(dest): return slug, cell, None, None, None
    raw = open(dest, "rb").read()
    fam, how = classify(raw)
    return slug, cell, fam, how, len(raw)

read = collections.defaultdict(list)
with cf.ThreadPoolExecutor(16) as ex:
    for slug, cell, fam, how, n in ex.map(fetch, jobs):
        if fam: read[slug].append({"cell": cell, "family": fam, "how": how, "bytes": n})
print(f"bodies fetched and READ: {sum(len(v) for v in read.values())} over {len(read)} slugs")

multi = {s: v for s, v in read.items() if len({x['family'] for x in v}) > 1}
print(f"slugs whose recovered files disagree with EACH OTHER: {len(multi)}")
for s, v in list(multi.items())[:10]:
    print(f"  {s}: " + ", ".join(f"{x['cell']}={x['family']}({x['bytes']} B)" for x in v))

acc, agree, nocell = [], 0, 0
for slug, files in read.items():
    pub = CELLS.get(slug) or []
    if not pub: nocell += 1; continue
    pubfams = set()
    for c in pub: pubfams |= set(c["fams"])
    filefams = {x["family"] for x in files}
    # 164-R7 / 175-R3: a NOASSERTION or empty cell is not a CLAIM, so it cannot be contradicted.
    if not pubfams:
        acc.append({"slug": slug, "kind": "cell makes no claim", "published": pub,
                    "files": files}); continue
    if pubfams & filefams: agree += 1
    else:
        acc.append({"slug": slug, "kind": "DISAGREES", "published": pub, "files": files})

real = [a for a in acc if a["kind"] == "DISAGREES"]
silent = [a for a in acc if a["kind"] != "DISAGREES"]
print(f"\nagreements                      : {agree}")
print(f"cells that make no claim at all  : {len(silent)}  (164-R7: not contradictable)")
print(f"ACCUSATIONS (cell vs file)       : {len(real)}    [181-P1 bar: >= 6]")
for a in real:
    f0 = a["files"][0]
    print(f"\n  🔴 {a['slug']}")
    for c in a["published"]:
        print(f"      published  {c['file']}:{c['line']}  cell={c['cell'][:95]!r} -> {c['fams']}")
    for x in a["files"]:
        print(f"      file       {x['cell']:14s} {x['bytes']:7d} B  = {x['family']}  by {x['how']}")
json.dump({"read": read, "accusations": real, "silent": silent, "agreements": agree,
           "multi": multi}, open(os.path.join(HERE, "accuse181.json"), "w"), indent=1)
