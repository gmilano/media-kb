#!/usr/bin/env python3
"""pass 187 -- `187-P3`: the next 100 unpublished body-bearing slugs, by star order.

ZERO NETWORK, as sealed: every licence is read from a body already committed to this repository, and
every star / push / description comes from a JSON a prior pass committed. Nothing is fetched.

`178-D1` bytes, never text. `165-R1` a licence family is never decided by a MENTION. `165-R12` a
`NOTICE` is not a grant. `175-R3`/`164-R7` `NOASSERTION` is not a claim the licence is unknown.
`168-R7` the row is placed by the GRANT FILE first (`Pattern 551`) and only then by the ORGANISATION
axis (`Pattern 548`), and the CHANNEL that placed it is printed in the row.
"""
import json, os, re, hashlib, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
pre = json.load(open(os.path.join(HERE, "preseal.json")))
top100 = pre["n3"]["top100"]

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
cat = set()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        cat.update(s.rstrip(".").rstrip("/").lower() for s in SLUG.findall(line))

bodies = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    if not os.path.basename(dp).startswith(("bodies", "exhibits", "nt_bodies")): continue
    for fn in fns:
        p = os.path.join(dp, fn)
        if os.path.isfile(p):
            with open(p, "rb") as fh: bodies[os.path.relpath(p, ROOT)] = fh.read()
def candidates(name):
    if "__" in name:
        o, _, r = name.partition("__"); return [f"{o}/{r}".lower()]
    parts = name.split("_")
    return [f"{'_'.join(parts[:i])}/{'_'.join(parts[i:])}".lower() for i in range(1, len(parts))] if len(parts) >= 2 else []
slug2body = {}
for rel, blob in bodies.items():
    fn = os.path.basename(rel)
    cs = candidates(fn.split("::")[0])
    if not cs: continue
    k = next((c for c in cs if c in cat), cs[0])
    if k not in slug2body or len(blob) > len(bodies[slug2body[k]]):
        slug2body[k] = rel

meta = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    for fn in fns:
        if not fn.endswith(".json"): continue
        try: d = json.load(open(os.path.join(dp, fn), encoding="utf-8", errors="replace"))
        except Exception: continue
        def walk(o):
            if isinstance(o, dict):
                s = o.get("slug")
                if isinstance(s, str) and "/" in s:
                    m = meta.setdefault(s.lower(), {})
                    for k in ("stars", "push", "pushed_at", "desc", "description", "badge", "branch", "lang", "topics"):
                        if o.get(k) not in (None, "", []) and k not in m: m[k] = o[k]
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(d)

FAMTOK = [("AGPL-3.0", rb"GNU AFFERO GENERAL PUBLIC LICENSE"), ("GPL-3.0", rb"GNU GENERAL PUBLIC LICENSE"),
          ("LGPL", rb"GNU LESSER GENERAL PUBLIC LICENSE"), ("MPL-2.0", rb"Mozilla Public License"),
          ("Apache-2.0", rb"Apache License"), ("EPL-2.0", rb"Eclipse Public License"),
          ("CC0-1.0", rb"CC0 1\.0"), ("CC-BY", rb"Creative Commons"),
          ("Unlicense", rb"This is free and unencumbered"), ("ISC", rb"ISC License"),
          ("BSD", rb"Redistributions of source code must retain"),
          ("MIT", rb"to deal in the Software without restriction")]
HOLDER = re.compile(rb"Copyright[ \t]*(?:\(c\)|\(C\)|\xc2\xa9)?[ \t]*[0-9,\-]*(?:\xe2\x80\x93)?[0-9,\-]*[ \t]*([^\n\r]{0,120})")
def family(b):
    fb = re.sub(rb"\s+", b" ", b)
    for n, t in FAMTOK:
        if re.search(t, fb, re.I): return n
    return "UNKNOWN"
def holder(b, fam):
    ms = list(HOLDER.finditer(b))
    if not ms: return None
    return ms[-1 if fam == "Apache-2.0" else 0].group(1).decode("utf-8", "replace").strip().strip(".").strip()

