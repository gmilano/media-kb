#!/usr/bin/env python3
"""pass 179 -- 179-P5: verify every candidate row by READING its licence file.

Spelling space IMPORTED from compose/code/spellings.py (nomination 3) -- 135 cells, COPYRIGHT last,
extension case symmetric. Trunk by `ls-remote --symref`, never guessed (173-R2 / 172-R2).
Bytes by binary read (164-R6). Grant verb matched on FLATTENED whitespace (167-R5): the GitHub MIT
template breaks `to deal in the Software` across a line, so a per-line grep false-negatives on
genuine MIT (the fleet's 52-P11 / healthcare 3052-R4).
"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")))
from spellings import SPELL, assert_ordering
assert_ordering()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "bodies_new"); os.makedirs(OUT, exist_ok=True)

CAND = ["storytold/filmcraft","storytold/craft-libs","GStreamer/gst-plugins-rs","sdroege/gst-plugin-rs",
        "vbasky/sheathe","Dash-Industry-Forum/livesim2","farshidrezaei/mosaic","gravity-zero/mkvgo",
        "rdkcentral/aamp","serrss/hls-ai-analyzer","pzanella/moq-lab","sev7enITA/AudioEnhancerMAX",
        "aws-samples/packaged-vod-downloader","popostai/popost","dustytools/fotofly",
        "Subtitld/subtitld","velocityzen/Plays","Fazzani/grab","hominluo/omarchy-podcast",
        "ishandutta2007/Awesome-Media-Asset-Management"]
FAM = [("GPL-3/AGPL-3", r"GNU (AFFERO )?GENERAL PUBLIC LICENSE\s*,?\s*Version 3"),
       ("GPL-2", r"GNU GENERAL PUBLIC LICENSE\s*,?\s*Version 2"),
       ("LGPL", r"GNU LESSER GENERAL PUBLIC LICENSE"),
       ("MPL-2.0", r"Mozilla Public License Version 2\.0"),
       ("CC", r"Creative Commons (Legal Code|Attribution|Corporation)"),
       ("Ms-PL", r"Microsoft Public License"),
       ("Apache-2.0", r"Apache License,? Version 2\.0"),
       ("MIT", r"Permission is hereby granted, free of charge"),
       ("BSD", r"Redistribution and use in source and binary forms")]
VERB = re.compile(r"to deal in the Software without restriction|hereby grants|"
                  r"Permission is hereby granted|Redistribution and use", re.I)

def trunk(slug):
    p = subprocess.run(["git","ls-remote","--symref",f"https://github.com/{slug}","HEAD"],
                       capture_output=True,text=True,timeout=60)
    for ln in p.stdout.splitlines():
        if ln.startswith("ref:"): return ln.split()[1].rsplit("/",1)[-1]
    return None

res=[]
for slug in CAND:
    tr=trunk(slug)
    if not tr:
        res.append({"slug":slug,"trunk":None,"status":"ls-remote-REFUSED"}); print(f"  {slug:46s} ls-remote REFUSED"); continue
    hit=None
    for cell in SPELL:
        dest=os.path.join(OUT, slug.replace('/','__')+'.'+cell)
        p=subprocess.run(["curl","-s","--max-time","25","-o",dest,"-w","%{http_code}",
                          f"https://raw.githubusercontent.com/{slug}/{tr}/{cell}"],
                         capture_output=True,text=True,timeout=40)
        code=(p.stdout or "000").strip()[-3:]
        if code=="200" and os.path.getsize(dest)>0: hit=(cell,dest); break
        if os.path.exists(dest): os.remove(dest)
    if not hit:
        res.append({"slug":slug,"trunk":tr,"status":f"NO GRANT FILE at {len(SPELL)} cells"})
        print(f"  {slug:46s} trunk={tr:8s} 🔴 NO GRANT FILE at {len(SPELL)} cells"); continue
    cell,dest=hit; raw=open(dest,'rb').read(); txt=raw.decode('utf-8','replace')
    flat=re.sub(r"\s+"," ",txt)
    fam=next((n for n,rx in FAM if re.search(rx,flat,re.I)),"UNKNOWN/BESPOKE")
    first=next((l.strip() for l in txt.splitlines() if l.strip()),"")
    holder=re.search(r"Copyright\s*(?:\(c\)|©)?\s*[0-9,\- ]*(.{0,60})", flat, re.I)
    res.append({"slug":slug,"trunk":tr,"status":"read","cell":cell,"bytes":len(raw),"family":fam,
                "verb":bool(VERB.search(flat)),"first":first[:70],
                "holder":(holder.group(1).strip() if holder else "")[:50]})
    print(f"  {slug:46s} trunk={tr:8s} {cell:14s} {len(raw):7d} B  {fam:14s} verb={bool(VERB.search(flat))}  {first[:42]}")
json.dump(res,open(os.path.join(HERE,"verify_new.json"),"w"),indent=2)
print(f"\n  read: {sum(1 for r in res if r.get('status')=='read')} of {len(CAND)}")
