#!/usr/bin/env python3
"""p159 — census v2: applicability-gated, multilingual, header-row-seeking.

v1 (`census_sections.py`) is kept in this directory UNCHANGED as the control arm. It is
defective in four ways, all of them localisation, and all four inflate POPULATED:

  D1  it takes rows[0] as the header. `konami` ships `PRIVATE & CONFIDENTIAL` as row 1 and
      `veepee` ships `NMDA` + a blank row, so the real header is row 2 / row 3.
  D2  it looks for a column literally named `value`. 15 of 85 filers localise the header
      (`Valeur` FR, `Wert` DE, `Wartość` PL, snake_case EN), so v1 fell back to "join every
      cell", which is non-empty for ANY row that carries a localised Applicability label.
  D3  its placeholder token list is English-only. The template's own blank-period marker is
      localised: `YYYY-MM-DD` / `JJJJ-MM-TT` (DE) / `AAAA-MM-JJ` (FR) / `RRRR-MM-DD` (PL).
  D4  its nullish set is English-only. Polish `nd` (= *nie dotyczy*) scored as a supplied figure.

Net effect of D1-D4: v1 reported 11 filers populating section 09; 8 of those are artefacts.

Usage: python3 -I census_sections_v2.py <extracted-dir> <vlop-dsa.json> [--json out.json]
"""
import csv, json, os, sys

SECTIONS = [
    "01_report_identification", "02_categories_names", "03_member_states_orders",
    "04_notices", "05_own_initiative_illegal", "06_own_initiative_TC",
    "07_appeals_and_recidivism", "08_automated_means", "09_human_resources",
    "10_AMAR", "11_qualitative",
]

APPLIC_HDR = {"applicability", "applicabilité", "applicabilite", "anwendbarkeit",
              "zakres zastosowania", "toepasselijkheid", "applicabilità", "aplicabilidad"}
VALUE_HDR = {"value", "valeur", "wert", "wartość", "wartosc", "waarde", "valore", "valor"}

# Applicability values, lower-cased, matched by PREFIX because the cell is often truncated.
APPLIC_ALL = ("all", "tous", "toutes", "alle", "wszystkie", "todos", "tutti")
APPLIC_VLOP = ("only for vlop", "nur für vlop", "nur fur vlop",
               "uniquement pour les fournisseurs de très grandes",
               "uniquement pour les fournisseurs d",          # truncated FR
               "wyłącznie w przypadku bardzo duż",            # PL
               "wylacznie w przypadku bardzo duz")
APPLIC_HOSTING = ("only for providers of hosting", "uniquement pour les fournisseurs de services d'héberg")
APPLIC_PLATFORM = ("only for providers of online platform", "uniquement pour les fournisseurs de plateformes")

NULLISH = {"", "-", "--", "n/a", "na", "n.a.", "nd", "n.d.", "not applicable", "none",
           "null", "k.a.", "keine angabe", "brak", "brak danych", "sans objet", "s.o.",
           "nie dotyczy", "no aplica"}
PLACEHOLDER = ("YYYY-MM-DD", "JJJJ-MM-TT", "AAAA-MM-JJ", "RRRR-MM-DD",
               "DD/MM/YYYY", "JJ/MM/AAAA")


def find_header(rows, limit=6):
    """D1: the header is the first of the first `limit` rows that carries a known column name."""
    for i, r in enumerate(rows[:limit]):
        cells = {c.strip().lower() for c in r}
        if cells & APPLIC_HDR or cells & VALUE_HDR:
            return i, [c.strip().lower() for c in r]
    return None, None


def applic_class(cell):
    c = cell.strip().lower()
    if not c:
        return "UNMARKED"
    for pref in APPLIC_VLOP:
        if c.startswith(pref):
            return "VLOP_ONLY"
    if c.startswith(("only for vlops and vlose", "nur für vlops und vlose")):
        return "VLOP_ONLY"
    for pref in APPLIC_HOSTING:
        if c.startswith(pref):
            return "HOSTING"
    for pref in APPLIC_PLATFORM:
        if c.startswith(pref):
            return "PLATFORM"
    for pref in APPLIC_ALL:
        if c == pref or c.startswith(pref):
            return "ALL"
    return "FREETEXT"          # a filer wrote prose into a controlled-vocabulary field


def scan(path):
    if not os.path.exists(path):
        return None
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as fh:
        rows = list(csv.reader(fh))
    hi, hdr = find_header(rows)
    if hdr is None:
        return dict(parse="NO_HEADER", bytes=os.path.getsize(path), rows=[])
    ai = next((hdr.index(h) for h in hdr if h in APPLIC_HDR), None)
    vi = next((hdr.index(h) for h in hdr if h in VALUE_HDR), None)
    out = []
    for r in rows[hi + 1:]:
        if not any(c.strip() for c in r):
            continue
        ap = applic_class(r[ai]) if ai is not None and ai < len(r) else "NOCOL"
        val = r[vi].strip() if vi is not None and vi < len(r) else None
        ph = any(t in " ".join(r) for t in PLACEHOLDER)
        supplied = val is not None and val.lower() not in NULLISH
        out.append(dict(ap=ap, supplied=supplied, placeholder=ph,
                        nullish=(val is not None and val.lower() in NULLISH),
                        no_value_col=(vi is None)))
    return dict(parse="OK", bytes=os.path.getsize(path), rows=out,
                header_row=hi, localised=(ai is not None and hdr[ai] != "applicability"))


