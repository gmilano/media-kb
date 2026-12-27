#!/usr/bin/env python3
"""pass 187 -- emit the published rows from debt100.json. The table is GENERATED from the measured
JSON, never typed: a header typed as data is the defect this KB has met across several industries,
and a generator cannot produce one. `172-R3`: the row carries its evidence (bytes + spelling).
"""
import json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
rows = {r["slug"]: r for r in json.load(open(os.path.join(HERE, "debt100.json")))}

MEDIA = """bbc/bbc_hdr_television_production_luts|HLG/PQ production LUTs for ITU-R BT.2100 — the colour-transform tables an HDR grade needs; published by the people who wrote the standard
bbc/nghq|An implementation of Multicast QUIC (IETF draft) — multicast delivery over QUIC, which is the transport question for live at scale
ebu/hbbtv-dvbstream|Generates a two-channel DVB transport stream with FFmpeg and OpenCaster for HbbTV testing — a broadcast test bench in one repo
bbc/lrud|Left-Right-Up-Down: spatial navigation for TV remotes and constrained devices
bbc/lrud-spatial|The successor spatial-navigation library, DOM-geometry based rather than a registered focus tree
nytimes/encoding-wrapper|Go wrappers for cloud video-encoding providers (Elemental, Encoding.com, Zencoder) — the adapter layer over a transcode farm
bbc/bug|Started at BBC News: control and monitoring of broadcast hardware over its vendor APIs
guardian/content-api-scala-client|Scala client for the Guardian Content API — a working reference for a published editorial content API
nytimes/public_api_specs|OpenAPI/Swagger specifications for the NYT public APIs
guardian/prosemirror-noting|ProseMirror plugin adding ranges that survive document edits — the primitive under tracked editorial comments
guardian/scribe|DEPRECATED rich-text editor framework; the Guardian's pre-ProseMirror editorial editor
guardian/html-janitor|HTML sanitiser written for Scribe; still the sanitiser in that stack
nytimes/react-prosemirror|Safely integrating ProseMirror with React — the integration both newsroom editors need
bbc/bbc-a11y|The BBC Accessibility Guidelines checker, as code
bbc/color-contrast-checker|Colour-contrast validator for the BBC palette
bbc/accessibility-news-and-you|The BBC News accessibility programme, published as a repository
bbc/unicode-bidirectional|JavaScript implementation of the Unicode 9.0.0 bidirectional algorithm — right-to-left text, which a localisation pipeline cannot fake
bbc/gel-grid|Code implementation of the BBC GEL grid guidelines
bbc/gel-typography|Code implementation of the BBC GEL typography guidelines
bbc/grandstand|BBC Grandstand: the common CSS abstractions and utilities under GEL
guardian/source|Source, the Guardian design system's component library
guardian/csnx|The Guardian's UI monorepo
bbc/imager.js|Responsive images before srcset shipped — still the fallback pattern for a legacy device matrix
bbc/wraith|Responsive screenshot comparison — visual regression for a site with a long device tail
voxmedia/meme|The Vox Media meme generator — social-card rendering at newsroom speed
voxmedia/mapper|Generates world and US-state choropleth maps
voxmedia/gliss|Constraint-based article layout
voxmedia/middleman-google_drive|Middleman extension that loads article content from Google Drive — the Google-Docs-as-CMS pattern newsrooms actually use
voxmedia/lightbike|Asset-budget auditing for web pages
nytimes/svg-crowbar|Extracts an SVG node and its styles from an HTML document — the graphics-desk export tool
nytimes/data-training|The NYT internal data-training programme's files, published
naver/egjs-flicking|A carousel used by 30 million people a day — the component a media front page is built on
naver/egjs-infinitegrid|Infinite card-grid layout
naver/egjs-axes|Normalises user-action input (touch, wheel, keys) into animatable axes
naver/egjs-conveyer|Adds drag gestures to native scroll
naver/egjs-agent|Browser and OS detection from the user-agent""".strip().split("\n")

