#!/usr/bin/env python3
"""pass 178 -- nomination 1: READ the population pass 177 called "287".

The 287 has no committed derivation. Re-derived from the artefact the nomination names
(p167-ownership/multi_hits.tsv) as *bytes < 1,500 AND the title line names no licence family*:
272 rows / 271 slugs. Frozen in pop287.json at seal time, BEFORE the first search.

Classifies each file for:
  (a) an EXPLICIT PROHIBITION -- a refusal verb in the file (Pattern 512 step 5: SMPTE's
      "No part of this material may be reproduced ... without the prior written permission").
      176-D3 honoured: "may not" alone is NOT a refusal signal and is excluded.
  (b) the TWO-GRANT SPECIFICATION class (Pattern 512) -- an INDEX rather than a grant: a file
      binding >= 2 distinct licence names or URLs to different artefact classes.
164-R6 honoured: bytes come from stat(), never a text-mode read (178-D1 is this pass's own
reproduction of that rule -- Python universal-newline translation under-reports a CRLF file).
"""
import json, os, re, subprocess, collections, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(HERE, "bodies_272"); os.makedirs(OUT, exist_ok=True)
pop = json.load(open(os.path.join(HERE, "pop287.json")))
print(f"  population (frozen at seal): {len(pop)} rows / {len(set(r[0] for r in pop))} slugs")

recs = json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/json/refingerprint.json")))
trunk = {r["slug"].lower(): r.get("trunk") for r in recs if r.get("trunk")}

# 178-D2 FIX: the first run of this script defaulted an unknown trunk to "main" and so read 143 of
# 272 -- 172-R2 ("a hardcoded default-branch list") reproduced in the instrument written to honour
# the carried rules. Most of this population is NOT in the 780-slug fingerprint, so the default
# fired on 129 rows. Resolve HEAD per slug instead, once, cached (147-R3: no ref is ever guessed).
_TC = os.path.join(HERE, "trunk_cache.json")
_cache = json.load(open(_TC)) if os.path.exists(_TC) else {}
def resolve_trunk(slug):
    k = slug.lower()
    if k in trunk and trunk[k]: return trunk[k]
    if k in _cache: return _cache[k]
    try:
        p = subprocess.run(["git","ls-remote","--symref",f"https://github.com/{slug}","HEAD"],
                           capture_output=True, text=True, timeout=60)
        for ln in p.stdout.splitlines():
            if ln.startswith("ref:"):
                _cache[k] = ln.split()[1].rsplit("/",1)[-1]
                return _cache[k]
    except Exception: pass
    _cache[k] = None
    return None

# (a) refusal verbs. 176-D3: bare "may not" is excluded -- it is a condition, not a refusal.
PROHIBIT = [
    r"All rights reserved\.\s*No part", r"No part of this (material|publication|document)",
    r"without the prior written permission", r"may not be reproduced",
    r"modification of (this|the) document (is )?(not permitted|forbidden|prohibited)",
    r"no (right|licen[cs]e) (is|are) granted", r"shall not be (copied|reproduced|distributed)",
    r"is (strictly )?prohibited", r"not be used for commercial", r"non-?commercial use only",
    r"All Rights Reserved\.?\s*$",
]
LIC_NAME = re.compile(r"(MIT|Apache[- ]2|BSD[- ]?[23]?|GPL[- ]?[23]?|AGPL|LGPL|MPL|Mozilla|"
                      r"Creative Commons|CC[- ]?BY[A-Z-]*|CC0|W3C (Document|Software|Patent)|"
                      r"Community Specification|ISC|Unlicense|Eclipse|EPL|Zlib|Boost|OFL|"
                      r"SIL Open Font)", re.I)
URL = re.compile(r"https?://[^\s)>\]]+")

