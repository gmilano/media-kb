#!/usr/bin/env python3
"""Pass 161 - THE CONDITION COUNT.
160-R1 prescribed: grant verb PLUS the count of conditions between the grant and the
warranty disclaimer. This implements it and reports the five states separately, because
148-R3 forbids the byte count as identity and 157-R? forbids a two-valued verdict."""
import re, sys, json, random, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

# raw.githubusercontent is CASE-SENSITIVE (healthcare 48-L3). Order = descending frequency.
NAMES = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "license", "License",
         "COPYING", "LICENSE-MIT", "MIT-LICENSE", "LICENSE.rst", "licence",
         "LICENCE.md", "LICENSE.MIT", "MIT-LICENSE.txt", "License.md", "COPYING.txt"]

GRANT = "to deal in the software without restriction"
COND_ANCHOR = "subject to the following conditions"
DISC = "the software is provided"
# extra-condition markers, each a documented non-free or restricted clause family
MARKERS = {
    "JSON-License(Good-not-Evil)": r"used for good,? not evil",
    "Commons-Clause":             r"commons clause",
    "non-commercial":             r"non-?commercial|noncommercial",
    "no-military":                r"military|weapon",
    "field-of-use":               r"shall not be used (?:to|for|by)",
    "attribution-extra":          r"must display|shall display|prominently",
}

def norm(t):
    return re.sub(r"\s+", " ", t).strip()

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "kb-licence-census/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return -1, str(e)[:60]

def gate(raw):
    """Return the verdict dict. Five states, never two."""
    n = norm(raw).lower()
    has_grant = GRANT in n
    res = {"bytes": len(raw.encode()), "grant_verb": has_grant,
           "conditions": None, "markers": [], "state": None}
    for label, pat in MARKERS.items():
        if re.search(pat, n):
            res["markers"].append(label)
    ai = n.find(COND_ANCHOR)
    di = n.find(DISC)
    if ai != -1 and di != -1 and di > ai:
        span = n[ai + len(COND_ANCHOR): di]
        span = span.lstrip(" :;,")
        sents = [s for s in re.split(r"\.\s", span) if len(s.strip()) > 12]
        res["conditions"] = len(sents)
    if not has_grant:
        res["state"] = "NOT_MIT_GRANT"
    elif res["conditions"] is None:
        res["state"] = "GRANT_NO_ANCHOR"
    elif res["conditions"] == 1 and not res["markers"]:
        res["state"] = "CANONICAL_MIT"
    elif res["conditions"] == 1 and res["markers"]:
        res["state"] = "MARKER_ONLY"          # marker but one condition -> read by hand
    else:
        res["state"] = "EXTRA_CONDITION"      # the WWBN/AVideo class
    return res

def probe(slug):
    owner, repo = slug.split("/", 1)
    out = {"repo": slug, "licence_file": None, "http": None}
    for nm in NAMES:
        code, body = fetch(f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{nm}")
        if code == 200 and body.strip():
            out["licence_file"] = nm
            out["http"] = 200
            out.update(gate(body))
            out["raw"] = body
            return out
        if code == -1:
            out["http"] = "ERR"
    if out["http"] is None:
        out["http"] = 404
    out["state"] = "NO_LICENCE_FILE_FOUND"
    return out

if __name__ == "__main__":
    pop = json.load(open(sys.argv[1]))
    n = int(sys.argv[2]); seed = int(sys.argv[3]); outf = sys.argv[4]
    keys = sorted(pop.keys())
    random.seed(seed)                      # fixed seed => reproducible sample
    sample = random.sample(keys, min(n, len(keys)))
    with ThreadPoolExecutor(max_workers=12) as ex:
        results = list(ex.map(probe, sample))
    for r in results:
        r["stars_published"] = pop[r["repo"]]["stars"]
        r["kb_files"] = pop[r["repo"]]["files"]
    json.dump(results, open(outf, "w"), indent=1)
    from collections import Counter
    c = Counter(r["state"] for r in results)
    print(f"sample n={len(results)}  seed={seed}")
    for k, v in c.most_common():
        print(f"  {k:24s} {v}")
