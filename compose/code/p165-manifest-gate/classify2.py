#!/usr/bin/env python3
"""classify v2 — family decided by the EARLIEST licence TITLE in document order.

165-R1 (generalises 164-R3): a licence's body names its SIBLING licence in order to
point the reader at it. Canonical GPL-3.0 (35,149 B) contains "Lesser General Public
License" once, in its closing "How to Apply" instructions; canonical LGPL-3.0 opens by
incorporating "version 3 of the GNU General Public License" by reference; canonical
GPL-3.0 names "Affero" three times with section 13 TITLED with it. Any substring
detector reads the cross-reference as the grant. The grant is the TITLE, not a mention.
"""
import json, os, re, collections

TITLES = [
    ("AGPL-3.0",     r'gnu affero general public license'),
    ("LGPL",         r'gnu lesser general public license'),
    ("GPL",          r'gnu general public license'),
    ("Apache-2.0",   r'apache license'),
    ("MPL-2.0",      r'mozilla public license'),
    ("EUPL-1.2",     r'european union public licence|eupl'),
    ("BUSL-1.1",     r'business source licen[sc]e'),
    ("SSPL",         r'server side public license'),
    ("Elastic",      r'elastic license'),
    ("BSL-1.0",      r'boost software license'),
    ("CC",           r'creative commons'),
    ("ISC",          r'isc license'),
    ("MIT",          r'mit license'),
    ("Unlicense",    r'this is free and unencumbered software released into the public domain'),
    ("WTFPL",        r'do what the fuck you want to public license'),
]

def norm(t): return re.sub(r'\s+',' ',t).strip()

def classify(text):
    t = norm(text); tl = t.lower()
    hits = []
    for fam, pat in TITLES:
        m = re.search(pat, tl)
        if m: hits.append((m.start(), fam))
    hits.sort()
    fam = hits[0][1] if hits else None

    # version refinement, scoped to the head of the document
    head = tl[:4000]
    if fam == "GPL":
        fam = "GPL-3.0" if "version 3" in head else ("GPL-2.0" if "version 2" in head else "GPL")
    elif fam == "LGPL":
        fam = "LGPL-3.0" if "version 3" in head else ("LGPL-2.1" if "version 2.1" in head else "LGPL")
    elif fam == "CC":
        fam = "CC0-1.0" if re.search(r'\bcc0\b', head) else "CC-BY*"

    # corroboration / grant-text arms, independent of the title
    grants = []
    if "to deal in the software without restriction" in tl:
        grants.append("JSON" if "used for good, not evil" in tl else "MIT")   # 160-R1
    if "redistribution and use in source and binary forms" in tl:
        grants.append("BSD-3-Clause" if ("neither the name" in tl or "endorse or promote" in tl) else "BSD-2-Clause")
    if "permission to use, copy, modify, and/or distribute" in tl: grants.append("ISC")
    if "remote network interaction" in tl: grants.append("AGPL-3.0")          # 164-R3
    if "commons clause" in tl: grants.append("Commons-Clause")
    if "altered source versions must be plainly marked" in tl: grants.append("Zlib")

    tags = set(grants)
    if fam:
        # a title with no matching grant text still identifies the family
        if fam == "MIT" and "MIT" not in tags and "JSON" not in tags: tags.add("MIT-named-only")
        elif fam == "ISC" and "ISC" not in tags: tags.add("ISC")
        elif fam not in ("MIT","ISC"): tags.add(fam)
    past = [p for p in ("was released under","formerly licensed","previously licensed","prior to version",
                        "until version","relicensed","was licensed under","through version",
                        "versions prior to","up to and including version") if p in tl]
    return sorted(tags), past, fam