# ORG axis (Pattern 548): organisations this KB can place independently of any grant file.
ORG_REGION = {
 "nytimes": ("North America", "The New York Times Company, New York"),
 "bbc": ("EMEA", "British Broadcasting Corporation, London"),
 "guardian": ("EMEA", "Guardian News & Media, London"),
 "guardian-archive": ("EMEA", "Guardian News & Media, London"),
 "naver": ("APAC", "NAVER Corporation, Seongnam, South Korea"),
 "voxmedia": ("North America", "Vox Media, Washington DC"),
 "financial-times": ("EMEA", "The Financial Times Ltd, London"), "ft": ("EMEA", "The Financial Times Ltd, London"),
 "washingtonpost": ("North America", "The Washington Post, Washington DC"),
 "buzzfeed": ("North America", "BuzzFeed Inc., New York"),
 "vimeo": ("North America", "Vimeo Inc., New York"), "netflix": ("North America", "Netflix Inc., Los Gatos"),
 "spotify": ("EMEA", "Spotify AB, Stockholm"), "soundcloud": ("EMEA", "SoundCloud Ltd, Berlin"),
 "deezer": ("EMEA", "Deezer SA, Paris"), "sky-uk": ("EMEA", "Sky UK Ltd, London"), "sky": ("EMEA", "Sky UK Ltd, London"),
 "zalando": ("EMEA", "Zalando SE, Berlin"), "wikimedia": ("North America", "Wikimedia Foundation, San Francisco"),
 "mozilla": ("North America", "Mozilla Foundation, Mountain View"),
 "adobe": ("North America", "Adobe Inc., San Jose"), "contentauth": ("North America", "Content Authenticity Initiative / Adobe"),
 "cbcrc": ("North America", "CBC/Radio-Canada, Montreal"), "cbc": ("North America", "CBC/Radio-Canada"),
 "nprapps": ("North America", "National Public Radio, Washington DC"), "npr": ("North America", "NPR"),
 "propublica": ("North America", "ProPublica, New York"), "datadesk": ("North America", "Los Angeles Times Data Desk"),
 "newsdev": ("North America", "The New York Times interactive news desk"),
 "nbcnews": ("North America", "NBCUniversal News Group"), "cnn": ("North America", "CNN, Atlanta"),
 "theatlantic": ("North America", "The Atlantic, Washington DC"),
 "dailymotion": ("EMEA", "Dailymotion SA, Paris"), "arte": ("EMEA", "ARTE, Strasbourg"),
 "zdf": ("EMEA", "Zweites Deutsches Fernsehen, Mainz"), "ard": ("EMEA", "ARD, Germany"),
 "ebu": ("EMEA", "European Broadcasting Union, Geneva"), "ebu-it": ("EMEA", "European Broadcasting Union, Geneva"),
 "yle": ("EMEA", "Yleisradio Oy, Helsinki"), "svt": ("EMEA", "Sveriges Television AB, Stockholm"),
 "nrkno": ("EMEA", "Norsk rikskringkasting, Oslo"), "drdk": ("EMEA", "DR, Copenhagen"),
 "srgssr": ("EMEA", "SRG SSR, Bern"), "swisstxt": ("EMEA", "SWISS TXT AG, Biel"),
 "bayerischer-rundfunk": ("EMEA", "Bayerischer Rundfunk, Munich"),
 "dw-innovation": ("EMEA", "Deutsche Welle, Bonn"), "audienceproject": ("EMEA", "AudienceProject A/S, Copenhagen"),
 "ownzones": ("EMEA", "Edgeware AB / OwnZones, Stockholm"),
 "globocom": ("LATAM", "Globo Comunicacao e Participacoes SA, Rio de Janeiro"),
 "folhasp": ("LATAM", "Grupo Folha, Sao Paulo"), "uol": ("LATAM", "UOL, Sao Paulo"),
 "asahi-research": ("APAC", "The Asahi Shimbun Company, Tokyo"), "nhkrd": ("APAC", "NHK, Tokyo"),
 "line": ("APAC", "LY Corporation, Tokyo"), "mercari": ("APAC", "Mercari Inc., Tokyo"),
 "cookpad": ("APAC", "Cookpad Inc., Tokyo"), "abema": ("APAC", "AbemaTV Inc., Tokyo"),
 "kakao": ("APAC", "Kakao Corp, Jeju"), "pts-ptsnews": ("APAC", "Taiwan Public Television Service, Taipei"),
 "zeit-online": ("EMEA", "ZEIT ONLINE GmbH, Hamburg"), "spiegel": ("EMEA", "DER SPIEGEL, Hamburg"),
 "axelspringer": ("EMEA", "Axel Springer SE, Berlin"),
}
ORGSIG = re.compile(r"\b(inc|llc|ltd|limited|gmbh|ag|a/?s|ab|aps|b\.?v|n\.?v|s\.?a\.?s?|sarl|srl|oy|plc|corp|corporation|company|foundation|institute|university|college|labs?|group|holdings|media|broadcasting|technologies|technology|systems|networks|consortium|association|society|trust)\b", re.I)
FSF = re.compile(r"free software foundation", re.I)
APPX = re.compile(r"owner or entity authorized by|name of copyright owner|\[yyyy\]|\{yyyy\}", re.I)

