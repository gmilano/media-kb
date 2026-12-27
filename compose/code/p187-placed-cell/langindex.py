#!/usr/bin/env python3
"""pass 187 -- `187-P2`: ask GitHub's OWN organisation index in the REGION'S OWN LANGUAGE.

`Trend 903` forbids an English self-description term as a regional probe; `Trend 917` measured
LATAM's absence from the permissive population THREE times using English or brand spellings.
`Pattern 548` is the index axis -- every candidate exists in it by construction.

Law honoured in code:
  168-R7     place by the GRANT FILE, never by the query that found it
  Trend 901  a `type:org` hit is NOT proof of an indexable repository; an `org:` 422 is not absence
  168-R5     a search/repositories 422 is a statement about INDEXABLE repos, never about existence
  168-R1     controls are PRINTED, not asserted
  181-R1     read the LAST status line of a request, never `| head -1`
  170-R9     case is an axis: probe spellings, never glob
  175-D4     a 429 is never a 404
NETWORK: gh api search/users, gh api search/repositories, raw.githubusercontent.com over curl.
`gh api repos/{slug}` is NOT used -- this session's GitHub scope REFUSES it with HTTP 403 (174-R3).
"""
import json, os, re, subprocess, sys, time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
cat = set()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        cat.update(s.rstrip(".").rstrip("/").lower() for s in SLUG.findall(line))
cat_orgs = {s.split("/")[0] for s in cat}

TERMS = ["laboratório", "inovação", "dados", "produtos digitais", "núcleo de tecnologia",
         "laboratorio de innovación"]

def gh(path, params, tries=4):
    for i in range(tries):
        cmd = ["gh", "api", "-X", "GET", path]
        for k, v in params.items():
            cmd += ["-f", f"{k}={v}"]
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0:
            try: return json.loads(p.stdout), None
            except Exception as e: return None, f"PARSE {e}"
        err = (p.stderr or p.stdout).strip().replace("\n", " ")[:200]
        if "rate limit" in err.lower() or "429" in err:          # 175-D4: a 429 is never a 404
            time.sleep(8 * (i + 1)); continue
        return None, err
    return None, "RATE-LIMITED after retries"

# ------------------------------------------------------------------ 1. the index, in pt/es
found = {}
for t in TERMS:
    d, err = gh("search/users", {"q": f"{t} type:org", "per_page": "100"})
    if err:
        print(f"  [{t}] ERR {err}"); continue
    items = d.get("items", [])
    print(f"  [{t}] total_count={d.get('total_count')} returned={len(items)}")
    for it in items:
        found.setdefault(it["login"], set()).add(t)
print(f"\ndistinct organisations returned by the six terms: {len(found)}")

# ------------------------------------------------------------------ 2. who are they? (one call each)
REGION_HINT = re.compile(r"\b(brasil|brazil|argentina|chile|colombia|m[eé]xico|mexico|per[uú]|uruguay|"
                         r"paraguay|bolivia|ecuador|venezuela|costa rica|panam[aá]|guatemala|"
                         r"rep[uú]blica dominicana|cuba|honduras|nicaragua|el salvador|"
                         r"s[aã]o paulo|rio de janeiro|bogot[aá]|buenos aires|santiago|lima|"
                         r"montevideo|quito|caracas|medell[ií]n|curitiba|recife|fortaleza|"
                         r"belo horizonte|bras[ií]lia|porto alegre|guadalajara|monterrey)\b", re.I)
MEDIA_HINT = re.compile(r"\b(jornal|jornalismo|journalism|noticia|not[ií]cias|news|newsroom|m[ií]dia|"
                        r"media|broadcast|emissora|r[aá]dio|radio|tv|televis|audiovisual|v[ií]deo|"
                        r"video|streaming|podcast|editorial|imprensa|prensa|publishing|redacci[oó]n|"
                        r"reda[cç][aã]o|cinema|filme|film|entretenimento|entertainment|m[uú]sica|music)\b", re.I)
orgs = {}
for login, terms in sorted(found.items()):
    d, err = gh(f"users/{login}", {})
    if err:
        print(f"  users/{login} ERR {err}")
        orgs[login] = {"login": login, "terms": sorted(terms), "err": err}
        continue
    blob = " ".join(str(d.get(k) or "") for k in ("name", "location", "bio", "company", "blog", "twitter_username"))
    orgs[login] = {"login": login, "terms": sorted(terms), "name": d.get("name"),
                   "location": d.get("location"), "bio": d.get("bio"), "blog": d.get("blog"),
                   "public_repos": d.get("public_repos"), "created_at": d.get("created_at"),
                   "new_to_catalogue": login.lower() not in cat_orgs,
                   "latam_hint": bool(REGION_HINT.search(blob)),
                   "media_hint": bool(MEDIA_HINT.search(blob)),
                   "hint_source": blob.strip()[:200]}
json.dump(orgs, open(os.path.join(HERE, "langindex_orgs.json"), "w"), indent=1, sort_keys=True, default=str)

new = [o for o in orgs.values() if o.get("new_to_catalogue")]
latam = [o for o in new if o.get("latam_hint")]
print(f"\n=== CONTROLS (168-R1) ===")
print(f"  catalogued organisations (one tree) : {len(cat_orgs)}")
print(f"  positive control, a known org       : bbc in catalogue = {'bbc' in cat_orgs}")
print(f"  must-miss control                   : nosuchorg--xyz in catalogue = {'nosuchorg--xyz' in cat_orgs}")
print(f"  organisations returned              : {len(orgs)}")
print(f"  NEW to this catalogue               : {len(new)}")
print(f"  with a LATAM signal in their own metadata : {len(latam)}")
print(f"  of those, a MEDIA signal            : {sum(1 for o in latam if o.get('media_hint'))}")
print()
print(f"{'login':<28} {'location':<26} {'repos':>5}  media  terms")
for o in sorted(latam, key=lambda x: -(x.get("public_repos") or 0)):
    print(f"  {o['login']:<26} {str(o.get('location'))[:24]:<26} {str(o.get('public_repos')):>5}  "
          f"{'YES' if o.get('media_hint') else ' - ':<5}  {','.join(o['terms'])[:40]}")
