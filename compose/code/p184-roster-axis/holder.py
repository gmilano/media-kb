#!/usr/bin/env python3
"""pass 184 -- 184-P5: can the ORGANISATION fill the holder gap `Pattern 545` proposes it for?

Population: the Apache-2.0 bodies in THIS pass's harvest whose appendix placeholder is unfilled.
For each, probe the repository's OWN attribution files and extract a named legal entity.

165-R12 stands: a NOTICE is NOT a grant. It is read here as ATTRIBUTION, which is what it is for.
181-R1 / 175-D4 / 170-R9 / 178-D1 honoured as in harvest.py.
"""
import json, os, re, subprocess, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
ATTR = ["NOTICE", "NOTICE.txt", "NOTICE.md", "AUTHORS", "AUTHORS.txt", "AUTHORS.md",
        "CONTRIBUTORS", "package.json", "pyproject.toml", "setup.py", "setup.cfg",
        "composer.json", "Cargo.toml", "pom.xml", "build.gradle", "README.md"]
def fetch(url):
    for a in range(3):
        r = subprocess.run(["curl", "-sS", "-D", "-", "--max-time", "25", url],
                           capture_output=True)
        head = r.stdout[:4000].decode("utf-8", "replace")
        codes = re.findall(r"^HTTP/[\d.]+ (\d{3})", head, re.M)
        real = codes[-1] if codes else "ERR"
        if real == "429":
            time.sleep(3 * (a + 1)); continue
        break
    if real != "200":
        return real, None
    body = r.stdout.split(b"\r\n\r\n", 1)
    raw = body[1] if len(body) > 1 else b""
    return real, raw

ENTITY = re.compile(
    r"(?:Copyright(?:\s*\(c\))?\s*(?:\d{4}(?:\s*[-–,]\s*\d{4})*)?\s*,?\s*(?:by\s+)?)"
    r"([A-Z][\w&.,'’\- ]{2,70}?(?:Ltd|Limited|LLC|L\.L\.C\.|Inc|Inc\.|Corp|Corporation|GmbH|AG|SA|S\.A\.|"
    r"SAS|BV|B\.V\.|NV|AB|AS|Oy|Oyj|SpA|S\.p\.A\.|PLC|plc|Pty|KK|K\.K\.|Co\.|Company|Group|"
    r"Foundation|Trust|Union|Broadcasting[\w ]*|Corporation[\w ]*))")
GENERIC = re.compile(r"^(The|All|This|Copyright|Author|Contributors|Name|Owner|Your)\b", re.I)

rows = json.load(open(os.path.join(HERE, "harvest_read.json")))
def isap(r):
    return (r.get("read_family") or "").upper().startswith("APACHE")
POP = [r for r in rows if isap(r)
       and any(h["apache_placeholder"] for h in r["hits"] if not h["is_notice"])]
print(f"population: {len(POP)} Apache-2.0 harvest bodies with an UNFILLED appendix placeholder",
      flush=True)

def one(r):
    slug, br = r["slug"], r.get("branch") or "main"
    found = {}
    for fn in ATTR:
        code, raw = fetch(f"https://raw.githubusercontent.com/{slug}/{br}/{fn}")
        if code != "200" or not raw:
            continue
        txt = raw.decode("utf-8", "replace")
        ents = []
        if fn.endswith(".json"):
            try:
                j = json.loads(txt)
                a = j.get("author")
                if isinstance(a, str) and a.strip(): ents.append(a.strip()[:120])
                elif isinstance(a, dict) and a.get("name"): ents.append(a["name"][:120])
                for k in ("maintainers", "contributors"):
                    v = j.get(k) or []
                    if isinstance(v, list):
                        for it in v[:3]:
                            if isinstance(it, str): ents.append(it[:120])
                            elif isinstance(it, dict) and it.get("name"): ents.append(it["name"][:120])
            except Exception:
                pass
        ents += [m.group(1).strip(" ,.") for m in ENTITY.finditer(txt[:20000])]
        if fn == "pyproject.toml":
            ents += [m.group(1)[:120] for m in re.finditer(r'name\s*=\s*"([^"]{3,80})"\s*$', txt, re.M)
                     if False]      # name is the PACKAGE, never the holder -- deliberately excluded
            ents += [m.group(1)[:120] for m in re.finditer(r'authors?\s*=\s*\[?\s*[{"]?\s*name\s*=\s*"([^"]{3,80})"', txt)]
        ents = [e for e in dict.fromkeys(ents) if e and not GENERIC.match(e) and len(e) > 2]
        if ents:
            found[fn] = ents[:4]
    org = slug.split("/")[0]
    def samey(e):
        a = re.sub(r"[^a-z0-9]", "", e.lower()); b = re.sub(r"[^a-z0-9]", "", org.lower())
        return b and (b in a or a in b)
    allents = [e for v in found.values() for e in v]
    return {"slug": slug, "org": org, "region": r.get("region"), "found": found,
            "n_sources": len(found), "establishable": bool(allents),
            "entities": list(dict.fromkeys(allents))[:6],
            "differs_from_org": bool(allents) and not any(samey(e) for e in allents)}

out = []
with ThreadPoolExecutor(max_workers=10) as ex:
    for i, x in enumerate(ex.map(one, POP), 1):
        out.append(x)
        if i % 10 == 0:
            print(f"  ... {i}/{len(POP)}", flush=True)
json.dump(out, open(os.path.join(HERE, "holder.json"), "w"), indent=1, sort_keys=True)
est = [x for x in out if x["establishable"]]
dif = [x for x in est if x["differs_from_org"]]
print(f"\n=== 184-P5 ===")
print(f"placeholder bodies probed      : {len(out)}")
print(f"holder ESTABLISHABLE from files: {len(est)}  (bar >= 20)")
print(f"  of those, entity DIFFERS from the GitHub org: {len(dif)}  (bar >= 5)")
for x in dif[:14]:
    print(f"    {x['slug']:<42} -> {x['entities'][:2]}")
