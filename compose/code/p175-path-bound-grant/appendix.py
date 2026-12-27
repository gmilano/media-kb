#!/usr/bin/env python3
"""pass 175, 175-P3/175-P4: WHAT IS a sub-band Apache file? The 123 rows below 11,000 B are SHORTER
than one canonical Apache-2.0 grant (11,357 B), so none can carry a second one. The question the
nomination never asked is what the deficit IS. Hypothesis: 11,357 - 10,174 = 1,183 B is the
`APPENDIX: How to apply the Apache License to your work` block."""
import os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "bodies")
rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(HERE, "fetch_log125.tsv"))]
rows = [r for r in rows if len(r) >= 6 and r[4] != "NONE"]
def body(slug): return open(os.path.join(B, slug.replace("/", "_")), encoding="utf-8", errors="replace").read()
fold = lambda s: re.sub(r"\s+", " ", s)
APPX = re.compile(r"APPENDIX:?\s*How to apply the Apache License", re.I)
GRANT_END = re.compile(r"END OF TERMS AND CONDITIONS", re.I)
SEC9 = re.compile(r"9\.\s*Accepting Warranty or Additional Liability", re.I)
clusters = collections.Counter()
rec = []
for fam, slug, sp, nb, br, got in rows:
    t = body(slug); f = fold(t)
    rec.append({"slug": slug, "bytes": int(nb), "appx": bool(APPX.search(f)),
                "end": bool(GRANT_END.search(f)), "s9": bool(SEC9.search(f)),
                "text": f})
    clusters[int(nb)] += 1
band = [r for r in rec if 10172 <= r["bytes"] <= 10174]
print(f"— 175-P3: the 10,172–10,174 B cluster —")
print(f"  rows in cluster                      : {len(band)}")
print(f"  carry 'END OF TERMS AND CONDITIONS'  : {sum(r['end'] for r in band)}  (the grant is COMPLETE)")
print(f"  carry section 9 (full operative text): {sum(r['s9'] for r in band)}")
print(f"  carry the APPENDIX block             : {sum(r['appx'] for r in band)}  (0 = appendix removed)")
print(f"  canonical 11,357 − 10,174            = {11357-10174} B")
# measure the appendix length from a canonical in-band file fetched by pass 174
print(f"\n— whole sub-band population (123 rows below 11,000 B) —")
sub = [r for r in rec if r["bytes"] < 11000]
print(f"  n                                    : {len(sub)}")
print(f"  grant COMPLETE (END OF TERMS present): {sum(r['end'] for r in sub)}")
print(f"  appendix present                     : {sum(r['appx'] for r in sub)}")
print(f"  grant INCOMPLETE (no END OF TERMS)   : {sum(not r['end'] for r in sub)}")
print(f"\n— 175-P4: the smallest Apache-titled files —")
for r in sorted(sub, key=lambda x: x["bytes"])[:6]:
    print(f"    {r['bytes']:6d} B  {r['slug']:40s} complete={r['end']}  s9={r['s9']}  appendix={r['appx']}")
    if r["bytes"] < 1500:
        print(f"       first 200 chars: {r['text'][:200]}")
