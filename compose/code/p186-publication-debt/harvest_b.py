#!/usr/bin/env python3
"""pass 186 harvest -- reads the licence FILE for every candidate repository. Never the badge.

Channel: raw.githubusercontent.com over `curl -D -`, reading the LAST status line
(`181-R1`: the first is the agent proxy's CONNECT). `157-R3` is on the unusable list for the
thirty-fifth time and is NOT used here: `gh api repos/{slug}/contents/...` answers
"GitHub access to this repository is not enabled for this session" for every repo not attached.

Honours: 170-R9/48-L3 (case is an axis, probed not globbed); 178-D1 (bytes, never text);
167-R5 (flatten whitespace before matching); 168-R1 (controls PRINTED); 165-R12 (a NOTICE is not
a grant); 185-F2 (an MIT verb inside a large Apache body is a vendored appendix, not the grant);
Pattern 551 (region is read from the grant file's own copyright holder, never from the query).
"""
import json, os, re, subprocess, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
BODYDIR = os.path.join(HERE, "bodies"); os.makedirs(BODYDIR, exist_ok=True)
# ordered by observed frequency; early exit on the first 200 (170-R9: every one is a real probe)
SPELL = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md", "LICENCE.txt",
         "License", "License.md", "license", "license.md", "COPYING", "COPYING.txt",
         "LICENSE-MIT", "LICENSE-APACHE", "NOTICE"]
GRANTS = [("MIT",        b"to deal in the software without restriction"),
          ("Apache-2.0", b"apache license version 2.0, january 2004"),
          ("BSD",        b"redistributions of source code must retain the above copyright"),
          ("ISC",        b"permission to use, copy, modify, and/or distribute this software"),
          ("Unlicense",  b"free and unencumbered software released into the public domain"),
          ("MPL-2.0",    b"mozilla public license version 2.0"),
          ("GPL-3.0",    b"gnu general public license version 3"),
          ("GPL-2.0",    b"gnu general public license version 2"),
          ("AGPL-3.0",   b"gnu affero general public license"),
          ("LGPL",       b"gnu lesser general public license"),
          ("CC0-1.0",    b"cc0 1.0 universal"),
          ("CC-BY",      b"creative commons attribution")]

def fetch(url, tag):
    out = os.path.join(BODYDIR, "._tmp_" + re.sub(r"[^A-Za-z0-9]", "_", tag))
    real = "ERR"
    for attempt in range(3):
        r = subprocess.run(["curl", "-sS", "-D", "-", "-o", out, "--max-time", "30", url],
                           capture_output=True, text=True)
        codes = re.findall(r"^HTTP/[\d.]+ (\d{3})", r.stdout, re.M)
        real = codes[-1] if codes else "ERR"
        if real == "429":
            time.sleep(3 * (attempt + 1)); continue
        break
    raw = open(out, "rb").read() if (real == "200" and os.path.exists(out)) else None
    if os.path.exists(out):
        os.remove(out)
    return real, raw

def family(blob):
    flat = re.sub(rb"\s+", b" ", blob).lower()
    hits = [n for n, needle in GRANTS if needle in flat]
    if "MIT" in hits and "Apache-2.0" in hits and len(blob) >= 3000:      # 185-F2
        hits = [h for h in hits if h != "MIT"]
    return hits

HOLDER = re.compile(rb"Copyright\s*(?:\(c\)|\xc2\xa9)?\s*[0-9,\-\s]*([^\n\r]{2,120})", re.I)
def holder(blob):
    m = HOLDER.search(blob)
    if not m: return None
    h = m.group(1).decode("utf-8", "replace").strip().strip(".").strip()
    return h or None

print("=== CONTROLS (168-R1), printed not asserted ===", flush=True)
c, b = fetch("https://raw.githubusercontent.com/globocom/clappr/master/LICENSE", "ctrl1")
print(f"  known-grant  globocom/clappr@master/LICENSE -> HTTP {c} bytes={len(b) if b else None} "
      f"family={family(b) if b else None}  (must be 200)", flush=True)
c2, b2 = fetch("https://raw.githubusercontent.com/gmilano/no-such-repo-186/main/LICENSE", "ctrl2")
print(f"  invented slug -> HTTP {c2} bytes={len(b2) if b2 else None}  (must NOT be 200)", flush=True)
c3, b3 = fetch("https://raw.githubusercontent.com/OwnZones/efp/master/licence", "ctrl3")
print(f"  case axis: OwnZones/efp 'licence' lower -> HTTP {c3}  (170-R9: a miss here is DATA)", flush=True)
print(flush=True)

targets = json.load(open(os.path.join(HERE, "targets_b.json")))
def work(t):
    rec = dict(t); rec["hits"] = []; rec["probed"] = 0; rec["codes"] = {}
    for sp in SPELL:
        url = f"https://raw.githubusercontent.com/{t['slug']}/{t['branch']}/{sp}"
        code, blob = fetch(url, f"{t['slug']}::{sp}")
        rec["probed"] += 1
        rec["codes"][sp] = code
        if code == "200" and blob:
            fam = family(blob)
            isnot = sp == "NOTICE"
            rec["hits"].append({"spelling": sp, "bytes": len(blob), "family": fam,
                                "holder": holder(blob), "is_notice": isnot,
                                "mit_verb": b"to deal in the software without restriction" in
                                            re.sub(rb"\s+", b" ", blob).lower()})
            safe = t["slug"].replace("/", "__") + "::" + sp
            with open(os.path.join(BODYDIR, safe), "wb") as fh:
                fh.write(blob)
            if not isnot and fam:
                break          # first real grant file wins; NOTICE never terminates (165-R12)
    return rec

with ThreadPoolExecutor(max_workers=6) as ex:
    out = list(ex.map(work, targets))

json.dump(out, open(os.path.join(HERE, "harvest_read_b.json"), "w"), indent=1, sort_keys=True)
got = [r for r in out if any(h["family"] and not h["is_notice"] for h in r["hits"])]
print(f"=== {len(out)} repositories probed, {sum(r['probed'] for r in out)} HTTP requests ===")
print(f"    grant file READ : {len(got)}")
print(f"    NO grant file   : {len(out)-len(got)}")
dis = [r for r in got if r["badge"] and r["badge"] != "NOASSERTION" and
       r["badge"] not in [h["family"][0] for h in r["hits"] if h["family"] and not h["is_notice"]][:1]]
print(f"    badge vs READ family disagreements: {len(dis)}")
for r in dis:
    fam = [h["family"] for h in r["hits"] if h["family"] and not h["is_notice"]][:1]
    print(f"      {r['slug']:<52} badge={r['badge']:<14} read={fam}")
