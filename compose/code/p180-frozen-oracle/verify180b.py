#!/usr/bin/env python3
"""pass 180, batch 2: the AI-provenance / watermark agent cluster. Same rules as verify180.py."""
import os, sys, re, json, subprocess, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from spellings import SPELL, assert_ordering
assert_ordering()
SLUGS = ["cpeoples/ai-watermark-detector","mikecaronna/comfyui_c2pa_signer","rakib-nyc/nullorigin",
         "juriku/untrace","AryamanSi17/claude-watermark-remover","Metaphysic-ai/c2pa-public-dataset",
         "robertoamoreno/C2PAC","g-greatdevaks/kyvernocon-c2pa","bokelleher/hls-scte35",
         "superkabuki/FFmpeg_with_SuperKabuki_SCTE35_patch","shahradelahi/drm","feedsbrain/drm-tools"]
def trunk(slug):
    try:
        o = subprocess.run(["git","ls-remote","--symref",f"https://github.com/{slug}","HEAD"],
                           capture_output=True, text=True, timeout=60).stdout
        m = re.search(r"ref: refs/heads/(\S+)\s+HEAD", o)
        if m: return m.group(1), slug
    except Exception: pass
    return None, slug
def code(u):
    return subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","--max-time","25",u],
                          capture_output=True, text=True).stdout.strip()
FAM = [("AGPL",r"GNU AFFERO GENERAL PUBLIC LICENSE"),("GPL",r"GNU GENERAL PUBLIC LICENSE"),
       ("LGPL",r"GNU LESSER GENERAL PUBLIC LICENSE"),("MPL",r"Mozilla Public License Version 2\.0"),
       ("Apache",r"Apache License\s+Version 2\.0"),("BSD",r"Redistributions of source code must retain"),
       ("MIT",r"Permission is hereby granted, free of charge"),
       ("ISC",r"Permission to use, copy, modify, and/or distribute"),("CC0",r"CC0 1\.0 Universal"),
       ("CC-BY",r"Creative Commons Attribution"),
       ("Unlicense",r"This is free and unrestricted software released into the public domain")]
VERB = re.compile(r"to deal in the Software without restriction", re.I)
def fam(f):
    for n,p in FAM:
        if re.search(p,f,re.I): return n
    return "UNKNOWN"
with cf.ThreadPoolExecutor(12) as ex:
    trunks = dict((s,t) for t,s in ex.map(trunk, SLUGS))
for s,t in trunks.items():
    if t and t!="main": print(f"  !! non-main trunk (172-R2): {s} -> {t}")
def probe(a):
    s,c = a; t = trunks.get(s)
    if not t: return None
    u = f"https://raw.githubusercontent.com/{s}/{t}/{c}"
    return s,c,code(u),u
jobs=[(s,c) for s in SLUGS for c in SPELL if trunks.get(s)]
print(f"probing {len(jobs)} cells...")
hits=[]
with cf.ThreadPoolExecutor(24) as ex:
    for r in ex.map(probe, jobs):
        if r and r[2]=="200": hits.append((r[0],r[1],r[3]))
        elif r and r[2]=="429": print("  429 (175-D4):",r[0],r[1])
os.makedirs(os.path.join(HERE,"exhibits"),exist_ok=True)
res={}
for s,c,u in sorted(hits):
    d=os.path.join(HERE,"exhibits",s.replace("/","__")+"::"+c.replace("/","_"))
    subprocess.run(["curl","-s","-o",d,"--max-time","40",u],capture_output=True)
    raw=open(d,"rb").read(); flat=re.sub(r"\s+"," ",raw.decode("utf-8","replace"))
    res.setdefault(s,[]).append({"cell":c,"bytes":len(raw),"family":fam(flat),
                                 "verb":bool(VERB.search(flat)),"first":flat.strip()[:95]})
print(f"\n=== {len(hits)} cells answered 200 over {len(res)} slugs ===")
for s in SLUGS:
    g=res.get(s)
    if not g: print(f"  {s:50s} NO GRANT FILE at any of {len(SPELL)} cells -- ungranted"); continue
    dual="  <<< DUAL/MULTI (180-P3)" if len(g)>=2 else ""
    print(f"  {s:50s} trunk={trunks[s]:8s} {sorted({h['family'] for h in g})}{dual}")
    for h in g: print(f"        {h['cell']:18s} {h['bytes']:7d} B  {h['family']:9s} verb={h['verb']}  {h['first'][:58]}")
json.dump({"trunks":trunks,"results":res},open(os.path.join(HERE,"verify180b.json"),"w"),indent=1)
