#!/usr/bin/env python3
"""pass 179 -- 179-P6 clause 2: search/repositories re-pointed ONE LEVEL DOWN (Trend 850).
Novelty is decided against the eight content files BEFORE a slug is written (174-R1 / 179-P5),
with the match done as a FIXED string -- 179-D1 is this pass's own regex-captor break.
"""
import json, os, re, subprocess, sys, time
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..","..",".."))
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
CORPUS="\n".join(open(os.path.join(ROOT,f),encoding="utf-8").read() for f in FILES)
print(f"  novelty corpus: {len(CORPUS):,} chars over {len(FILES)} files")

QUERIES=[
 "SCTE-35 ad insertion in:name,description,readme",
 "IMF IMP package media in:name,description",
 "CEA-608 CEA-708 captions in:name,description,readme",
 "XMLTV EPG grabber in:name,description",
 "DASH packager CMAF in:name,description",
 "podcast transcript chapters in:name,description",
 "subtitle burn-in ffmpeg agent in:name,description",
 "C2PA content credentials in:name,description",
 "newsroom CMS headless editorial in:name,description",
 "MAM media asset management in:name,description",
]
def api(q, extra="sort=updated&order=desc&per_page=20"):
    url=f"search/repositories?q={q}&{extra}"
    p=subprocess.run(["gh","api","-X","GET",url.split("?")[0],"-f",f"q={q}",
                      "-f","sort=updated","-f","order=desc","-f","per_page=20"],
                     capture_output=True,text=True,timeout=90)
    if p.returncode!=0: return {"error":p.stderr.strip()[:200]}
    return json.loads(p.stdout)

out={}
for q in QUERIES:
    r=api(q); time.sleep(2)
    if "error" in r: print(f"  {q[:44]:46s} ERROR {r['error'][:60]}"); out[q]={"error":r["error"]}; continue
    tot=r.get("total_count",0); items=r.get("items",[])
    novel=[]
    for it in items:
        slug=it["full_name"]
        if CORPUS.count(slug)==0:                      # FIXED string (179-D1)
            novel.append({"slug":slug,"stars":it["stargazers_count"],
                          "pushed":it["pushed_at"][:10],"spdx":(it.get("license") or {}).get("spdx_id"),
                          "desc":(it.get("description") or "")[:120],
                          "lang":it.get("language")})
    out[q]={"total_count":tot,"returned":len(items),"novel":novel}
    print(f"  {q[:44]:46s} total={tot:6d} returned={len(items):3d} NOVEL={len(novel):3d}")
json.dump(out,open(os.path.join(HERE,"probe_novel.json"),"w"),indent=1)
allnovel={n["slug"]:n for v in out.values() if "novel" in v for n in v["novel"]}
print(f"\n  distinct NOVEL slugs across all probes: {len(allnovel)}")
json.dump(allnovel,open(os.path.join(HERE,"novel_slugs.json"),"w"),indent=1)
