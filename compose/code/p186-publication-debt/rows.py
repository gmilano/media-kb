#!/usr/bin/env python3
"""pass 186 -- emit the markdown table rows from MEASURED data only.

Every row's licence cell cites the family READ from the file, its byte count, and the exact
`branch/SPELLING` the body came from. Region is the grant file's own copyright holder
(`Pattern 551`); where the holder is boilerplate, an individual, an unfilled template or a
vendored upstream, the region cell says so instead of guessing (`168-R7`, `Trend 879`).
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
h = json.load(open(os.path.join(HERE, "harvest_read.json")))
pl = {r["slug"]: r for r in json.load(open(os.path.join(HERE, "placeability2.json")))["rows"]}

# Region established FROM THE GRANT FILE, printed with the holder that establishes it.
REGION = {
 "FolhaSP":                ("LATAM",  "Grupo Folha"),
 "HBOCodeLabs":            ("North America", "WarnerMedia Direct, LLC"),
 "LocalAtBrown":           ("North America", "Local News Lab @ The Brown Institute"),
 "OwnZones":               ("EMEA",   "Edgeware AB"),
 "audienceproject":        ("EMEA",   "AudienceProject A/S"),
 "dw-innovation":          ("EMEA",   "Deutsche Welle"),
 "nebraska-journalism-ai": ("North America", "Nebraska Journalism AI Workshop"),
 "travelaudience":         ("EMEA",   "travel audience"),
 "Verso-Lab":              ("UNPLACED", "Verso Lab LLC -- legal form only, Trend 879"),
 "captiv8io":              ("UNPLACED", "Apache appendix UNFILLED"),
 "deltafolha":             ("UNPLACED", "grant file names the FSF"),
 "uol":                    ("UNPLACED", "grant file names the FSF"),
 "folhastech":             ("UNPLACED", "no grant file"),
 "televisa-univision":     ("UNPLACED", "no grant file"),
 "uol-universo-online":    ("UNPLACED", "no grant file"),
}
DESC = {
 "LocalAtBrown/article-rec-api": "Serving API for the Local News Lab article recommender (no repo description; role read from the sibling `article-rec-training-job` and `article-rec-db`)",
 "LocalAtBrown/article-rec-training-job": "Training job for the article recommender — the model side of the same stack",
 "LocalAtBrown/ata-pipeline1": "Stage 1 of the Analytics-to-Action pipeline (Snowplow events → features)",
 "LocalAtBrown/ata-api": "Read API over the Analytics-to-Action store",
 "LocalAtBrown/ata-db-models": "SQLModel schema shared by the ATA pipeline and API",
 "nebraska-journalism-ai/app-template": "Template repo the workshop forks for each data app — MIT by default, which is why 19 of 21 repos carry a grant",
 "nebraska-journalism-ai/nebraska-election-results": "Election-results scraper and published dataset",
 "nebraska-journalism-ai/nebraska-general-fund": "State general-fund receipts tracker",
 "nebraska-journalism-ai/nebraska-elections-data-archive": "Archive of Nebraska election data",
 "OwnZones/orchestration-gui": "Production-orchestration GUI for live broadcast workflows (no repo description; role read from the Apache-2.0 body and the repo tree)",
 "audienceproject/audienceproject-data-to-data-layer-tag-template": "GTM tag template pushing AudienceProject segments into the data layer",
 "audienceproject/userreport-tag-template": "GTM tag template for the UserReport survey/measurement product",
}
def lic_cell(r):
    g = [x for x in r["hits"] if x["family"] and not x["is_notice"]]
    if not g:
        n = len(r["hits"])
        return f"🔴 **no grant file** — {r['probed']} spellings probed, {n} hit"
    x = g[0]
    return f"✅ **{x['family'][0]}** — {x['bytes']:,} B, read (`{r['branch']}/{x['spelling']}`)"
def region_cell(r):
    reg, why = REGION.get(r["org"], ("UNPLACED", "?"))
    return reg if reg != "UNPLACED" else f"🔴 **unplaced** ({why})"

def row(r, desc=None):
    d = (desc or r["desc"] or DESC.get(r["slug"], "")).replace("|", "/").strip()
    return (f"| [{r['slug']}](https://github.com/{r['slug']}) | {lic_cell(r)} | "
            f"{r['stars']}★ | {r['push']} | {region_cell(r)} | {d} |")

HEAD = ("| Repo | Licence — **read from the file** | Stars | Last push | Region | What it is |\n"
        "|---|---|---|---|---|---|")
groups = {
 "agents": ["dw-innovation/SPOT", "dw-innovation/SPOT-frontend", "dw-innovation/SPOT-central-nlp-api",
            "dw-innovation/SPOT-osm-tag-search-api", "dw-innovation/kid2-you-stitch-it-frontend",
            "dw-innovation/kid2-you-stitch-it-api", "dw-innovation/go-verify-game",
            "LocalAtBrown/article-rec-api", "LocalAtBrown/article-rec-training-job",
            "LocalAtBrown/ata-pipeline0", "LocalAtBrown/ata-pipeline1", "LocalAtBrown/ata-api",
            "LocalAtBrown/ata-db-models", "LocalAtBrown/ata-wp-plugin",
            "Verso-Lab/big-if-true-plugin", "nebraska-journalism-ai/nebraska-elections-data-archive",
            "nebraska-journalism-ai/nebraska-election-results",
            "nebraska-journalism-ai/nebraska-general-fund", "nebraska-journalism-ai/app-template"],
 "dw_absence": ["dw-innovation/news_subjectivity", "dw-innovation/credibility-matcher",
            "dw-innovation/ai-fellowship-bias-classifier", "dw-innovation/ai-fellowship-debiaser",
            "dw-innovation/veraai-backend-subjectivity", "dw-innovation/DW-Summarizer",
            "dw-innovation/DW-Speaker", "dw-innovation/Podcast-Producer",
            "dw-innovation/disinfo-demasked"],
 "foundations": ["OwnZones/efp", "OwnZones/mpegts", "OwnZones/efpbond", "OwnZones/efpsignal",
            "OwnZones/rist-cpp", "audienceproject/spark-dynamodb", "audienceproject/crossbow",
            "audienceproject/tcf-parser-java", "audienceproject/userreport-ios-sdk",
            "travelaudience/go-iabtcf", "travelaudience/go-sx", "travelaudience/go-promhttp",
            "HBOCodeLabs/infratest", "HBOCodeLabs/pseudoloc",
            "HBOCodeLabs/istanbul-reporter-html-monorepo", "HBOCodeLabs/pull-request-details-action",
            "FolhaSP/docker-w3c-markup-validator", "FolhaSP/mysql-strict-disabled"],
 "verticals": ["OwnZones/orchestration-gui", "FolhaSP/mosaico", "dw-innovation/SPOT-mobile",
            "captiv8io/captiv8-affiliate-tracking-journey-tag", "uol/geo-br",
            "deltafolha/voz_delas_folha", "televisa-univision/video-playlist-service"],
}
by = {r["slug"]: r for r in h}
for g, slugs in groups.items():
    print(f"\n<<<<<<<<<< {g} >>>>>>>>>>")
    print(HEAD)
    for s in slugs:
        if s in by:
            print(row(by[s]))
        else:
            print(f"MISSING: {s}")

# the 34 frozen, read-but-never-published bodies -- ZERO network (nomination 1)
froz = [r for r in json.load(open(os.path.join(HERE, "..", "p185-corpus-screen",
        "unpublished_frozen.json"))) if isinstance(r, dict) and r.get("slug")]
print(f"\n<<<<<<<<<< frozen-34 ({len(froz)}) >>>>>>>>>>")
print(HEAD)
for r in sorted(froz, key=lambda x: (x.get("region") or "", x["slug"])):
    g = [x for x in r["hits"] if not x.get("is_notice") and x.get("family")]
    g = g or [x for x in r["hits"] if not x.get("is_notice")]
    fam = r.get("read_family") or (g[0].get("family") if g else None) or "UNKNOWN"
    b = g[0]["bytes"] if g else 0
    sp = g[0]["spelling"] if g else "?"
    d = (r.get("desc") or "").replace("|", "/").strip()
    note = r.get("note", "")
    print(f"| [{r['slug']}](https://github.com/{r['slug']}) | ✅ **{fam}** — {b:,} B, read "
          f"(`{r.get('branch','main')}/{sp}`) | {r.get('stars',0)}★ | {r.get('push','?')} | "
          f"{r.get('region') or '🔴 **unplaced**'} | {d} {('— ' + note) if note else ''} |")