PLATFORM = """guardian/swarmize|A data-journalism platform: define a form, collect at scale, publish the result. The nearest open-source analogue to a newsroom crowdsourcing product
naver/yobi|Project-hosting software (issues, code review, wiki) — DEPRECATED by its owner; the licence is clean and the product is not maintained
globocom/functions|DEPRECATED open-source serverless platform, published by Globo.com
globocom/secdevlabs|A laboratory of deliberately vulnerable web and mobile apps for secure-development training
globocom/globonetworkapi|API automating IP network management and resource allocation — the network plane under a broadcaster's own CDN""".strip().split("\n")

def emit(spec, header):
    out = [header, "|---|---|---|---|---|---|"]
    missing = []
    for line in spec:
        slug, what = line.split("|", 1)
        r = rows.get(slug)
        if r is None:
            missing.append(slug); continue
        perm = r["family"] in ("MIT", "Apache-2.0", "BSD", "ISC", "Unlicense", "CC0-1.0")
        mark = "✅" if perm else "🔴"
        chan = "" if r["channel"].startswith("Pattern 551") else " — org axis"
        reg = r["region"] + chan
        out.append(f"| [{slug}](https://github.com/{slug}) | {mark} **{r['family']}** — "
                   f"{r['bytes']:,} B, read (committed body `{r['spelling']}`) | {r['stars']}★ | "
                   f"{r['push']} | {reg} | {what} |")
    if missing:
        print("MISSING SLUGS (not in debt100.json):", missing, file=sys.stderr)
        sys.exit(1)
    return "\n".join(out)

HDR = "| Repo | Licence — **read from the file** | Stars | Last push | Region | What it is |"
# the SIX model-layer rows are published in agents/top.md and must not appear a second time here
AGENTS = {"naver/sqlova", "naver/kor2vec", "naver/cgd", "naver/tamgu",
          "guardian/prosemirror-typerighter", "bbc/slayer"}
named = {l.split("|", 1)[0] for l in MEDIA} | {l.split("|", 1)[0] for l in PLATFORM} | AGENTS
rest = [s for s in rows if s not in named]
general = [HDR, "|---|---|---|---|---|---|"]
for s in sorted(rest, key=lambda x: -(rows[x]["stars"] or 0)):
    r = rows[s]
    perm = r["family"] in ("MIT", "Apache-2.0", "BSD", "ISC", "Unlicense", "CC0-1.0")
    chan = "" if r["channel"].startswith("Pattern 551") else " — org axis"
    reg = (r["region"] + chan) if r["region"] != "unplaced" else "🔴 **unplaced**"
    d = (r["desc"] or "—").replace("|", "/")[:118]
    general.append(f"| [{s}](https://github.com/{s}) | {'✅' if perm else '🔴'} **{r['family']}** — "
                   f"{r['bytes']:,} B, read (`{r['spelling']}`) | {r['stars']}★ | {r['push']} | {reg} | {d} |")

open(os.path.join(HERE, "table_media.md"), "w").write(emit(MEDIA, HDR) + "\n")
open(os.path.join(HERE, "table_platform.md"), "w").write(emit(PLATFORM, HDR) + "\n")
open(os.path.join(HERE, "table_general.md"), "w").write("\n".join(general) + "\n")
print(f"media rows    : {len(MEDIA)}")
print(f"platform rows : {len(PLATFORM)}")
print(f"general rows  : {len(general)-2}")
print(f"agents rows   : {len(AGENTS)} (published in agents/top.md)")
print(f"total         : {len(MEDIA)+len(PLATFORM)+len(general)-2+len(AGENTS)}  (must be 100, each row ONCE)")
assert len(MEDIA)+len(PLATFORM)+len(general)-2+len(AGENTS) == 100, "a row is published twice or not at all"
print(f"regions of the general table: {dict(collections.Counter(rows[s]['region'] for s in rest))}")
