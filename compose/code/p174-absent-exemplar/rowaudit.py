#!/usr/bin/env python3
"""pass 174 -- header-as-data and placeholder audit over all eight content files.
173-D3's lesson: a detector keyed to the LINE misclassifies; this one is keyed to the row's CELLS
and skips fenced code blocks, which is what gave pass 173 three false positives."""
import os, re, sys
FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
SEP = re.compile(r"^\|[\s:|-]+\|$")
HDRWORD = re.compile(r"^(nombre|name|repo|repository|licencia|licen[cs]e|desc|description|stars?|"
                     r"★|pushed|url|link|agent|agente|tool|platform|what it is|id|claim|verdict|"
                     r"notes?|type|tier|region|query|probe|result|measure|axis|instrument|pass|"
                     r"trunk|branch|family|scope|path|bytes|forks)$", re.I)
PLACE = re.compile(r"^(—|-{1,3}|–|\.{3}|…|tbd|todo|n/?a|xxx|foo|bar|example|ejemplo|placeholder|\?+)$", re.I)
def cells(l): return [c.strip() for c in l.strip().strip("|").split("|")]
tot=orph=plc=rows=0
for f in FILES:
    p=os.path.join(".",f)
    if not os.path.exists(p): continue
    lines=open(p,encoding="utf-8",errors="replace").read().split("\n")
    fence=False; prev_sep=False; hdr_line=-9
    for i,l in enumerate(lines):
        st=l.strip()
        if st.startswith("```"): fence = not fence; continue
        if fence: continue
        if SEP.match(st): hdr_line=i; continue
        if not st.startswith("|"): continue
        rows+=1
        cs=cells(st)
        if len(cs)<2: continue
        # a row is header-as-DATA only if it is NOT the line just above a separator
        if i+1 < len(lines) and SEP.match(lines[i+1].strip()): continue
        named=[c for c in cs if c]
        if named and all(HDRWORD.match(re.sub(r"[*`_]","",c)) for c in named):
            orph+=1; print(f"  ORPHAN-HEADER {f}:{i+1}  {st[:110]}")
        if named and all(PLACE.match(re.sub(r"[*`_]","",c)) for c in named):
            plc+=1; print(f"  PLACEHOLDER   {f}:{i+1}  {st[:110]}")
print(f"rows analysed            : {rows}")
print(f"header-as-data rows      : {orph}  (must be 0)")
print(f"placeholder-only rows    : {plc}  (must be 0)")
# printed controls (168-R1)
print(f"control +: HDRWORD on 'Licencia' -> {bool(HDRWORD.match('Licencia'))} (must be True)")
print(f"control +: PLACE on '—'          -> {bool(PLACE.match('—'))} (must be True)")
print(f"control -: HDRWORD on 'OpenChatCut' -> {bool(HDRWORD.match('OpenChatCut'))} (must be False)")
sys.exit(1 if (orph or plc) else 0)
