#!/usr/bin/env python3
"""Pass 163 - the 20-spelling licence sweep + the licence-TIME scan.

One network channel answers both nomination 2 and nomination 3:

  nomination 2 - re-probe every row this KB publishes as UNKNOWN (NOASSERTION /
                 '?' / no licence) at TWENTY filename spellings. Pass 162 made
                 its UNKNOWN-stratum claims under a SIX-spelling probe and
                 nobody re-ran them when the probe grew (162-R6).
  nomination 3 - scan the licence files of every row published as MIT for
                 VERSION- or DATE-SCOPED grant language. 162-R5 found one
                 (blender-mcp: MIT up to v2.3.4, GPL-3.0 from v2.4.0). No field
                 in this KB records WHICH COMMITS a grant covers.

Channel notes measured this pass, not inherited:
  * raw.githubusercontent.com serves at 200 and is CASE-SENSITIVE.
  * `HEAD` works as a ref, so no default branch has to be resolved.
  * `curl -sI` DISCRIMINATES correctly on raw (200/404/404 over a real file,
    an invented file and an invented repo) and is useless on github.com, where
    this session's proxy answers 403 to everything. 158-R2 is HOST-SPECIFIC.
"""
import json, sys, re, time, hashlib, threading, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

# 20 spellings. raw is case-sensitive, so case variants are distinct probes.
SPELLINGS = [
    "LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
    "LICENCE.txt", "license", "license.md", "license.txt", "licence",
    "licence.md", "licence.txt", "COPYING", "COPYING.md", "COPYING.txt",
    "LICENSE-MIT", "MIT-LICENSE", "MIT-LICENSE.txt", "LICENSE.rst", "COPYRIGHT",
]

# Version/date-scoped grant language (nomination 3). Case-insensitive.
TIME_SCOPED = [
    r"up to and including version", r"from version\s", r"\bas of version\b",
    r"prior to version", r"until version", r"starting with version",
    r"\bversions?\s+\d+(\.\d+)*\s+and\s+(earlier|later|above|below)",
    r"relicens", r"\bwas (?:released|licensed) under\b",
    r"\bno longer (?:licensed|released) under\b",
    r"(?:up to|through)\s+(?:and including\s+)?(?:release|commit|tag)\b",
    r"\beffective\s+(?:as of\s+)?\d{1,2}\s+\w+\s+20\d\d",
    r"\bfrom\s+(?:release|tag|commit)\b",
]
TIME_RE = [re.compile(p, re.I) for p in TIME_SCOPED]

UA = "globant-kb-ingest/163 (+https://github.com/gmilano/media-kb)"
lock = threading.Lock()
done = [0]

def get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception:
        return None, b""

def probe(repo):
    """Probe ALL 20 spellings and return EVERY licence file found.

    DEFECT FIX 2, caught by reading the control output: the first version of
    this instrument stopped at the first 200. That reproduces 158-R3 exactly --
    the FIRST licence file taken as identity when a SECOND one is DATED. On the
    control, `ahujasid/blender-mcp` answered `LICENSE` (35,149 B of GPL-3.0) on
    probe 1 and the sweep stopped, so `LICENSE-MIT` -- the time-scoped file that
    is the whole reason nomination 3 exists -- was never fetched. An instrument
    written to find second licence files must not stop at the first.
    """
    out = {"repo": repo, "files": [], "probes": 0, "network_error": False}
    for i, name in enumerate(SPELLINGS):
        code, body = get(f"https://raw.githubusercontent.com/{repo}/HEAD/{name}")
        out["probes"] += 1
        if code is None:
            out["network_error"] = True
            continue
        if code != 200:
            continue
        text = body.decode("utf-8", "replace")
        flat = " ".join(text.split())
        # DEFECT FIX 1: `relicens` is canonical GPL-3.0/AGPL-3.0 section 7
        # boilerplate ("permits relicensing or conveying under this License")
        # and fired on 2 of 2 copyleft controls while every other pattern was
        # clean on all eight canonical texts. Stripped before matching.
        flat_m = re.sub(r"relicensing or conveying", " ", flat, flags=re.I)
        hits = [pat for pat, rx in zip(TIME_SCOPED, TIME_RE) if rx.search(flat_m)]
        out["files"].append({
            "name": name, "spelling_index": i, "bytes": len(body),
            "sha256": hashlib.sha256(body).hexdigest(),
            "time_hits": hits, "head": text[:300],
        })
    with lock:
        done[0] += 1
        if done[0] % 200 == 0:
            print(f"    ... {done[0]} repos probed", file=sys.stderr, flush=True)
    return out

def main():
    pop_file, klass_filter, out_file = sys.argv[1], sys.argv[2], sys.argv[3]
    pop = json.load(open(pop_file))
    if klass_filter == "UNKNOWN":
        repos = sorted(k for k, v in pop.items() if v.get("klass") == "UNKNOWN")
    elif klass_filter == "MIT":
        repos = sorted(pop.keys())
    else:
        raise SystemExit("klass must be UNKNOWN or MIT")
    print(f"  population {klass_filter}: {len(repos)} repos x up to {len(SPELLINGS)} spellings",
          file=sys.stderr)
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=24) as ex:
        res = list(ex.map(probe, repos))
    dt = time.time() - t0
    json.dump(res, open(out_file, "w"), indent=1)
    n_found = sum(1 for r in res if r["files"])
    n_time = sum(1 for r in res if any(f["time_hits"] for f in r["files"]))
    n_multi = sum(1 for r in res if len(r["files"]) > 1)
    n_err = sum(1 for r in res if r["network_error"] and not r["files"])
    print(f"\n  elapsed            : {dt:.1f}s")
    print(f"  licence file FOUND : {n_found} / {len(res)}")
    print(f"  time-scoped hits   : {n_time}")
    print(f"  repos with >1 file : {n_multi}")
    print(f"  network errors     : {n_err}")
    print(f"  total HTTP probes  : {sum(r['probes'] for r in res)}")

if __name__ == "__main__":
    main()
