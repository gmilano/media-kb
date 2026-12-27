#!/usr/bin/env python3
"""pass 187 -- `187-P1`: the HAND-READ, committed as data so no later pass must take this one's word.

Clause 1: of the 60 holders the automatic classifier scores non-`ORGANISATION`, how many are
organisations? Clause 2: of the 20 cells whose body cannot name a holder at all, how many name a
region that is independently correct on the ORGANISATION axis (`Pattern 548`)?

`172-R3`: the count is not the evidence -- every verdict below names the body it was read from.
`168-R7`: the organisation axis places the ROW; the grant file places the HOLDER. Two claims.
`Trend 879`: a legal-form suffix makes a holder an organisation; it does NOT place it in a region.
Zero network.
"""
import json, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
pre = json.load(open(os.path.join(HERE, "preseal.json")))
cells = [r for r in pre["region_cells_since_185"]
         if r["region"] != "UNPLACED" and r["class"] != "NO-BODY-ON-DISK"]

# ---- clause 1. Verdict per DISTINCT holder string, hand-read. `legal_form` records whether the
# name carries a legal-form token at all, because the sealed clause is worded on that.
HOLDER_VERDICT = {
    "SRG SSR":                      ("ORGANISATION", False, "Swiss Broadcasting Corporation; the bare statutory acronym, no legal-form token"),
    "Norsk rikskringkasting (NRK)": ("ORGANISATION", False, "the Norwegian public broadcaster, statutory name in full"),
    "NRK":                          ("ORGANISATION", False, "same broadcaster, acronym only"),
    "SWISS TXT AG":                 ("ORGANISATION", True,  "an SRG SSR subsidiary; `AG` IS a legal-form token and the regex simply omits it"),
    "Gregor Riepl and Swiss TXT AG":("ORGANISATION", True,  "a natural person AND an organisation on one line; `AG` present"),
    "Taiwan Public Television Service": ("ORGANISATION", False, "Taiwan's public broadcaster; descriptive name, no legal form"),
    "- NHK":                        ("ORGANISATION", False, "Japan Broadcasting Corporation; a leading dash, no legal form"),
    "Raaid Arshad":                 ("INDIVIDUAL",    False, "a natural person"),
    "Matt Waite":                   ("INDIVIDUAL",    False, "a natural person (Nebraska journalism workshop)"),
    "Aimee Rivers":                 ("INDIVIDUAL",    False, "a natural person"),
    "Nik Wolfgramm":                ("INDIVIDUAL",    False, "a natural person"),
    "akanchi":                      ("INDIVIDUAL",    False, "a GitHub login used as a holder"),
    "Carlos Kazuo":                 ("INDIVIDUAL",    False, "a natural person"),
    "Ben Word and Scott Walkinshaw":("INDIVIDUAL",    False, "two natural persons (Roots/Sage upstream)"),
    "Shogo Yamauchi, Tohru Nitta, Hideaki Tamori": ("INDIVIDUAL", False, "three natural persons; Asahi Shimbun researchers, but the HOLDER is them"),
    "and Related Rights (defined below) upon the creator and": ("NOT-A-HOLDER", False,
        "187-D2: a fragment of the CC0 1.0 deed's own recitals. The reader anchored on a `Copyright` "
        "inside the instrument text. This is not a holder at any confidence."),
}
ind = [r for r in cells if r["class"] == "INDIVIDUAL"]
c1 = collections.Counter()
rows1 = []
for r in ind:
    v, lf, why = HOLDER_VERDICT.get(r["holder"], ("UNREAD", None, "not in the hand-read table"))
    c1[v] += 1
    rows1.append({**{k: r[k] for k in ("slug", "region", "family", "holder", "body")},
                  "verdict": v, "carries_legal_form_token": lf, "why": why})
orgs_missed = [r for r in rows1 if r["verdict"] == "ORGANISATION"]
orgs_missed_no_lf = [r for r in orgs_missed if not r["carries_legal_form_token"]]

# ---- clause 2. The 20 cells whose body cannot name a holder.
BOIL = {"BOILERPLATE-FSF", "BOILERPLATE-APACHE-APPENDIX", "NO-COPYRIGHT-LINE", "EMPTY-HOLDER",
        "VENDORED-UPSTREAM", "UNFILLED-MIT-TEMPLATE"}
