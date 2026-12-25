#!/usr/bin/env python3
"""licence_law9 + the pass-145 correction: a grant verb is NECESSARY, NOT SUFFICIENT.

145-R2: a file can contain the ENTIRE unmodified Apache-2.0 text and still not be
Apache-licensed, because an "additional conditions" part rides ABOVE it
(zerone-agents/agent-hub). The grant-verb test (Pattern 412) cannot see that, and
the byte count — which Pattern 412 says to ignore for IDENTITY — is the only cheap
signal that something has been ADDED. So: classify by verb, then gate on
(a) rider language and (b) excess over the canonical template size.
"""
import glob, os, re, sys
from licence_law9 import classify, norm

CANON = {"Apache-2.0": 11357, "MIT": 1057, "AGPL-3.0": 34523, "GPL-3.0": 35149,
         "CC-BY-SA-4.0": 20138, "MPL-2.0": 16726, "BSD-3-Clause": 1500}

RIDER = re.compile(
    r'additional conditions?|Part I\b|commercial licen[cs]e from|'
    r'may not use .{0,60}to provide a hosted service|'
    r'subject to the following conditions:\s*a\.|'
    r'you may not use .{0,40}as a (?:backend |managed )?service|'
    r'Neither part grants any rights on its own', re.I)

def gate(path):
    base = classify(path)
    t = norm(open(path, 'rb').read().decode('utf-8', 'replace'))
    rider = bool(RIDER.search(t))
    v = base["verdict"].split("/")[0]
    canon = CANON.get(v)
    excess = (base["bytes"] - canon) if canon else None
    # MIT varies by holder length (3052-R6); only flag large excess.
    tol = 80 if v == "MIT" else 400
    oversized = bool(canon and excess is not None and excess > tol)
    base.update({"rider_language": rider, "excess_over_canonical": excess,
                 "oversized": oversized,
                 "SAFE_PERMISSIVE": v in ("MIT", "Apache-2.0", "BSD-3-Clause",
                                          "BSD-2-Clause", "ISC", "CC0-1.0")
                                    and not rider and not oversized,
                 "FLAG": "RIDER — NOT the licence its grant verb names" if rider
                         else ("OVERSIZED — read it" if oversized else "")})
    return base

if __name__ == "__main__":
    files = sys.argv[1:] or sorted(glob.glob("corpus/*.txt"))
    seen = set()
    print(f"{'repo':<46} {'file':<22} {'bytes':>6} {'verdict':<14} {'exc':>6} {'safe':<5} FLAG")
    print("-" * 125)
    for f in files:
        base = os.path.basename(f); repo = base.split("__")[0]
        fn = base.split("__", 1)[-1].replace(".txt", "")
        if fn.startswith("master__"):      # branch duplicate
            continue
        r = gate(f)
        key = (repo, r["verdict"], r["bytes"])
        if key in seen:
            continue
        seen.add(key)
        print(f"{repo[:46]:<46} {fn[:22]:<22} {r['bytes']:>6} {r['verdict'][:14]:<14} "
              f"{str(r['excess_over_canonical']):>6} {str(r['SAFE_PERMISSIVE']):<5} {r['FLAG']}")