def fetch(row):
    slug, path, nb, title = row[0], row[1], row[2], row[3]
    tr = resolve_trunk(slug)
    if not tr:
        return {"slug":slug,"path":path,"http":"ls-remote-REFUSED","read":False}
    dest = os.path.join(OUT, slug.replace("/", "__") + "." + path.replace("/", "__"))
    if not (os.path.exists(dest) and os.path.getsize(dest) > 0):
        try:
            p = subprocess.run(["curl","-s","--max-time","40","-o",dest,"-w","%{http_code}",
                                f"https://raw.githubusercontent.com/{slug}/{tr}/{path}"],
                               capture_output=True, text=True, timeout=60)
            code = (p.stdout or "000").strip()[-3:]
        except subprocess.TimeoutExpired:
            code = "124"
        if code != "200":
            if os.path.exists(dest): os.remove(dest)
            return {"slug":slug,"path":path,"http":code,"read":False}
    raw = open(dest, "rb").read()                       # 164-R6: bytes by stat/read-binary
    txt = raw.decode("utf-8","replace")
    flat = re.sub(r"\s+"," ",txt)                       # 167-R5
    proh = [p for p in PROHIBIT if re.search(p, flat, re.I)]
    names = sorted({m.group(0).upper() for m in LIC_NAME.finditer(flat)})
    urls = sorted(set(URL.findall(txt)))
    first = next((l.strip() for l in txt.splitlines() if l.strip()), "")
    index_shape = bool(re.match(r"^#{0,3}\s*(licen[cs]es?|licensing|licen[cs]e information)\s*:?$",
                                first.strip(), re.I))
    return {"slug":slug,"path":path,"http":"200","read":True,"bytes_stat":len(raw),
            "bytes_tsv":int(nb),"first":first[:80],"prohibitions":proh,"lic_names":names,
            "n_urls":len(urls),"urls":urls[:6],"index_shape":index_shape,
            "two_grant":(len(names)>=2 or (index_shape and (len(names)>=1 or len(urls)>=1)))}

res=[]
# resolve trunks serially first so the cache is warm and ls-remote is spent once per slug
for r in pop:
    resolve_trunk(r[0])
json.dump(_cache, open(_TC,"w"), indent=1)
print(f"  trunks resolved: {sum(1 for v in _cache.values() if v)} / {len(_cache)} via ls-remote"
      f"  (+{sum(1 for r in pop if r[0].lower() in trunk)} already in the fingerprint)")
sys.stdout.flush()
with ThreadPoolExecutor(max_workers=12) as ex:
    for i,r in enumerate(ex.map(fetch, pop)):
        res.append(r)
        if (i+1)%60==0: print(f"   ... {i+1}/{len(pop)}"); sys.stdout.flush()

read=[r for r in res if r.get("read")]
proh=[r for r in read if r["prohibitions"]]
two=[r for r in read if r["two_grant"]]
idx=[r for r in read if r["index_shape"]]
mism=[r for r in read if r.get("bytes_stat")!=r.get("bytes_tsv")]
nonhttp = collections.Counter(r.get("http") for r in res if not r.get("read"))
print(f"\n  not read, by cause: {dict(nonhttp)}")
print(f"\n  READ                              : {len(read)} of {len(pop)}")
print(f"  EXPLICIT PROHIBITIONS             : {len(proh)}   (178-P1 clause 2 bar: >= 5)")
print(f"  TWO-GRANT SPECIFICATION class     : {len(two)}   (bar: >= 15)")
print(f"  of which bare-heading INDEX shape : {len(idx)}")
print(f"  byte disagreements vs multi_hits  : {len(mism)}")
print(f"\n  --- PROHIBITIONS ---")
for r in sorted(proh,key=lambda x:-len(x["prohibitions"])):
    print(f"   {r['slug']:46} {r['path']:14} {r['bytes_stat']:5} B  {r['first'][:46]!r}")
    print(f"      {r['prohibitions'][:3]}")
json.dump(res, open(os.path.join(HERE,"read272.json"),"w"), indent=1)