rows, chan = [], collections.Counter()
for s in top100:
    rel = slug2body[s]; b = bodies[rel]
    fam = family(b); h = holder(b, fam)
    m = meta.get(s, {})
    org = s.split("/")[0]
    region, why, channel = None, None, None
    if h and not FSF.search(h) and not APPX.search(h) and ORGSIG.search(h) and org.lower() in ORG_REGION:
        region, why = ORG_REGION[org.lower()]; channel = "Pattern 551 + 548 (grant file names an organisation; this KB places it)"
    elif org.lower() in ORG_REGION:
        region, why = ORG_REGION[org.lower()]; channel = "Pattern 548 (organisation axis; the grant file cannot name a holder)"
    else:
        region, why, channel = "unplaced", "the organisation is not independently placeable by this KB", "none"
    chan[channel] += 1
    rows.append({"slug": s, "family": fam, "bytes": len(b), "spelling": os.path.basename(rel).split("::")[-1],
                 "holder": h, "region": region, "why": why, "channel": channel,
                 "stars": m.get("stars"), "push": (m.get("push") or m.get("pushed_at") or "")[:10],
                 "desc": (m.get("desc") or m.get("description") or "").strip(),
                 "badge": m.get("badge"), "body": rel})
json.dump(rows, open(os.path.join(HERE, "debt100.json"), "w"), indent=1, sort_keys=True, default=str)

print("=== CONTROLS (168-R1: printed, never asserted) ===")
print(f"  slugs taken from the frozen pre-seal order : {len(top100)}")
print(f"  every one has a committed body             : {all(s in slug2body for s in top100)}")
print(f"  every one absent from every table          : {not any(s in cat for s in top100)}")
print(f"  network calls made                         : 0  (as sealed)")
print(f"  rows with no star figure                   : {sum(1 for r in rows if r['stars'] is None)}")
print(f"  rows with no description                   : {sum(1 for r in rows if not r['desc'])}")
print()
print("=== LICENCE FAMILIES, READ FROM THE FILE (165-R1) ===")
for k, v in collections.Counter(r["family"] for r in rows).most_common(): print(f"  {k:<14} {v:>4}")
print()
print("=== REGION, AND THE CHANNEL THAT PLACED IT (168-R7) ===")
for k, v in collections.Counter(r["region"] for r in rows).most_common(): print(f"  {k:<16} {v:>4}")
print()
for k, v in chan.most_common(): print(f"  {v:>4}  {k}")
print()
placed = [r for r in rows if r["region"] != "unplaced"]
print(f"=== 187-P3 CLAUSE 3: the mix against the 34's EMEA-26 / APAC-8 (76.5 % / 23.5 %) ===")
for k, v in collections.Counter(r["region"] for r in placed).most_common():
    print(f"  {k:<16} {v:>4}  = {100*v/len(placed):>5.1f} % of the {len(placed)} placed")
print(f"  (sealed bar: at least one region gains >= 20 points of share)")
print()
print(f"{'slug':<46} {'family':<11} {'bytes':>7} {'stars':>6}  region")
for r in rows[:25]:
    print(f"  {r['slug']:<44} {r['family']:<11} {r['bytes']:>7} {str(r['stars']):>6}  {r['region']}")
