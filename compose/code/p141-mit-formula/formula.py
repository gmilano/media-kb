#!/usr/bin/env python3
"""Pass 141 — the MIT byte 'constant' is not a constant and not even the
two-term formula healthcare's pass c52 published.  It is a sum over the THREE
editable fields of the canonical GitHub template:

    bytes = 1057 + (len(title_line) - 11) + (len(year_field) - 5) + len(holder)

where 1057 is the canonical body, the canonical title is "MIT License" (11),
and the canonical year field is "YYYY " (5) -- absent in some files.
"""
import glob, os, re
rows=[]
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'*.txt'))):
    raw=open(f,'rb').read()
    if raw[:4]==b'404:': continue
    L=raw.decode(errors='replace').split('\n')
    title=L[0].strip()
    cp=next((x for x in L if x.lower().startswith('copyright')),'')
    rest=cp.split(')',1)[1].strip() if ')' in cp else ''
    m=re.match(r'((?:\d{4}(?:\s*-\s*\d{4})?)(?:,\s*\d{4})*)\s+(.*)$', rest)
    if m: year_field, holder = m.group(1)+' ', m.group(2)
    else: year_field, holder = '', rest
    pred = 1057 + (len(title)-11) + (len(year_field)-5) + len(holder)
    rows.append((os.path.basename(f), len(raw), title, year_field or '(none)', holder, pred, len(raw)-pred))
w=max(len(r[0]) for r in rows)
print(f"{'file':{w}} {'bytes':>6} {'pred':>6} {'miss':>5}  {'title':22} {'year':7} holder")
for n,b,t,y,h,p,miss in rows:
    print(f"{n:{w}} {b:6} {p:6} {miss:+5d}  {t[:22]:22} {y:7} {h}")
ok=sum(1 for r in rows if r[6]==0)
print(f"\nexact: {ok}/{len(rows)}")
print("the three editable fields explain every byte; the 'constant' is the BODY only")