def main():
    root, vlop_path = sys.argv[1], sys.argv[2]
    out = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    vl = json.load(open(vlop_path))
    designated = {s["service"].strip().lower() for s in vl["coverage"]["services"]}

    # filer-dir -> designated service name, by explicit hand map (never by substring: 147-R4)
    VLOP_MAP = {"linkedin": "linkedin", "pinterest": "pinterest", "wikipedia": "wikipedia",
                "reddit": "reddit", "roblox": "roblox"}
    for k, v in VLOP_MAP.items():
        assert v in designated, f"{v} not in the designation list"

    filers = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)))
    res, loc = {}, []
    for f in filers:
        res[f] = {}
        for s in SECTIONS:
            d = scan(os.path.join(root, f, s + ".csv"))
            res[f][s] = d
            if d and d.get("localised"):
                loc.append((f, s))

    print(f"filers {len(filers)}   designated VLOPs among them: {len(VLOP_MAP)} "
          f"({', '.join(sorted(VLOP_MAP))})")
    print(f"localised header rows detected: {len(loc)} cells across "
          f"{len({f for f, _ in loc})} filers")
    hdr_shift = sorted({f for f in filers for s in SECTIONS
                        if res[f][s] and res[f][s].get("header_row")})
    print(f"filers whose header is NOT row 1 (D1): {len(hdr_shift)} -> {', '.join(hdr_shift)}")
    print()

    print("=== section 09 (`Only for VLOPs`) — who supplies a figure ===")
    sup, blank = [], []
    for f in filers:
        d = res[f]["09_human_resources"]
        n = sum(1 for r in (d["rows"] if d else []) if r["supplied"])
        (sup if n else blank).append((f, n))
    print(f"supplies >=1 figure: {len(sup)} -> " +
          ", ".join(f"{f}({n})" for f, n in sup))
    print(f"supplies none: {len(blank)}")
    print()
    print("=== THE GATED QUESTION: of the filers the section APPLIES to, who answers? ===")
    for f in sorted(VLOP_MAP):
        d = res[f]["09_human_resources"]
        n = sum(1 for r in (d["rows"] if d else []) if r["supplied"])
        tot = len(d["rows"]) if d else 0
        print(f"  {f:12} designated VLOP   section 09: {n:3}/{tot:3} rows supplied   "
              f"{'ANSWERS' if n else '*** BLANK ***'}")
    nonvlop_sup = [f for f, n in sup if f not in VLOP_MAP]
    print(f"\n  NON-designated filers supplying a VLOP-only section: {len(nonvlop_sup)} "
          f"-> {', '.join(nonvlop_sup) if nonvlop_sup else '(none)'}")

    print()
    print("=== applicability-gated emptiness, ALL 85 filers, rows marked ALL only ===")
    hdrline = f"{'section':28} {'ALL-rows':>9} {'supplied':>9} {'blank':>7} {'blank%':>8}"
    print(hdrline); print("-" * len(hdrline))
    rank = []
    for s in SECTIONS:
        tot = sups = 0
        for f in filers:
            for r in (res[f][s]["rows"] if res[f][s] else []):
                if r["ap"] == "ALL":
                    tot += 1
                    sups += bool(r["supplied"])
        pct = 100 * (tot - sups) / tot if tot else 0.0
        rank.append((pct, s, tot, sups))
        print(f"{s:28} {tot:9} {sups:9} {tot-sups:7} {pct:7.1f}%")
    print()
    print("=== ranking by blank-rate among APPLICABLE (ALL) rows ===")
    for i, (p, s, t, u) in enumerate(sorted(rank, reverse=True), 1):
        print(f"{i:2}. {s:28} {p:6.1f}%   ({t-u}/{t} blank)" if t else
              f"{i:2}. {s:28}   n/a — no row in this section is marked ALL")

    print()
    print("=== free text written into the Applicability field (controlled vocabulary) ===")
    ft = [(f, s) for f in filers for s in SECTIONS
          if res[f][s] and any(r["ap"] == "FREETEXT" for r in res[f][s]["rows"])]
    print(f"{len(ft)} cells -> {', '.join(f'{f}/{s[:2]}' for f, s in ft)}")
    if out:
        json.dump({f: {s: (res[f][s] and {k: v for k, v in res[f][s].items() if k != 'rows'})
                       for s in SECTIONS} for f in filers}, open(out, "w"), indent=1)
        print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
