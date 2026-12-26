import json, collections, math
P="compose/code/p168-platform-ownership/"
loc=json.load(open(P+"locations_platform.json")); rows=json.load(open(P+"platform_owner_rows.json"))
owners=[o.strip() for o in open(P+"platform_owners.txt") if o.strip()]
f=str.lower
allf={f(o) for o in owners}; placed=allf&{f(x) for x in loc["placed"]}; unpl=allf-{f(x) for x in loc["placed"]}
org={f(x) for x in loc["type_partition"]["org"]}; user={f(x) for x in loc["type_partition"]["user"]}
missing=sorted((placed|unpl)-org-user)
print("UNTYPED owners (absent from BOTH arms of the partition):", missing)
for m in missing: print("   in placed?", m in placed, " rows:", rows.get(m, [k for k in rows if f(k)==m]))
print()
rmap={f(k):v for k,v in rows.items()}
print("row-count distribution")
print(f"{'rows':>5} {'PLACED':>8} {'UNPLACED':>9}")
cp=collections.Counter(rmap.get(k,0) for k in placed); cu=collections.Counter(rmap.get(k,0) for k in unpl)
for n in sorted(set(cp)|set(cu)):
    print(f"{n:>5} {cp[n]:>8} {cu[n]:>9}")
print(f"\nshare holding EXACTLY one row: PLACED {100*cp[1]/len(placed):.1f} %  UNPLACED {100*cu[1]/len(unpl):.1f} %")
# 2x2 chi-square WITHOUT scipy, on >1 row
a=sum(v for n,v in cp.items() if n>1); b=len(placed)-a
c=sum(v for n,v in cu.items() if n>1); d=len(unpl)-c
N=a+b+c+d; chi=N*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d))
print(f"2x2 on '>1 row': placed {a}/{a+b}, unplaced {c}/{c+d}  chi2={chi:.3f}  (crit 3.841 at p=.05, 1 df)")
print("VERDICT:", "SIGNIFICANT" if chi>3.841 else "NOT SIGNIFICANT — the 4.8-point gap is inside noise")
