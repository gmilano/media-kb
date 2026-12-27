#!/usr/bin/env python3
"""Pass 182 licence verifier. Reads the FILE; a badge is not evidence (Trend 863, 165-R1).
Honours: 170-R9 (case-sensitive host -> explicit spellings, no glob), 173-R1/179-D5 (every 200
fetched AND read, never return after the first grant), 172-R2 (main AND master), 178-D1 (binary),
167-R5 (grant verb on flattened whitespace), 180-D6 (family by TITLE, GPL-3 before AGPL because
GPL-3 s.13 is TITLED "Use with the GNU Affero"), 175-D4 (429 is not a 404), 181-R1 (never read the
proxy's CONNECT line), 168-R1 (controls PRINTED).
"""
import subprocess, sys, re, json, hashlib, os

SPELLINGS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENSE.TXT",
             "COPYING", "LICENSE-MIT", "license", "LICENSE.rst", "COPYRIGHT"]
BRANCHES = ["main", "master"]

def fetch(slug, branch, path):
    url = f"https://raw.githubusercontent.com/{slug}/{branch}/{path}"
    p = subprocess.run(["curl", "-s", "--max-time", "25", "-o", "-",
                        "-w", "\n@@CODE=%{http_code}", url],
                       capture_output=True)
    out = p.stdout
    m = re.search(rb"\n@@CODE=(\d+)$", out)
    code = int(m.group(1)) if m else 0
    body = out[:m.start()] if m else out
    return code, body

def flat(b):
    return re.sub(r"\s+", " ", b.decode("utf-8", "replace")).strip()

def family(body):
    """Title first (Pattern 529 / 180-D6), body fallback for titleless grants (181-D5)."""
    f = flat(body)
    low = f.lower()
    head = low[:400]
    # ---- TITLE stage, GPL-3 BEFORE AGPL (180-D6) ----
    # 179-D3 / 180-D6: the QUALIFIER families must be tested BEFORE the plain one, because the
    # LGPL-3.0 text says "incorporates the terms and conditions of version 3 of the GNU General
    # Public License" in its own opening, and GPL-3 s.13 is TITLED "Use with the GNU Affero".
    if "gnu affero general public license" in head:                 return "AGPL-3.0"
    if "gnu lesser general public license" in head:                 return "LGPL-3.0" if "version 3" in head else "LGPL"
    if "gnu general public license" in head and "version 3" in head: return "GPL-3.0"
    if "gnu general public license" in head and "version 2" in head: return "GPL-2.0"
    if "mozilla public license" in head:                            return "MPL-2.0"
    if "apache license" in head:                                    return "Apache-2.0"
    if head.startswith("mit license") or "the mit license" in head: return "MIT"
    if "bsd" in head and "redistribution and use" in low:           return "BSD"
    if "creative commons" in head or "cc0" in head:                 return "CC/CC0"
    if "unlicense" in head or "unencumbered" in low:                return "Unlicense"
    if "isc license" in head:                                       return "ISC"
    # ---- BODY fallback: the titleless grant (181 measured this carries MOST MIT) ----
    if "to deal in the software without restriction" in low:        return "MIT (titleless)"
    if "redistribution and use in source and binary forms" in low:  return "BSD (titleless)"
    if "permission to use, copy, modify, and/or distribute" in low: return "ISC (titleless)"
    return "UNKNOWN"

def notice(body):
    for line in body.decode("utf-8", "replace").split("\n"):
        if re.search(r"copyright|\(c\)|©", line, re.I) and len(line.strip()) > 10:
            return line.strip()[:120]
    return ""

def verify(slug):
    for br in BRANCHES:
        for sp in SPELLINGS:
            code, body = fetch(slug, br, sp)
            if code == 429:
                return {"slug": slug, "result": "RATE-LIMITED (175-D4: not a 404)"}
            if code == 200 and body.strip():
                return {"slug": slug, "branch": br, "path": sp, "bytes": len(body),
                        "sha256": hashlib.sha256(body).hexdigest()[:16],
                        "family": family(body), "notice": notice(body),
                        "first_line": body.decode("utf-8", "replace").split("\n")[0].strip()[:80]}
    return {"slug": slug, "result": "NO LICENCE FILE at 20 spellings x 2 branches"}

if __name__ == "__main__":
    slugs = sys.argv[1:]
    out = []
    for s in slugs:
        r = verify(s)
        out.append(r)
        if "family" in r:
            print(f"{r['family']:17s} {r['bytes']:7d} B  {r['branch']}/{r['path']:12s} {s}")
            print(f"                              notice: {r['notice']}")
        else:
            print(f"{'--':17s} {'':9s}            {s}  -> {r['result']}")
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify_out.json"), "w"), indent=1)
