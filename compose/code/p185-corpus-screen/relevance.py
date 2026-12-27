#!/usr/bin/env python3
"""pass 185 -- `Pattern 548` step 6: price the RELEVANCE, not just the novelty. Zero network.

`Trend 904`: "new to this KB" and "useful to this KB" diverged by 4x at pass 184 (94.5 % new,
13.3 % media-specific). The same split is printed here, per axis, and the classifier is a literal
token list that is PRINTED so the reader can disagree with it (168-R1).

`185-F3`: region is established from the GRANT FILE'S COPYRIGHT LINE -- the legal entity named in
the file this KB reads for every row anyway -- never from the login, the writing system
(`Trend 888`), the legal-form suffix (`Trend 879`) or the docs language (`168-R7`).
"""
import json, os, re
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
h = json.load(open(os.path.join(HERE, "harvest_read.json")))

MEDIA = ["hybridcast", "cmaf", "dash", "hls", "emsg", "broadcast", "broadcasting", "radio",
         "video", "audio", "player", "playback", "streaming", "subtitle", "caption", "codec",
         "transcod", "headline", "newsroom", "news reader", "recommendation", "editorial",
         "article", "story", "媒体", "放送", "timed event", "tts", "text-to-speech",
         "advertising", "ad delivery", "pixel", "interactive", "maplibre", "chart", "odyssey"]
STRICT = ["hybridcast", "cmaf", "emsg", "broadcast", "broadcasting", "radio", "player",
          "playback", "streaming", "subtitle", "caption", "codec", "transcod", "headline",
          "newsroom", "news reader", "editorial", "timed event", "放送"]
print("media tokens (LOOSE), printed so they can be disputed:", ", ".join(MEDIA))
print("media tokens (STRICT -- broadcast/editorial infrastructure only):", ", ".join(STRICT))
print()

def hit(r, toks):
    t = ((r.get("desc") or "") + " " + r["slug"]).lower()
    return any(k in t for k in toks)

per = defaultdict(lambda: {"n": 0, "loose": 0, "strict": 0})
for r in h:
    a = r["axis"]
    per[a]["n"] += 1
    per[a]["loose"] += hit(r, MEDIA)
    per[a]["strict"] += hit(r, STRICT)
print(f"{'axis':<18} {'rows':>5} {'media (loose)':>16} {'media (strict)':>16}")
for a in sorted(per):
    v = per[a]
    print(f"{a:<18} {v['n']:>5} {v['loose']:>8} = {100*v['loose']/v['n']:>5.1f} % "
          f"{v['strict']:>8} = {100*v['strict']/v['n']:>5.1f} %")
print(f"\n185-P1 clause 2 bar: the rd-axis strict share must be >= 50.0 % "
      f"(2x the 25.0 % the broadcaster set returned)")
rd = per["rd-axis"]
print(f"  rd-axis strict = {100*rd['strict']/rd['n']:.1f} %  -> "
      f"{'HIT' if 100*rd['strict']/rd['n'] >= 50 else 'REFUTED'}")
# the honest caveat: how much of it is ONE organisation already in hand?
rdrows = [r for r in h if r["axis"] == "rd-axis"]
nhk = [r for r in rdrows if r["org"] == "nhkrd"]
rest = [r for r in rdrows if r["org"] != "nhkrd"]
sn = sum(hit(r, STRICT) for r in nhk); sr = sum(hit(r, STRICT) for r in rest)
print(f"  carried by nhkrd (the org pass 184 ALREADY found): {sn}/{len(nhk)}")
print(f"  the rd-axis WITHOUT nhkrd: {sr}/{len(rest)} = {100*sr/len(rest):.1f} % "
      f"-- against a 25.0 % baseline")

# ---- region, from the grant file's copyright line (185-F3)
print("\n=== region established from the GRANT FILE's copyright line (185-F3) ===")
HOLDER = re.compile(r"Copyright(?:\s*\(c\))?\s*[\d,\u2013-]*\s*[-,]?\s*(.+)", re.I)
byorg = {}
for r in h:
    if not r["hits"]:
        continue
    p = os.path.join(HERE, "bodies",
                     r["slug"].replace("/", "__") + "::" + r["hits"][0]["spelling"])
    if not os.path.exists(p):
        continue
    txt = open(p, "rb").read().decode("utf-8", "replace")
    m = HOLDER.search(txt)
    if not m:
        continue
    ent = m.group(1).strip().rstrip(".")
    if "Licensor" in ent or len(ent) > 70:
        continue                      # Apache boilerplate names nobody (Trend 891/899)
    byorg.setdefault(r["org"], set()).add(ent)
for o in sorted(byorg):
    print(f"  {o:<18} -> {sorted(byorg[o])}")
unnamed = sorted({r['org'] for r in h if r['hits']} - set(byorg))
print(f"  grant file names NO legal entity for: {unnamed}  (Trend 891/899 -- Apache boilerplate)")
json.dump({"per_axis": {k: dict(v) for k, v in per.items()},
           "rd_strict_pct": round(100*rd['strict']/rd['n'], 1),
           "rd_without_nhkrd_pct": round(100*sr/len(rest), 1),
           "holders_by_org": {k: sorted(v) for k, v in byorg.items()},
           "orgs_with_no_named_holder": unnamed,
           "media_tokens_loose": MEDIA, "media_tokens_strict": STRICT},
          open(os.path.join(HERE, "relevance.json"), "w"), indent=1, sort_keys=True)