ORG_AXIS = {
    "ownzones":            ("EMEA", "OwnZones Media Network; its other grant files name `Edgeware AB` (Sweden) -- 168-R7"),
    "asahi-research":      ("APAC", "The Asahi Shimbun Company, Tokyo; its sibling bodies name `Media R&D Center, The Asahi Shimbun Company`"),
    "audienceproject":     ("EMEA", "AudienceProject A/S, Denmark; named in this org's own MIT bodies"),
    "bayerischer-rundfunk":("EMEA", "Bayerischer Rundfunk, Germany; a statutory public broadcaster"),
    "drdk":                ("EMEA", "DR -- Danish Broadcasting Corporation; named in this org's own MIT bodies"),
    "nrkno":               ("EMEA", "Norsk rikskringkasting, Norway; named in this org's own MIT bodies"),
    "svt":                 ("EMEA", "Sveriges Television AB, Sweden; named in this org's own MIT bodies"),
    "folhasp":             ("LATAM","Grupo Folha, Sao Paulo, Brazil; named in this org's own MIT body"),
    "dw-innovation":       ("EMEA", "Deutsche Welle, Germany; named in 2 of its own 13 grant files"),
    "srgssr":              ("EMEA", "SRG SSR, Switzerland; named in this org's own MIT bodies"),
    "swisstxt":            ("EMEA", "SWISS TXT AG, Switzerland; named in this org's own MIT bodies"),
}
REGION_NAME = {"emea": "EMEA", "apac": "APAC", "latam": "LATAM", "north america": "North America",
               "global": "Global"}
boil = [r for r in cells if r["class"] in BOIL]
rows2, c2 = [], collections.Counter()
for r in boil:
    org = r["slug"].split("/")[0].lower()
    exp, why = ORG_AXIS.get(org, (None, "the organisation is not independently placeable by this KB"))
    got = REGION_NAME.get(r["region"], r["region"])
    verdict = "CORRECT-ON-ORG-AXIS" if exp == got else ("WRONG" if exp else "UNAUDITABLE")
    c2[verdict] += 1
    rows2.append({**{k: r[k] for k in ("slug", "region", "family", "class", "body")},
                  "org_axis_region": exp, "verdict": verdict, "why": why})

print("=== CONTROLS (168-R1: printed, never asserted) ===")
print(f"  placed cells since pass 185, body on disk : {len(cells)}")
print(f"  scored INDIVIDUAL by the classifier       : {len(ind)}")
print(f"  distinct holder strings hand-read         : {len(HOLDER_VERDICT)}")
print(f"  INDIVIDUAL cells NOT in the hand-read     : {c1.get('UNREAD', 0)}  (must be 0)")
print(f"  cells whose body cannot name a holder     : {len(boil)}")
print(f"  of those, organisation not placeable      : {c2.get('UNAUDITABLE', 0)}")
print()
print("=== 187-P1 CLAUSE 1 ===")
print(f"  organisations the classifier scored INDIVIDUAL        : {len(orgs_missed)}")
print(f"    of those, carrying NO legal-form token at all       : {len(orgs_missed_no_lf)}   <- the sealed bar is >= 25")
print(f"    of those, carrying a token the regex simply omits   : {len(orgs_missed)-len(orgs_missed_no_lf)}   (`AG`)")
print(f"  genuine natural persons                               : {c1.get('INDIVIDUAL', 0)}")
print(f"  not a holder at all (187-D2)                          : {c1.get('NOT-A-HOLDER', 0)}")
nonorg_defensible = len([r for r in cells if r["class"] != "ORGANISATION"]) - len(orgs_missed)
print(f"  DEFENSIBLE non-organisational holders                 : "
      f"{len([r for r in cells if r['class'] != 'ORGANISATION'])} - {len(orgs_missed)} = {nonorg_defensible}   <- the sealed bar is <= 35")
print()
print("=== 187-P1 CLAUSE 2 ===")
for k, v in c2.most_common():
    print(f"  {k:<24} {v:>4}   <- the sealed bar is >= 18 CORRECT-ON-ORG-AXIS; falsifier is >= 3 WRONG")
print()
print(f"{'verdict':<22} {'cell says':<14} {'org axis says':<14} slug")
for r in sorted(rows2, key=lambda x: (x["verdict"], x["slug"])):
    print(f"  {r['verdict']:<20} {REGION_NAME.get(r['region'], r['region']):<14} "
          f"{str(r['org_axis_region']):<14} {r['slug']}")
json.dump({"clause1": {"rows": rows1, "orgs_missed": len(orgs_missed),
                       "orgs_missed_no_legal_form": len(orgs_missed_no_lf),
                       "defensible_non_organisational": nonorg_defensible,
                       "counts": dict(c1)},
           "clause2": {"rows": rows2, "counts": dict(c2)}},
          open(os.path.join(HERE, "audit.json"), "w"), indent=1, sort_keys=True, default=str)
