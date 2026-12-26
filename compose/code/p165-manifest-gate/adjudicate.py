#!/usr/bin/env python3
"""For each manifest-vs-file disagreement, read what THIS KB actually publishes and
decide which side the KB took. An upstream disagreement is only a KB defect if the KB
published the manifest's (wrong) value."""
import json, re, collections, os

d  = json.load(open("manifest_vs_files_v2.json"))
rr = json.load(open("repo_rows.json"))
rows_by_slug = collections.defaultdict(list)
for r in rr["rows"]:
    for s in r["slugs"]:
        rows_by_slug[s.lower()].append(r)

FAM = ["AGPL-3.0","LGPL-3.0","LGPL-2.1","GPL-3.0","GPL-2.0","Apache-2.0","MPL-2.0",
       "BSD-3-Clause","BSD-2-Clause","MIT","ISC","Unlicense","CC0-1.0","CC-BY",
       "BUSL-1.1","Elastic","JSON","EUPL-1.2","Zlib","BSL-1.0","Sleepycat","PolyForm",
       "AAL","WTFPL","Commons-Clause","PROPRIETARY"]
PAT = {f: re.compile(re.escape(f).replace(r'\-', '-'), re.I) for f in FAM}
EXTRA = {"GPL-3.0": re.compile(r'\bGPLv3\b', re.I), "GPL-2.0": re.compile(r'\bGPLv2\b', re.I),
         "AGPL-3.0": re.compile(r'\bAGPLv3\b', re.I), "CC-BY": re.compile(r'CC[- ]BY', re.I),
         "Unlicense": re.compile(r'\bUnlicense\b', re.I)}

def claims(text):
    """Licence families named in a KB row. AGPL/LGPL must win over GPL on substring."""
    found = set()
    for f in FAM:
        if PAT[f].search(text) or (f in EXTRA and EXTRA[f].search(text)): found.add(f)
    if "AGPL-3.0" in found: found.discard("GPL-3.0")
    if "LGPL-3.0" in found: found.discard("GPL-3.0")
    if "LGPL-2.1" in found: found.discard("GPL-2.0")
    return found

report, tally = [], collections.Counter()
for r in d["disagree"]:
    slug = r["slug"]
    dec, ft = set(r["declared"]), set(r["file_tags"])
    kbrows = rows_by_slug.get(slug.lower(), [])
    kbclaim = set()
    for row in kbrows: kbclaim |= claims(row["text"])
    if not kbrows:
        verdict = "NOT PUBLISHED BY THIS KB"
    elif not kbclaim:
        verdict = "KB names no licence for it"
    else:
        agrees_file = bool(kbclaim & ft)
        agrees_man  = bool(kbclaim & dec)
        if agrees_file and not agrees_man:   verdict = "KB = FILE (KB correct)"
        elif agrees_man and not agrees_file: verdict = "KB = MANIFEST (KB DEFECT)"
        elif agrees_file and agrees_man:     verdict = "KB names both"
        else:                                verdict = "KB names a THIRD licence"
    tally[verdict] += 1
    report.append({"slug": slug, "declared": sorted(dec), "files": sorted(ft),
                   "kb_claims": sorted(kbclaim), "kb_rows": len(kbrows), "verdict": verdict})

print("=== ADJUDICATION over all 53 disagreements ===")
for k, v in tally.most_common(): print(f"  {v:3d}  {k}")
print()
for grp in ("KB = MANIFEST (KB DEFECT)","KB names a THIRD licence","KB names both"):
    sel = [x for x in report if x["verdict"] == grp]
    if not sel: continue
    print(f"--- {grp} ({len(sel)}) ---")
    for x in sel:
        print(f"  {x['slug']:48s} KB={x['kb_claims']} file={x['files']} manifest={x['declared']} rows={x['kb_rows']}")
    print()
json.dump(report, open("adjudicated.json","w"), indent=1)
