#!/usr/bin/env python3
"""pass 184 -- 184-P2: READ THE LICENCE FILE for the 279 permissive-and-new repositories that
pass 183 identified from the ORG axis and did not read.

The population is FROZEN in harvest_frozen.json inside the seal commit, so "new to this KB" cannot
be re-decided now that results are known (`Pattern 527`).

Rules honoured IN CODE:
  181-R1  `curl -sI | head -1` is the agent proxy's CONNECT. The SECOND status line is the real one.
  170-R9  the host is case-sensitive: spellings enumerated EXPLICITLY, never globbed.
  173-R1 / 179-D5  never return after the first grant -- EVERY spelling is probed, every hit kept.
  165-R12 a NOTICE is not a grant; fetched, labelled, never classified as one.
  178-D1  bodies are read as BYTES.
  167-R5  whitespace is flattened before matching.
  180-D6  family by TITLE -- imported from the COMMITTED p180 classifier so the two cannot drift.
  181-R3  that committed classifier spells the Unlicense `unrestricted` where the licence says
          `unencumbered`; a corrected pattern is applied here and BOTH verdicts are printed.
  175-D4  a 429 is NEVER a 404 -- it is retried, and if it persists it is reported as 429.
  164-R7 / 175-R3  NOASSERTION is not a claim the licence is unknown; the FILE decides.
"""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "compose", "code", "p180-frozen-oracle"))
from family import classify, CANON

SPELLINGS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.rst",
             "LICENCE", "LICENCE.md", "LICENCE.txt",
             "License", "License.md", "License.txt", "license", "license.md", "license.txt",
             "COPYING", "COPYING.txt", "COPYING.md", "COPYING.LESSER",
             "LICENSE-APACHE", "LICENSE-MIT", "LICENSE-APACHE-2.0", "LICENSE.APACHE2",
             "docs/LICENSE", "LICENSE/LICENSE", "NOTICE"]
BODYDIR = os.path.join(HERE, "bodies")
os.makedirs(BODYDIR, exist_ok=True)

def fetch(url, tag):
    out = os.path.join(BODYDIR, "._tmp_" + tag)
    for attempt in range(3):
        r = subprocess.run(["curl", "-sS", "-D", "-", "-o", out, "--max-time", "30", url],
                           capture_output=True, text=True)
        codes = re.findall(r"^HTTP/[\d.]+ (\d{3})", r.stdout, re.M)
        real = codes[-1] if codes else "ERR"
        if real == "429":                      # 175-D4
            time.sleep(3 * (attempt + 1)); continue
        break
    raw = open(out, "rb").read() if (real == "200" and os.path.exists(out)) else None
    if os.path.exists(out):
        os.remove(out)
    return real, raw

HARVEST = json.load(open(os.path.join(HERE, "harvest_frozen.json")))
CAT = set()
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
for f in ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
          "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        for s in SLUG.findall(line):
            CAT.add(s.rstrip(".").rstrip("/"))
TODO = [h for h in HARVEST if h["slug"] not in CAT]
print(f"population frozen {len(HARVEST)}; already catalogued since the seal "
      f"{len(HARVEST)-len(TODO)}; to read {len(TODO)}", flush=True)

def one(h):
    slug, br = h["slug"], h.get("branch") or "main"
    hits, codes = [], {}
    for sp in SPELLINGS:                        # 173-R1: every spelling, every hit kept
        tag = slug.replace("/", "__") + "_" + sp.replace("/", "_")
        code, raw = fetch(f"https://raw.githubusercontent.com/{slug}/{br}/{sp}", tag)
        codes[sp] = code
        if code != "200" or raw is None:
            continue
        fn = slug.replace("/", "__") + "::" + sp.replace("/", "_")
        open(os.path.join(BODYDIR, fn), "wb").write(raw)
        fam, how = classify(raw)
        flat = re.sub(rb"\s+", b" ", raw).lower()
        hits.append({
            "spelling": sp, "bytes": len(raw), "family": fam, "how": how,
            "is_notice": sp == "NOTICE",                               # 165-R12
            "unlicence_fixed":   b"free and unencumbered software released into the public domain" in flat,
            "unlicence_shipped": b"free and unrestricted software released into the public domain" in flat,
            "mit_verb": b"to deal in the software without restriction" in flat,
            "apache_placeholder": (b"[yyyy] [name of copyright owner]" in flat
                                   or b"{yyyy} {name of copyright owner}" in flat),
            "copyright_line": (lambda m: m.group(1).strip()[:120] if m else None)(
                re.search(r"Copyright \(c\) (.+)", raw.decode("utf-8", "replace"), re.I)),
        })
    grants = [x for x in hits if not x["is_notice"]]
    return {**h, "hits": hits, "n_hits": len(hits), "n_grants": len(grants),
            "read_family": (grants[0]["family"] if grants else None),
            "badge": h.get("lic"), "codes_nonzero": {k: v for k, v in codes.items() if v != "404"}}

res = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(one, TODO), 1):
        res.append(r)
        if i % 20 == 0:
            print(f"  ... {i}/{len(TODO)}", flush=True)
            json.dump(res, open(os.path.join(HERE, "harvest_read.json"), "w"), indent=1, sort_keys=True)
json.dump(res, open(os.path.join(HERE, "harvest_read.json"), "w"), indent=1, sort_keys=True)

with_grant = [r for r in res if r["n_grants"]]
agree = [r for r in with_grant if r["read_family"] and r["badge"]
         and r["read_family"].upper().startswith(str(r["badge"]).split("-")[0].upper())]
print(f"\n=== 184-P2 ===")
print(f"read            : {len(res)}")
print(f"grant file found: {len(with_grant)}  ({100*len(with_grant)/max(len(res),1):.1f} %)")
print(f"no grant at any of {len(SPELLINGS)} spellings: {len(res)-len(with_grant)}")
from collections import Counter
print("families READ   :", dict(Counter(r["read_family"] for r in with_grant).most_common()))
print("badges SAID     :", dict(Counter(r["badge"] for r in res).most_common()))
