#!/usr/bin/env python3
"""p159 — census v3: SHAPE-AWARE, applicability-gated, multilingual.

D5, the defect that would have published a false headline. Implementing Regulation (EU)
2024/2835's "11-section machine-readable template" is **two schemas, not one**:

  LONG  (01, 07, 08, 09, 10, 11) — `Indicator` + `Scope` + ONE `Value` column. One figure/row.
  WIDE  (02, 03, 04, 05, 06)     — one row per content CATEGORY and MANY numeric columns.
                                   There is NO `Value` column at all.

v2 scored every section by its `Value` column, so it reported sections 03-06 as **100 %
blank across all 85 filers** — a claim contradicted by one `head -2` (Reddit files 13,630
notices and 683,625 own-initiative ToS measures). Publishing that would have been this
pass's `158-R5`: an emptiness statistic produced entirely by the measuring instrument.

v3 scores a WIDE row as supplied when >=1 cell right of the category/description columns
carries a value. v1 and v2 are kept unchanged in this directory as the control arms.

Usage: python3 -I census_sections_v3.py <extracted-dir> <vlop-dsa.json> [--json out.json]
"""
import csv, json, os, sys

LONG = ["01_report_identification", "07_appeals_and_recidivism", "08_automated_means",
        "09_human_resources", "10_AMAR", "11_qualitative"]
WIDE = ["02_categories_names", "03_member_states_orders", "04_notices",
        "05_own_initiative_illegal", "06_own_initiative_TC"]
SECTIONS = sorted(LONG + WIDE)

APPLIC_HDR = {"applicability", "applicabilité", "applicabilite", "anwendbarkeit",
              "zakres zastosowania", "toepasselijkheid", "applicabilità", "aplicabilidad"}
VALUE_HDR = {"value", "valeur", "wert", "wartość", "wartosc", "waarde", "valore", "valor"}
# the last non-numeric column of a WIDE table, in each observed language
WIDE_LEAD = {"category of illegal content", "category of incompatibility with the provider's terms and conditions",
             "category label", "category description", "scope", "champ d’application",
             "description of the sub-category \"other\"", "zakres", "wertebereich"}

APPLIC_ALL = ("all", "tous", "toutes", "alle", "wszystkie", "todos", "tutti")
APPLIC_VLOP = ("only for vlop", "nur für vlop", "nur fur vlop",
               "uniquement pour les fournisseurs d", "wyłącznie w przypadku bardzo duż",
               "wylacznie w przypadku bardzo duz")
APPLIC_HOST = ("only for providers of hosting", "uniquement pour les fournisseurs de services d")
APPLIC_PLAT = ("only for providers of online platform", "uniquement pour les fournisseurs de plateformes")
NULLISH = {"", "-", "--", "n/a", "na", "n.a.", "nd", "n.d.", "not applicable", "none", "null",
           "k.a.", "keine angabe", "brak", "brak danych", "sans objet", "s.o.", "nie dotyczy", "no aplica"}
PLACEHOLDER = ("YYYY-MM-DD", "JJJJ-MM-TT", "AAAA-MM-JJ", "RRRR-MM-DD", "DD/MM/YYYY", "JJ/MM/AAAA")


def find_header(rows, limit=6):
    for i, r in enumerate(rows[:limit]):
        cells = {c.strip().lower() for c in r}
        if cells & APPLIC_HDR or cells & VALUE_HDR or "category label" in cells \
           or any(c.startswith("category of ") for c in cells):
            return i, [c.strip().lower() for c in r]
    return None, None


def applic_class(cell):
    c = cell.strip().lower()
    if not c:
        return "UNMARKED"
    for pref, name in ((APPLIC_VLOP, "VLOP_ONLY"), (APPLIC_HOST, "HOSTING"), (APPLIC_PLAT, "PLATFORM")):
        if any(c.startswith(p) for p in pref):
            return name
    if c.startswith(("only for vlops and vlose", "nur für vlops und vlose")):
        return "VLOP_ONLY"
    if any(c == p or c.startswith(p) for p in APPLIC_ALL):
        return "ALL"
    return "FREETEXT"


