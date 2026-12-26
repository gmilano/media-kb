#!/usr/bin/env python3
"""
p152 ELEMENT & DEDUP AUDIT.
  152-P4: does any implementation write ALL FIVE mandatory elements of GB 45438 cl. 6.1 a)?
  152-P3: does any implementation CHECK for / remove / refuse a SECOND copy (cl. 6.1 c))?

A matching LINE is not evidence of what code does (Trend 560) -- this screen only SELECTS
candidates; every hit is then read by hand and the reading is what is published.
"""
import os, re, glob, json
HERE=os.path.dirname(os.path.abspath(__file__))
FIVE = ["Label","ContentProducer","ProduceID","ContentPropagator","PropagateID"]
# words that would appear in a single-copy / dedup implementation
DEDUP = [r"\bdedup", r"duplicate", r"already\s*(exists|present|has)", r"\bexisting\b",
         r"remove.{0,20}(existing|previous|old)", r"count.{0,15}(packet|chunk|xmp)",
         r"findAll|find_all|finditer|\.all\(", r"\bonly\s*one\b", r"仅保留|去重|重复|已存在"]
rows=[]
for f in sorted(glob.glob(os.path.join(HERE,"impl","*"))):
    src=open(f,encoding="utf-8",errors="replace").read()
    present=[k for k in FIVE if k in src]
    ded=[p for p in DEDUP if re.search(p,src,re.I)]
    rows.append((os.path.basename(f), len(present), present, len(ded), ded))

print(f"{'file':<28} {'5 elems':<9} {'dedup-signal'}")
print("-"*78)
for name,n,present,dn,ded in rows:
    print(f"{name:<28} {str(n)+'/5':<9} {dn} {('<- READ IT' if dn else '')}")
print()
print("152-P4 -- implementations naming all five elements:")
all5=[r[0] for r in rows if r[1]==5]
print("   ", all5 if all5 else "NONE")
print("152-P3 -- implementations with any dedup signal (candidates only, must be read):")
cands=[(r[0],r[4]) for r in rows if r[3]>0]
for c,p in cands: print(f"    {c}: {p}")
if not cands: print("    NONE")
