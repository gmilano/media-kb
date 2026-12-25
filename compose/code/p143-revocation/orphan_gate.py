#!/usr/bin/env python3
"""Pass 143 quality gate. Pass 142's gate was caught reporting clean on tables it
never examined, so this one PRINTS ITS DENOMINATOR: how many tables and rows it
actually looked at. A gate that cannot say what it inspected has not inspected."""
import re, sys, os
FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md",
         "compose/predictions_pass143.md","compose/predictions_pass143_scored.md"]
# v2. v1 raised 10 findings and ALL TEN were its own defects:
#   (a) 5 x cell-count, from escaped pipes `\|` inside shell snippets in code spans;
#   (b) 5 x placeholder, from the WORD appearing in legitimate prose that DESCRIBES a
#       placeholder defect found in some other source ("its 2026 fields still read
#       `USD XXX million`"). A KB that reports placeholder defects must be allowed to
#       say so without its own gate flagging the sentence.
# v2 therefore (a) strips escaped pipes before splitting and (b) flags a placeholder
# only when a WHOLE CELL is one -- which is what a template row actually looks like.
CELL_PLACEHOLDER = re.compile(r'(?i)^\**\s*(por completar|nombre|repo|repositorio|licencia|licence|license|tbd|lorem(\s+ipsum)?|example|placeholder|xxx+|\.\.\.|\?+)\s*\**$')
tables=rows=issues=0
for f in FILES:
    if not os.path.exists(f): continue
    lines=open(f).read().split("\n")
    infence=False; header=None; tbl_rows=0
    for i,l in enumerate(lines,1):
        if l.strip().startswith("```"):
            infence = not infence; continue
        if infence: continue
        s=l.strip()
        isrow = s.startswith("|") and s.endswith("|") and s.count("|")>=3
        if not isrow:
            if header is not None and tbl_rows==0:
                print(f"🔴 {f}:{i} TABLE WITH HEADER AND NO DATA ROWS"); issues+=1
            header=None; tbl_rows=0; continue
        cells=[c.strip() for c in s.replace("\\|","\x00").strip("|").split("|")]
        cells=[c.replace("\x00","|") for c in cells]
        # separator row
        if all(re.fullmatch(r':?-{2,}:?', c) or c=="" for c in cells):
            continue
        if header is None:
            header=len(cells); tables+=1; tbl_rows=0; continue
        rows+=1; tbl_rows+=1
        if all(c=="" for c in cells):
            print(f"🔴 {f}:{i} EMPTY ROW: {s[:70]}"); issues+=1
        if all(c in ("","—","-","–") for c in cells):
            print(f"🔴 {f}:{i} ALL-DASH PLACEHOLDER ROW: {s[:70]}"); issues+=1
        ph=[c for c in cells if CELL_PLACEHOLDER.match(c)]
        if ph and len(ph)==len(cells):
            print(f"🔴 {f}:{i} TEMPLATE/HEADER ROW AS DATA: {s[:70]}"); issues+=1
        if len(cells)!=header:
            print(f"🔴 {f}:{i} CELL COUNT {len(cells)} vs HEADER {header}: {s[:70]}"); issues+=1
    if header is not None and tbl_rows==0:
        print(f"🔴 {f}:EOF TABLE WITH HEADER AND NO DATA ROWS"); issues+=1
print(f"\nDENOMINATOR (what this gate actually inspected):")
print(f"  files   : {len([f for f in FILES if os.path.exists(f)])}")
print(f"  tables  : {tables}")
print(f"  data rows: {rows}")
print(f"  issues  : {issues}")
sys.exit(1 if issues else 0)
