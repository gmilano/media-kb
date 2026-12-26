#!/usr/bin/env python3
"""Classify licence files by CONTENT and compare with the manifest declaration.
Rules this KB paid for, applied:
  - whitespace-normalise BEFORE matching: the GitHub template wraps the MIT grant
    verb across the line break at col 76, so a line-wise grep gives a false negative
    on essentially every canonical MIT  (healthcare 3052-R5 / 164 line-matcher defect)
  - "Affero" is NOT an AGPL discriminant: canonical GPL-3.0 contains it 3x and its
    section 13 is titled with it. Use "remote network interaction"  (164-R3)
  - byte count is NOT an identity test  (148-R3)
  - the MIT grant verb ALONE is not identity: the JSON License carries it too  (160-R1)
"""
import json, os, re, collections

def norm(t):
    return re.sub(r'\s+', ' ', t).strip()

def classify(text):
    t = norm(text); tl = t.lower()
    tags = []
    # --- copyleft family, most specific first ---
    if "gnu affero general public license" in tl and "remote network interaction" in tl:
        tags.append("AGPL-3.0")
    elif "remote network interaction" in tl:
        tags.append("AGPL-3.0")
    if "gnu lesser general public license" in tl:
        tags.append("LGPL-3.0" if "version 3" in tl else "LGPL-2.1")
    if "gnu general public license" in tl and "affero" not in tl.split("remote network interaction")[0][:0] or False:
        pass
    if ("gnu general public license" in tl and "remote network interaction" not in tl
            and "lesser general public license" not in tl):
        if "version 3" in tl: tags.append("GPL-3.0")
        elif "version 2" in tl: tags.append("GPL-2.0")
        else: tags.append("GPL")
    if "mozilla public license" in tl:
        tags.append("MPL-2.0" if "version 2.0" in tl else "MPL")
    # --- permissive ---
    if "apache license" in tl and ("version 2.0" in tl or "version 2" in tl):
        tags.append("Apache-2.0")
    if "to deal in the software without restriction" in tl:
        if "used for good, not evil" in tl: tags.append("JSON")      # 160-R1
        else: tags.append("MIT")
    if "redistribution and use in source and binary forms" in tl:
        if "neither the name" in tl: tags.append("BSD-3-Clause")
        elif "endorse or promote" in tl: tags.append("BSD-3-Clause")
        else: tags.append("BSD-2-Clause")
    if "do what the fuck you want" in tl: tags.append("WTFPL")
    if "unlicense" in tl and "public domain" in tl: tags.append("Unlicense")
    if "creative commons" in tl:
        m = re.search(r'cc0|attribution[- ]sharealike|attribution[- ]noncommercial|attribution', tl)
        tags.append("CC0-1.0" if (m and m.group(0)=="cc0") else "CC-BY*")
    if "business source license" in tl or "business source licence" in tl: tags.append("BUSL-1.1")
    if "server side public license" in tl: tags.append("SSPL")
    if "commons clause" in tl: tags.append("Commons-Clause")
    if "elastic license" in tl: tags.append("Elastic")
    if "boost software license" in tl: tags.append("BSL-1.0")
    if "isc license" in tl or ("permission to use, copy, modify, and/or distribute" in tl): tags.append("ISC")
    if "zlib" in tl and "altered source versions" in tl: tags.append("Zlib")
    if "mit license" in tl and "MIT" not in tags and "to deal in the software" not in tl:
        tags.append("MIT-named-only")
    # past-tense / time-scoped grant language (the licence-TIME field)
    past = [p for p in ("was released under","formerly licensed","previously licensed","prior to version",
                        "until version","relicensed","was licensed under","through version",
                        "versions prior to","up to and including version")
            if p in tl]
    return tags, past

