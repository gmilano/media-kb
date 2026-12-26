#!/usr/bin/env python3
"""Pass 161 - THE CONDITION COUNT, v2.
v1 defects found by READING its own output (161-P9, 19th pass of that claim):
  D1 the anchor required the PLURAL "conditions"; Commons Clause writes "condition",
     singular, so three Commons-Clause repos fell into GRANT_NO_ANCHOR and would have
     been published as "could not classify" rather than "not open source".
  D2 a MARKER anywhere in the file was treated as a condition. sonic-pi's LICENSE.md is
     375,542 B of VENDORED third-party licences under a canonical MIT head; the markers
     were other projects' terms (158-R3: the first licence file is not identity).
     v2 scores markers ONLY inside the grant->disclaimer span, plus riders explicitly.
  D3 MIT-0 (MIT No Attribution) has the grant verb and NO conditions clause at all,
     because it REMOVES the attribution condition. v1 called that unclassifiable; it is
     a real licence, and more permissive than MIT, not less."""
import re, sys, json, random, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

NAMES = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "license", "License",
         "COPYING", "LICENSE-MIT", "MIT-LICENSE", "LICENSE.rst", "licence",
         "LICENCE.md", "LICENSE.MIT", "MIT-LICENSE.txt", "License.md", "COPYING.txt"]
GRANT = "to deal in the software without restriction"
ANCHOR = re.compile(r"subject to the following conditions?")   # D1: optional plural
DISC = "the software is provided"
MARKERS = {
    "JSON-License(Good-not-Evil)": r"used for good,? not evil",
    "non-commercial":             r"non-?commercial",
    "no-compete/SaaS":            r"directly compete|hosted, managed|software-as-a-service",
    "no-logo-removal":            r"remove, modify, or obscure|obscure any logos",
    "named-party-rider":          r"restricted parties|openai|anthropic",
    "no-trademark-advertising":   r"not be used in advertising",
    "title-retention":            r"title to copyright",
}
# Riders that sit OUTSIDE/BEFORE the grant and still bind
RIDERS = {"Commons-Clause": r"commons clause"}

def norm(t):
    # D6: a comment-prefixed licence ("# MIT License", "// ...", " * ...") defeats plain
    # whitespace normalisation -- "to deal # in the Software" never matches the grant verb.
    # Found by READING VAST-AI-Research/UniRig, which the v3 gate called NOT_MIT_GRANT
    # while its file is a canonical MIT with every line prefixed "# ".
    t = re.sub(r"(?m)^[ \t]*(?:#+|//+|\*+|;+|--)[ \t]?", "", t)
    return re.sub(r"\s+", " ", t).strip()

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "kb-licence-census/2.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return -1, str(e)[:60]

def gate(raw):
    n = norm(raw); nl = n.lower()
    res = {"bytes": len(raw.encode()), "grant_verb": GRANT in nl,
           "conditions": None, "markers": [], "riders": [], "state": None}
    for label, pat in RIDERS.items():
        if re.search(pat, nl): res["riders"].append(label)
    am = ANCHOR.search(nl); di = nl.find(DISC)
    if am and di != -1 and di > am.end():
        span = nl[am.end():di].lstrip(" :;,")
        res["conditions"] = len([s for s in re.split(r"\.\s", span) if len(s.strip()) > 12])
        for label, pat in MARKERS.items():                 # D2: markers scored IN SPAN only
            if re.search(pat, span): res["markers"].append(label)
    if not res["grant_verb"]:
        res["state"] = "NOT_MIT_GRANT"
    elif res["riders"]:
        res["state"] = "RIDER_RESTRICTED"                  # D1: Commons Clause et al
    elif res["conditions"] is None:
        # D3: grant verb, no conditions clause -> MIT-0 family or a restructured text
        res["state"] = "MIT_0_NO_CONDITION" if res["bytes"] < 1100 else "GRANT_NO_ANCHOR"
    elif res["conditions"] == 1 and not res["markers"]:
        res["state"] = "CANONICAL_MIT"
    else:
        res["state"] = "EXTRA_CONDITION"
    return res

def probe(slug):
    owner, repo = slug.split("/", 1)
    out = {"repo": slug, "licence_file": None, "http": None}
    for nm in NAMES:
        code, body = fetch(f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{nm}")
        if code == 200 and body.strip():
            out.update({"licence_file": nm, "http": 200}); out.update(gate(body))
            out["raw"] = body; return out
        if code == -1: out["http"] = "ERR"
    if out["http"] is None: out["http"] = 404
    out["state"] = "NO_LICENCE_FILE_FOUND"; return out

if __name__ == "__main__":
    pop = json.load(open(sys.argv[1]))
    keys = sorted(pop.keys())
    with ThreadPoolExecutor(max_workers=12) as ex:
        results = list(ex.map(probe, keys))
    for r in results:
        r["stars_published"] = pop[r["repo"]]["stars"]
        r["kb_files"] = pop[r["repo"]]["files"]
    json.dump(results, open(sys.argv[2], "w"), indent=1)
    from collections import Counter
    c = Counter(r["state"] for r in results)
    print(f"CENSUS n={len(results)} (full population, not a sample)")
    for k, v in c.most_common(): print(f"  {k:24s} {v}")