# ---- manifest declaration normaliser v2 ----
ALIAS = {
 "mit":"MIT","mit license":"MIT","the mit license":"MIT","mit licence":"MIT",
 "apache-2.0":"Apache-2.0","apache 2.0":"Apache-2.0","apache2":"Apache-2.0","apache 2":"Apache-2.0",
 "apache license 2.0":"Apache-2.0","apache software license":"Apache-2.0",
 "apache software license 2.0":"Apache-2.0","asl 2.0":"Apache-2.0","apache":"Apache-2.0",
 "gpl-3.0":"GPL-3.0","gplv3":"GPL-3.0","gpl3":"GPL-3.0","gpl v3":"GPL-3.0",
 "gnu general public license v3 (gplv3)":"GPL-3.0","gnu general public license v3":"GPL-3.0",
 "gnu general public license v3 or later (gplv3+)":"GPL-3.0","gnu gpl v3":"GPL-3.0",
 "agpl-3.0":"AGPL-3.0","agplv3":"AGPL-3.0",
 "gnu affero general public license v3":"AGPL-3.0",
 "gnu affero general public license v3 or later (agplv3+)":"AGPL-3.0",
 "gpl-2.0":"GPL-2.0","gplv2":"GPL-2.0","gnu general public license v2 (gplv2)":"GPL-2.0",
 "lgpl-3.0":"LGPL-3.0","lgplv3":"LGPL-3.0","gnu lesser general public license v3 (lgplv3)":"LGPL-3.0",
 "lgpl-2.1":"LGPL-2.1","lgplv2.1":"LGPL-2.1",
 "gnu library or lesser general public license (lgpl)":"LGPL",
 "gnu lesser general public license v3 or later (lgplv3+)":"LGPL-3.0",
 "bsd-3-clause":"BSD-3-Clause","bsd 3-clause":"BSD-3-Clause","bsd":"BSD-3-Clause",
 "bsd license":"BSD-3-Clause","bsd-2-clause":"BSD-2-Clause",
 "mpl-2.0":"MPL-2.0","mpl 2.0":"MPL-2.0","mozilla public license 2.0 (mpl 2.0)":"MPL-2.0",
 "isc":"ISC","isc license (iscl)":"ISC","unlicense":"Unlicense","the unlicense":"Unlicense",
 "the unlicense (unlicense)":"Unlicense","cc0-1.0":"CC0-1.0","cc0 1.0 universal":"CC0-1.0",
 "wtfpl":"WTFPL","bsl-1.0":"BSL-1.0","busl-1.1":"BUSL-1.1","zlib":"Zlib","zlib/libpng license":"Zlib",
 "eupl-1.2":"EUPL-1.2","proprietary":"PROPRIETARY","other/proprietary license":"PROPRIETARY",
}
POINTER = re.compile(r'^(see licen[sc]e in|file:|files:|unlicensed$)', re.I)

def decl_set(s):
    """Return the SET of licences a manifest string declares. A compound
    expression declares ALTERNATIVES; agreement with any one of them is agreement."""
    s = norm(s)
    if POINTER.match(s): return set()            # declares nothing, points at a file
    if "License ::" in s:                        # setuptools classifier shape
        parts = re.findall(r'License :: (?:OSI Approved :: )?([^/]+)', s)
        s = parts[-1] if parts else s
    out = set()
    for tok in re.split(r'\s+(?:or|and|OR|AND)\s+|\s*/\s*|\s*,\s*', s):
        tok = tok.strip().strip('()"').strip()
        if not tok: continue
        k = tok.lower()
        k = re.sub(r'-(only|or-later)$', '', k)
        k = re.sub(r'\+$', '', k)
        out.add(ALIAS.get(k, tok))
    return out

def compatible(dset, ftags):
    """Families agree if any declared alternative matches a file tag. Version-blind
    fallback on the family stem, because -only/-or-later/+ are grant-scope, not family."""
    if dset & set(ftags): return True
    stem = lambda x: re.split(r'[-\s]', x)[0].upper()
    return bool({stem(d) for d in dset} & {stem(f) for f in ftags})

decl = json.load(open("declared.json"))
files = collections.defaultdict(dict)
for fn in os.listdir("licences"):
    slug, _, name = fn.partition("::")
    files[slug.replace("__","/")][name] = os.path.join("licences", fn)

rows, disagree, timescoped = [], [], []
for slug, mans in sorted(decl.items()):
    fl = files.get(slug, {})
    if not fl: continue
    tags, perfile, pasts = set(), {}, []
    for name, path in sorted(fl.items()):
        raw = open(path,"rb").read()
        tg, past, fam = classify(raw.decode("utf-8","replace"))
        perfile[name] = {"tags": tg, "bytes": len(raw), "title_family": fam, "past": past}
        tags.update(tg)
        if past: pasts.append([name, past])
    dset = set()
    for k,(txt,shape) in mans.items(): dset |= decl_set(txt)
    rec = {"slug":slug,"manifest":mans,"declared":sorted(dset),
           "file_tags":sorted(tags),"files":perfile}
    rows.append(rec)
    if pasts: timescoped.append({"slug":slug,"past":pasts,"manifest":mans,"files":perfile})
    if dset and tags and not compatible(dset, tags):
        disagree.append(rec)

json.dump({"rows":rows,"disagree":disagree,"timescoped":timescoped},
          open("manifest_vs_files_v2.json","w"), indent=1)
print(f"repos compared:                 {len(rows)}")
print(f"DISAGREEMENTS after v2:         {len(disagree)}   (naive v1: 172)")
print(f"PAST-TENSE grant language:      {len(timescoped)}")
print()
cnt = collections.Counter((tuple(r['declared']),tuple(r['file_tags'])) for r in disagree)
for (d,f),n in cnt.most_common(40): print(f"  {n:3d}  declared={list(d)}  files={list(f)}")
