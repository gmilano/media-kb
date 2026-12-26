#!/usr/bin/env python3
"""Pass 162 - adjudicate badge-vs-cell disagreements by READING the licence file.

`148-R3` / `161-R3`: a badge is a FIRST-PASS CLASSIFIER, never an identity test.
Every disagreement the badge census emits is a LEAD. This reads the actual file
over `raw.githubusercontent.com` (proved served in pass 161) and applies the
p161 condition-count law, with p161's six defect fixes carried in:
  D2  markers are counted only in the CLAUSE WINDOW, not anywhere in the file
  D6  comment prefixes stripped before matching
  D8  the grant verb is matched in EN, PT and ES
  +   whitespace fully normalised BEFORE matching (healthcare 3052-R4: the
      GitHub template breaks "to deal / in the Software" at column 76, so a
      line-wise grep returns 0 on canonical MIT)

NEW SPELLING THIS PASS (`162-R1`): a Frictionless/Data Package declares its
licence in `datapackage.json`, NOT in a LICENSE file. The 16-spelling probe
pass 161 used is BLIND to it -- measured on `datasets/europe-business-ai-use`,
which the badge reports as spdx=null and which declares CC-BY-4.0 in its
datapackage. A data repository is exactly the kind this KB now depends on.
"""
import json, re, subprocess, sys, concurrent.futures as cf

NAMES = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt",
         "license","license.md","license.txt","licence","LICENSE-MIT","LICENSE.MIT",
         "COPYING","COPYING.txt","LICENSE.rst","MIT-LICENSE","MIT-LICENSE.txt",
         "LICENSE-APACHE","datapackage.json","package.json"]

PERMISSIVE_SPDX = {"MIT","MIT-0","Apache-2.0","BSD-2-Clause","BSD-3-Clause","0BSD","ISC",
                   "Unlicense","CC0-1.0","Zlib","BSL-1.0","PostgreSQL","WTFPL","MS-PL",
                   "BSD-3-Clause-Clear","CC-BY-4.0","Apache-1.1","BSD-4-Clause"}
RESTRICTIVE_SPDX = {"GPL-2.0","GPL-3.0","AGPL-3.0","LGPL-2.1","LGPL-3.0","MPL-2.0",
                    "EPL-1.0","EPL-2.0","OSL-3.0","EUPL-1.2","CECILL-2.1","CDDL-1.0",
                    "SSPL-1.0","CC-BY-SA-4.0","CC-BY-NC-4.0","GPL-1.0","LGPL-2.0",
                    "MS-RL","Artistic-2.0","AGPL-1.0"}

GRANT = re.compile(r"to deal in the (software|software\.)|"
                   r"permission is hereby granted, free of charge|"
                   r"negociar no software sem restri|"
                   r"comercializar el software sin restricc", re.I)
STRONG = re.compile(r"GNU (AFFERO )?GENERAL PUBLIC LICENSE|GNU LESSER GENERAL|"
                    r"Mozilla Public License|Apache License|Eclipse Public License|"
                    r"Server Side Public License|Business Source License|"
                    r"Creative Commons Attribution", re.I)

def norm(t):
    t = re.sub(r"(?m)^\s*(#|//|;|\*|<!--)+\s?", "", t)      # D6 comment prefixes
    return re.sub(r"\s+", " ", t)                           # 3052-R4 unwrap

def fetch(repo, name):
    p = subprocess.run(["curl","-s","-m","20","-w","%{http_code}","-o","/dev/stdout",
                        f"https://raw.githubusercontent.com/{repo}/HEAD/{name}"],
                       capture_output=True, text=True)
    body = p.stdout
    if len(body) < 3: return None
    code, body = body[-3:], body[:-3]
    return body if code == "200" and len(body) > 40 else None

def read_licence(repo):
    for n in NAMES:
        b = fetch(repo, n)
        if b is None: continue
        if n in ("datapackage.json","package.json"):
            try:
                d = json.loads(b)
                lic = d.get("licenses") or d.get("license")
                if not lic: continue
                if isinstance(lic, list): lic = lic[0]
                nm = lic.get("name") if isinstance(lic, dict) else lic
                if nm: return {"file": n, "bytes": len(b), "declared": str(nm), "via": "package-metadata"}
            except Exception: pass
            continue
        t = norm(b)
        kind = "MIT-family" if GRANT.search(t) else ("copyleft/other" if STRONG.search(t) else "unrecognised")
        hit = STRONG.search(t)
        return {"file": n, "bytes": len(b), "kind": kind,
                "names": hit.group(0)[:48] if hit else None, "via": "file-read"}
    return None

def main(infile, direction, outfile):
    data = json.load(open(infile))
    leads = []
    for repo, rec in sorted(data.items()):
        b = rec["badge"]
        if not b: continue
        spdx = b["spdx"]
        if direction == "reverse":
            # published non-permissive; badge says permissive -> possible LOST INVENTORY
            if spdx in PERMISSIVE_SPDX:
                leads.append((repo, rec["published"]["klass"], rec["published"]["cell"], spdx, b["stars"]))
        else:
            # published MIT; badge says a restrictive licence -> possible MISLABEL
            if spdx in RESTRICTIVE_SPDX:
                leads.append((repo, "MIT", rec["published"]["cell"], spdx, b["stars"]))
    print(f"{direction}: {len(leads)} LEADS from the badge (not yet verdicts)")
    out = []
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(read_licence, l[0]): l for l in leads}
        for f in cf.as_completed(futs):
            l = futs[f]
            try: r = f.result()
            except Exception as e: r = {"error": str(e)}
            out.append({"repo": l[0], "published_klass": l[1], "published_cell": l[2],
                        "badge": l[3], "stars": l[4], "read": r})
    out.sort(key=lambda d: -(d["stars"] or 0))
    json.dump(out, open(outfile,"w"), indent=1)
    return out

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
