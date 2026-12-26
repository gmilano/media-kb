#!/usr/bin/env python3
"""Pass 167 row hygiene. Fence-aware (166-R5 broke on a fixed look-back; this uses the
SEPARATOR row to find a header, which is what actually marks one). Local only."""
import re, sys, os, collections
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md",
       "compose/predictions_pass167.md","compose/predictions_pass167_scored.md"]
root=sys.argv[1] if len(sys.argv)>1 else "."
SEP=re.compile(r'^\|[\s:|-]+\|$')
PLACEHOLDER=re.compile(r'^\|[\s—\-–|]*\|$|por completar|to ?be ?filled|lorem ipsum|tbd', re.I)
HDRWORDS={'nombre','repo','licencia','name','license','licence','description','descripcion',
          'agent','platform','region','notes','bytes','stars','what it does','id','claim','verdict'}
tot=orph=ph=0; details=[]
for f in FILES:
    p=os.path.join(root,f)
    if not os.path.exists(p): continue
    lines=open(p,encoding='utf-8').read().split('\n')
    infence=False; prev_was_sep=set()
    # a header row is the line immediately BEFORE a separator row
    hdr_idx={i-1 for i,l in enumerate(lines) if SEP.match(l.strip())}
    for n,line in enumerate(lines):
        s=line.strip()
        if s.startswith('```'): infence=not infence; continue
        if infence or not s.startswith('|'): continue
        if SEP.match(s): continue
        tot+=1
        cells=[c.strip().strip('*').lower() for c in s.strip('|').split('|')]
        if PLACEHOLDER.match(s):
            ph+=1; details.append((f,n+1,'PLACEHOLDER',s[:70])); continue
        # orphan = a row whose cells are ALL header words but which is NOT a header row
        if n not in hdr_idx and cells and all(c in HDRWORDS for c in cells if c):
            orph+=1; details.append((f,n+1,'ORPHAN-HEADER',s[:70]))
print(f"table rows analysed : {tot}")
print(f"orphan header rows  : {orph}")
print(f"placeholder rows    : {ph}")
for d in details[:20]: print("   ",d)
