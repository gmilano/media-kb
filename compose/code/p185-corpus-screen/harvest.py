#!/usr/bin/env python3
"""pass 185 harvest -- reads the licence FILE for every candidate row. Never trusts the badge.

`185-D3`, printed (168-R1): the first version of this instrument used
`gh api repos/{slug}/contents/{spelling}` and got **zero** bodies in thirteen minutes. That channel
answers *"GitHub access to this repository is not enabled for this session"* for every repository
not attached to this session -- which is `157-R3`, already on this KB's own unusable-token list and
recorded there for the **thirty-third** time by pass 184. **A rule on the list still cost this pass
thirteen minutes, because the list is prose and the instrument was written from memory.**
The working channel is `raw.githubusercontent.com` over `curl -D -`, reading the **SECOND** status
line (`181-R1`: the first is the agent proxy's CONNECT).

Honours: Pattern 516 (spelling space, generated); 170-R9/48-L3 (case is an axis); 178-D1 (bytes);
167-R5 (flatten before matching); 168-R1 (controls PRINTED); 165-R12 (a NOTICE is not a grant);
185-F2 (the MIT verb inside a large Apache body is a vendored appendix, not the grant).
"""
import json, os, re, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
BODYDIR = os.path.join(HERE, "bodies")
os.makedirs(BODYDIR, exist_ok=True)
STEMS = ["LICENSE", "LICENCE", "License", "Licence", "license", "licence", "COPYING"]
EXTS  = ["", ".md", ".txt"]
SPELL = [s + e for s in STEMS for e in EXTS] + \
        ["LICENSE-MIT", "LICENSE-APACHE", "LICENSE.rst", "COPYING.LESSER", "UNLICENSE", "NOTICE"]

def fetch(url, tag):
    out = os.path.join(BODYDIR, "._tmp_" + tag)
    real = "ERR"
    for attempt in range(3):
        r = subprocess.run(["curl", "-sS", "-D", "-", "-o", out, "--max-time", "30", url],
                           capture_output=True, text=True)
        codes = re.findall(r"^HTTP/[\d.]+ (\d{3})", r.stdout, re.M)
        real = codes[-1] if codes else "ERR"            # 181-R1: the SECOND/last line is the real one
        if real == "429":
            time.sleep(3 * (attempt + 1)); continue
        break
    raw = open(out, "rb").read() if (real == "200" and os.path.exists(out)) else None
    if os.path.exists(out):
        os.remove(out)
    return real, raw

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
          ("CC0-1.0",    b"cc0 1.0 universal")]
def family(blob):
    flat = re.sub(rb"\s+", b" ", blob).lower()
    hits = [n for n, needle in GRANTS if needle in flat]
    if "MIT" in hits and "Apache-2.0" in hits and len(blob) >= 3000:   # 185-F2
        hits = [h for h in hits if h != "MIT"]
    return hits

targets = json.load(open(os.path.join(HERE, "targets.json")))
print("=== CONTROLS (168-R1), printed not asserted ===", flush=True)
c, b = fetch("https://raw.githubusercontent.com/globocom/clappr/master/LICENSE", "ctrl1")
print(f"  known-grant   globocom/clappr@master/LICENSE -> HTTP {c} "
      f"bytes={len(b) if b else None} family={family(b) if b else None}  (must be 200)", flush=True)
c2, b2 = fetch("https://raw.githubusercontent.com/gmilano/no-such-repo-185/main/LICENSE", "ctrl2")
print(f"  invented slug -> HTTP {c2} bytes={len(b2) if b2 else None}  (must NOT be 200)", flush=True)
print(flush=True)

out = []
for t in targets:
    slug, br = t["slug"], t.get("branch") or "main"
    hits, codes = [], {}
    for sp in SPELL:
        code, raw = fetch(f"https://raw.githubusercontent.com/{slug}/{br}/{sp}",
                          slug.replace("/", "__") + "_" + sp)
        codes[sp] = code
        if code != "200" or raw is None or len(raw) < 50:
            continue
        open(os.path.join(BODYDIR, slug.replace("/", "__") + "::" + sp), "wb").write(raw)
        fams = family(raw)
        hits.append({"spelling": sp, "bytes": len(raw), "families": fams,
                     "is_notice": sp == "NOTICE",                      # 165-R12
                     "first_line": next((l for l in raw.decode("utf-8", "replace").splitlines()
                                         if l.strip()), "")[:70]})
    grants = [h for h in hits if not h["is_notice"]]
    rec = dict(t)
    rec["codes_nonzero"] = {k: v for k, v in codes.items() if v != "404"}
    rec["hits"] = hits
    rec["n_grants"] = len(grants)
    rec["read_family"] = (grants[0]["families"][0] if grants and grants[0]["families"]
                          else ("UNKNOWN" if grants else None))
    bdg = t.get("badge")
    fams_all = [f for h in grants for f in h["families"]]
    rec["badge_agrees"] = bool(bdg and (bdg in fams_all or
                                        (bdg.startswith("BSD") and "BSD" in fams_all)))
    print(f"  {slug:<54} badge={str(bdg):<13} read={str(rec['read_family']):<11} "
          f"{(grants[0]['bytes'] if grants else 0):>7} B  "
          f"{(grants[0]['spelling'] if grants else '-'):<13} agrees={rec['badge_agrees']}",
          flush=True)
    out.append(rec)
json.dump(out, open(os.path.join(HERE, "harvest_read.json"), "w"), indent=1, sort_keys=True)
ok = [r for r in out if r["n_grants"]]
print(f"\nread a grant file for {len(ok)} of {len(out)} targets; badge agrees on "
      f"{sum(1 for r in ok if r['badge_agrees'])}/{len(ok)}", flush=True)
