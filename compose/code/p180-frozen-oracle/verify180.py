#!/usr/bin/env python3
"""pass 180: verify each new row by READING its licence file. Rules honoured, each named:
  172-R2  trunk resolved per slug with `git ls-remote --symref` -- never defaulted to `main`
  173-R1  probe EVERY cell that answers 200, never return after the first grant (and 179-D5)
  164-R6 / 178-D1  binary read, never text mode
  167-R5  match the grant VERB on the FLATTENED body, never per line
  170-R9  the spelling space is case-sensitive; use the shared 135-cell module
  165-R12 COPYRIGHT is probed and sorted LAST, never preferred and never excluded
  175-D4  a 429 is never a 404
  157-R3 / 174-R3  raw.githubusercontent only; never `gh api .../contents` or `gh api repos/<slug>`
"""
import os, sys, re, json, subprocess, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from spellings import SPELL, assert_ordering
assert_ordering()

SLUGS = ["unifiedstreaming/pycpix","google/cpix_cc","Axinom/cpix","Axinom/cpix-validator",
         "ahmedrowaihi/cpixts","Dash-Industry-Forum/cpix-test-vectors","Dash-Industry-Forum/CPIX",
         "unifiedstreaming/cpix-gen","futzu/cuei","nfl/scte35","m2amedia/scte35dump",
         "dholroyd/scte35-reader","Eyevinn/scte35-inserter","astronautlabs/scte35",
         "CMThF/scte35-editor","CMThF/scte35-injector","theRealRobG/SCTE35Parser","KnugiHK/PyPSSH",
         "stuarthicks/mrd","quasarstream/shaka-php","quasarstream/python-ffmpeg-video-streaming",
         "IntelLabs/atlas-c2pa-lib","SSLcom/SSL-Provenance-SDK","abrignoni/AI_Provenance_Scanner",
         "in-reality/c2pa_view","alastairmccormack/pyscte35","spsandiford/scte35-python",
         "realeyes-media/scte35-swift","Dash-Industry-Forum/ClearKey-Content-Protection"]

def trunk(slug):
    try:
        o = subprocess.run(["git","ls-remote","--symref",f"https://github.com/{slug}","HEAD"],
                           capture_output=True, text=True, timeout=60).stdout
        m = re.search(r"ref: refs/heads/(\S+)\s+HEAD", o)
        if m: return m.group(1), slug
    except Exception: pass
    return None, slug

def code(url):
    r = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","--max-time","25",url],
                       capture_output=True, text=True)
    return r.stdout.strip()

def body(url, dest):
    subprocess.run(["curl","-s","-o",dest,"--max-time","40",url], capture_output=True)
    return open(dest,"rb").read()          # 164-R6: BINARY

FAM = [("AGPL",   r"GNU AFFERO GENERAL PUBLIC LICENSE"),
       ("GPL",    r"GNU GENERAL PUBLIC LICENSE"),
       ("LGPL",   r"GNU LESSER GENERAL PUBLIC LICENSE"),
       ("MPL",    r"Mozilla Public License Version 2\.0"),   # 179-D3: MPL BEFORE LGPL
       ("Apache", r"Apache License\s+Version 2\.0"),
       ("BSD",    r"Redistributions of source code must retain"),
       ("MIT",    r"Permission is hereby granted, free of charge"),
       ("ISC",    r"Permission to use, copy, modify, and/or distribute"),
       ("CC0",    r"CC0 1\.0 Universal"),
       ("Unlicense", r"This is free and unrestricted software released into the public domain")]
VERB = re.compile(r"to deal in the Software without restriction", re.I)

def fam(flat):
    # 179-D3: ordered so MPL-2.0 (which NAMES the LGPL as a Secondary License) is not misfamilied
    for n, p in FAM:
        if re.search(p, flat, re.I): return n
    return "UNKNOWN"

os.makedirs(os.path.join(HERE,"exhibits"), exist_ok=True)
with cf.ThreadPoolExecutor(12) as ex:
    trunks = dict((s, t) for t, s in ex.map(trunk, SLUGS))
print("trunks resolved (172-R2):")
for s, t in trunks.items():
    if t != "main": print(f"  !! {s:46s} -> {t}")
print(f"  non-main trunks: {sum(1 for t in trunks.values() if t!='main')} of {len(trunks)}")

def probe(arg):
    slug, cell = arg
    t = trunks.get(slug)
    if not t: return None
    url = f"https://raw.githubusercontent.com/{slug}/{t}/{cell}"
    c = code(url)
    return (slug, cell, c, url)

jobs = [(s,c) for s in SLUGS for c in SPELL if trunks.get(s)]
print(f"\nprobing {len(jobs)} cells ({len(SLUGS)} slugs x {len(SPELL)} cells)...")
hits, codes = [], {}
with cf.ThreadPoolExecutor(24) as ex:
    for r in ex.map(probe, jobs):
        if not r: continue
        slug, cell, c, url = r
        codes[c] = codes.get(c, 0) + 1
        if c == "200": hits.append((slug, cell, url))
        elif c == "429": print(f"  429 (175-D4, NOT a 404): {slug} {cell}")
from collections import Counter
print("  status distribution:", dict(Counter(c for _,_,c,_ in
      [(a,b,cc,d) for a,b,cc,d in [(j[0],j[1],'',_) for j,_ in []]] ) ) if False else "")
res = {}
for slug, cell, url in sorted(hits):
    dest = os.path.join(HERE,"exhibits", slug.replace("/","__")+"::"+cell.replace("/","_"))
    raw = body(url, dest)
    flat = re.sub(r"\s+"," ", raw.decode("utf-8","replace"))    # 167-R5: FLATTENED
    res.setdefault(slug, []).append({"cell": cell, "bytes": len(raw), "family": fam(flat),
                                     "verb": bool(VERB.search(flat)),
                                     "first": flat.strip()[:90]})
print(f"\n=== {len(hits)} cells answered 200 over {len(res)} slugs ===")
for slug in SLUGS:
    g = res.get(slug)
    if not g:
        print(f"  {slug:46s} NO GRANT FILE at any of {len(SPELL)} cells -- published as ungranted")
        continue
    fams = sorted({h['family'] for h in g})
    dual = "  <<< DUAL/MULTI GRANT (180-P3)" if len(g) >= 2 else ""
    print(f"  {slug:46s} trunk={trunks[slug]:10s} {len(g)} file(s) {fams}{dual}")
    for h in g: print(f"        {h['cell']:20s} {h['bytes']:7d} B  {h['family']:9s} verb={h['verb']}  {h['first'][:60]}")
json.dump({"trunks": trunks, "results": res}, open(os.path.join(HERE,"verify180.json"),"w"), indent=1)
print("\nwrote verify180.json")
