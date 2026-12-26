#!/usr/bin/env python3
"""p159 — five-state population census over the EU harmonised 11-section workbook.

Sealed failure condition for pass 159: an emptiness ranking built on `wc -c` is not
admissible. A section file can be (1) absent, (2) zero bytes, (3) header only,
(4) present with data rows in which NO cell of the Value column is supplied -- the
mandated template ships pre-filled placeholder rows -- or (5) genuinely populated.
States 1-4 all read as "populated" to a byte count, and states 1-3 all read as
"populated" to a data-row count that does not look inside the row.

Usage: python3 -I census_sections.py <extracted-dir> [--json out.json]
"""
import csv, json, os, sys

SECTIONS = [
    "01_report_identification", "02_categories_names", "03_member_states_orders",
    "04_notices", "05_own_initiative_illegal", "06_own_initiative_TC",
    "07_appeals_and_recidivism", "08_automated_means", "09_human_resources",
    "10_AMAR", "11_qualitative",
]
# a cell that is present but carries no figure
NULLISH = {"", "-", "--", "n/a", "na", "n.a.", "not applicable", "none", "null"}
# the template's own placeholder period, shipped pre-filled in the blank workbook
PLACEHOLDER_TOKENS = ("YYYY-MM-DD", "DD/MM/YYYY", "<", "XXX")


def classify(path):
    """-> (state, bytes, data_rows, supplied_rows, nullish_rows, placeholder_rows)"""
    if not os.path.exists(path):
        return ("ABSENT", 0, 0, 0, 0, 0)
    nbytes = os.path.getsize(path)
    if nbytes == 0:
        return ("ZERO_BYTES", 0, 0, 0, 0, 0)
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as fh:
        rows = list(csv.reader(fh))
    if not rows:
        return ("ZERO_BYTES", nbytes, 0, 0, 0, 0)
    header = [h.strip().lower() for h in rows[0]]
    body = [r for r in rows[1:] if any(c.strip() for c in r)]
    if not body:
        return ("HEADER_ONLY", nbytes, 0, 0, 0, 0)
    try:
        vcol = header.index("value")
    except ValueError:
        vcol = None
    supplied = nullish = placeholder = 0
    for r in body:
        cells = r if vcol is None else ([r[vcol]] if vcol < len(r) else [""])
        val = " ".join(c.strip() for c in cells).strip()
        if any(t in " ".join(r) for t in PLACEHOLDER_TOKENS):
            placeholder += 1
        if val.lower() in NULLISH:
            nullish += 1
        else:
            supplied += 1
    state = "POPULATED" if supplied else "TEMPLATE_ONLY"
    return (state, nbytes, len(body), supplied, nullish, placeholder)


def main():
    root = sys.argv[1]
    out = None
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
    filers = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)))
    table = {}
    for f in filers:
        table[f] = {}
        for s in SECTIONS:
            st, nb, dr, sup, nul, ph = classify(os.path.join(root, f, s + ".csv"))
            table[f][s] = dict(state=st, bytes=nb, data_rows=dr,
                               supplied_rows=sup, nullish_rows=nul, placeholder_rows=ph)

    print(f"filers: {len(filers)}   sections: {len(SECTIONS)}   cells: {len(filers)*len(SECTIONS)}")
    print()
    print("=== state counts per section (NOT-POPULATED is states 1-4) ===")
    hdr = f"{'section':28} {'POP':>5} {'TMPL':>5} {'HDR':>4} {'ZERO':>5} {'ABS':>4} {'notpop':>7} {'notpop%':>8}"
    print(hdr); print("-" * len(hdr))
    rank = []
    for s in SECTIONS:
        c = {k: 0 for k in ("POPULATED", "TEMPLATE_ONLY", "HEADER_ONLY", "ZERO_BYTES", "ABSENT")}
        for f in filers:
            c[table[f][s]["state"]] += 1
        notpop = len(filers) - c["POPULATED"]
        rank.append((notpop, s))
        print(f"{s:28} {c['POPULATED']:5} {c['TEMPLATE_ONLY']:5} {c['HEADER_ONLY']:4} "
              f"{c['ZERO_BYTES']:5} {c['ABSENT']:4} {notpop:7} {100*notpop/len(filers):7.1f}%")
    print()
    print("=== emptiness ranking (most not-populated first) ===")
    for i, (n, s) in enumerate(sorted(rank, reverse=True), 1):
        print(f"{i:2}. {s:28} {n:3} / {len(filers)}  ({100*n/len(filers):.1f}%)")

    # 159-P1a: filers leaving at least one of 08 / 09 not populated
    k = [f for f in filers
         if table[f]["08_automated_means"]["state"] != "POPULATED"
         or table[f]["09_human_resources"]["state"] != "POPULATED"]
    print()
    print(f"=== 159-P1a: filers with >=1 of 08/09 NOT populated: {len(k)}/{len(filers)} "
          f"= {100*len(k)/len(filers):.1f}% ===")
    print("   " + ", ".join(k) if k else "   (none)")

    # the control arm: what a byte count alone would have said
    print()
    print("=== CONTROL: byte-count-only verdict vs five-state verdict ===")
    dis = 0
    for f in filers:
        for s in SECTIONS:
            cell = table[f][s]
            byte_says_pop = cell["bytes"] > 0
            if byte_says_pop and cell["state"] != "POPULATED":
                dis += 1
    print(f"cells where bytes>0 but NOT populated (byte count overstates): {dis}")
    if out:
        json.dump(table, open(out, "w"), indent=1, sort_keys=True)
        print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