SPDX_ALIAS = {
 "mit":"MIT","apache-2.0":"Apache-2.0","apache 2.0":"Apache-2.0","apache2":"Apache-2.0",
 "apache license 2.0":"Apache-2.0","apache-2":"Apache-2.0","asl 2.0":"Apache-2.0",
 "gpl-3.0":"GPL-3.0","gplv3":"GPL-3.0","gpl-3.0-or-later":"GPL-3.0","gpl-3.0+":"GPL-3.0",
 "gpl3":"GPL-3.0","gnu general public license v3.0":"GPL-3.0","gpl-3.0-only":"GPL-3.0",
 "agpl-3.0":"AGPL-3.0","agpl-3.0-or-later":"AGPL-3.0","agplv3":"AGPL-3.0","agpl-3.0-only":"AGPL-3.0",
 "gpl-2.0":"GPL-2.0","gplv2":"GPL-2.0","gpl-2.0-or-later":"GPL-2.0",
 "lgpl-3.0":"LGPL-3.0","lgpl-2.1":"LGPL-2.1","lgpl-3.0-or-later":"LGPL-3.0",
 "bsd-3-clause":"BSD-3-Clause","bsd-2-clause":"BSD-2-Clause","bsd":"BSD-3-Clause",
 "bsd license":"BSD-3-Clause","mpl-2.0":"MPL-2.0","mpl 2.0":"MPL-2.0",
 "isc":"ISC","unlicense":"Unlicense","the unlicense":"Unlicense","cc0-1.0":"CC0-1.0",
 "wtfpl":"WTFPL","bsl-1.0":"BSL-1.0","busl-1.1":"BUSL-1.1","zlib":"Zlib","proprietary":"PROPRIETARY",
}
def spdx_norm(s):
    s = norm(s)
    if s.startswith("FILE:") or s.startswith("FILES:"): return None   # points at a file, declares nothing
    if "License ::" in s:   # classifier shape
        m = re.findall(r'License :: (?:OSI Approved :: )?(.+?)(?:/|$)', s)
        s = m[0] if m else s
    key = s.lower().strip().strip('"')
    if key in SPDX_ALIAS: return SPDX_ALIAS[key]
    for a, v in SPDX_ALIAS.items():
        if key == a or key.replace(" license","") == a: return v
    m = re.match(r'^([a-z0-9.\-+]+)$', key)
    if m: return s.upper() if len(s) <= 12 else s
    return s

decl = json.load(open("declared.json"))
LD = "licences"
files = collections.defaultdict(dict)
for fn in os.listdir(LD):
    slug, _, name = fn.partition("::")
    files[slug.replace("__","/")][name] = os.path.join(LD, fn)

rows, disagree, timescoped = [], [], []
for slug, mans in sorted(decl.items()):
    fl = files.get(slug, {})
    if not fl: continue
    seen_tags, pasts, perfile = set(), [], {}
    for name, path in sorted(fl.items()):
        raw = open(path, "rb").read()
        tags, past = classify(raw.decode("utf-8","replace"))
        perfile[name] = {"tags": tags, "bytes": len(raw), "past": past}
        seen_tags.update(tags)
        if past: pasts.append((name, past))
    mdecl = {k: v for k, v in mans.items()}
    norms = set()
    for k, (txt, shape) in mdecl.items():
        n = spdx_norm(txt)
        if n: norms.add(n)
    rec = {"slug": slug, "manifest": mdecl, "manifest_norm": sorted(norms),
           "files": perfile, "file_tags": sorted(seen_tags)}
    rows.append(rec)
    if pasts: timescoped.append({"slug": slug, "past": pasts, "manifest": mdecl})
    if norms and seen_tags:
        # a disagreement = manifest names a licence that NO licence file supports
        if not (norms & seen_tags):
            rec["why"] = f"manifest {sorted(norms)} vs files {sorted(seen_tags)}"
            disagree.append(rec)

json.dump({"rows": rows, "disagree": disagree, "timescoped": timescoped},
          open("manifest_vs_files.json","w"), indent=1)
print(f"repos compared (manifest + >=1 licence file): {len(rows)}")
print(f"repos with >=2 licence files:                 {sum(1 for r in rows if len(r['files'])>1)}")
print(f"DISAGREEMENTS (manifest vs every licence file): {len(disagree)}")
print(f"repos with PAST-TENSE grant language:           {len(timescoped)}")