def scan(path, shape):
    if not os.path.exists(path):
        return None
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as fh:
        rows = list(csv.reader(fh))
    hi, hdr = find_header(rows)
    if hdr is None:
        return dict(parse="NO_HEADER", rows=[])
    ai = next((hdr.index(h) for h in hdr if h in APPLIC_HDR), None)
    vi = next((hdr.index(h) for h in hdr if h in VALUE_HDR), None)
    # WIDE: figures start after the last lead column
    lead = max([i for i, h in enumerate(hdr)
                if h in WIDE_LEAD or h.startswith("category of ")
                or h.startswith("description of the sub-category")] or [-1])
    out = []
    for r in rows[hi + 1:]:
        if not any(c.strip() for c in r):
            continue
        ap = applic_class(r[ai]) if ai is not None and ai < len(r) else "NOCOL"
        if shape == "LONG":
            val = r[vi].strip() if vi is not None and vi < len(r) else None
            supplied = val is not None and val.lower() not in NULLISH
            ncells = 1 if val is not None else 0
        else:
            cells = [c.strip() for c in r[lead + 1:]] if lead >= 0 else []
            supplied = any(c and c.lower() not in NULLISH for c in cells)
            ncells = len(cells)
        out.append(dict(ap=ap, supplied=supplied, ncells=ncells,
                        placeholder=any(t in " ".join(r) for t in PLACEHOLDER)))
    return dict(parse="OK", rows=out, shape=shape, header_row=hi,
                value_col=(vi is not None), lead_col=lead)


def main():
    root, vlop_path = sys.argv[1], sys.argv[2]
    out = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    designated = {s["service"].strip().lower()
                  for s in json.load(open(vlop_path))["coverage"]["services"]}
    VLOP_MAP = {"linkedin", "pinterest", "wikipedia", "reddit", "roblox"}
    assert VLOP_MAP <= designated, VLOP_MAP - designated

    filers = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)))
    res = {f: {s: scan(os.path.join(root, f, s + ".csv"), "LONG" if s in LONG else "WIDE")
               for s in SECTIONS} for f in filers}

    print(f"filers {len(filers)}  sections {len(SECTIONS)}  "
          f"(LONG {len(LONG)} / WIDE {len(WIDE)})")
    print()
    print("=== applicability-gated blank rate, rows marked ALL, shape-aware ===")
    h = f"{'section':28} {'shape':5} {'ALL rows':>9} {'supplied':>9} {'blank':>7} {'blank%':>8}"
    print(h); print("-" * len(h))
    rank = []
    for s in SECTIONS:
        tot = sup = 0
        for f in filers:
            for r in (res[f][s]["rows"] if res[f][s] else []):
                if r["ap"] == "ALL":
                    tot += 1; sup += bool(r["supplied"])
        pct = 100 * (tot - sup) / tot if tot else None
        rank.append((pct, s, tot, sup))
        shape = "LONG" if s in LONG else "WIDE"
        print(f"{s:28} {shape:5} {tot:9} {sup:9} {tot-sup:7} "
              f"{(f'{pct:7.1f}%' if pct is not None else '     n/a')}")

    print()
    print("=== honest emptiness ranking (applicable rows only) ===")
    scored = [x for x in rank if x[0] is not None]
    for i, (p, s, t, u) in enumerate(sorted(scored, key=lambda x: -x[0]), 1):
        print(f"{i:2}. {s:28} {p:6.1f}%  ({t-u}/{t} applicable rows blank)")
    for p, s, t, u in rank:
        if p is None:
            print(f" --  {s:28}  NO row marked ALL — section is applicability-restricted "
                  f"or has no Applicability column")

    print()
    print("=== the gate that matters: VLOP-only rows, scored only against designated VLOPs ===")
    for s in ["08_automated_means", "09_human_resources", "10_AMAR", "11_qualitative"]:
        print(f"  {s}")
        for f in sorted(VLOP_MAP):
            rs = [r for r in (res[f][s]["rows"] if res[f][s] else []) if r["ap"] == "VLOP_ONLY"]
            n = sum(1 for r in rs if r["supplied"])
            if rs:
                print(f"     {f:11} {n:3}/{len(rs):3} supplied   "
                      f"{'ANSWERS' if n else '*** BLANK ***'}")
            else:
                print(f"     {f:11}   — no VLOP-only row in this filer's copy")
        nd = [f for f in filers if f not in VLOP_MAP
              and any(r["ap"] == "VLOP_ONLY" and r["supplied"]
                      for r in (res[f][s]["rows"] if res[f][s] else []))]
        print(f"     non-designated filers answering it: {len(nd)}"
              f"{' -> ' + ', '.join(nd) if nd else ''}")
    if out:
        json.dump({f: {s: (res[f][s] and {k: v for k, v in res[f][s].items() if k != 'rows'})
                       for s in SECTIONS} for f in filers}, open(out, "w"), indent=1)
        print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
