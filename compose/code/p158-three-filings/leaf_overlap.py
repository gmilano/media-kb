"""
leaf_overlap.py — do three real Article 28 filings converge on a common shape?

    python3 -I leaf_overlap.py real_report_youtube.json real_report_meta.json real_report_lycorp.json

THE QUESTION. Japan has not yet mandated a serialisation: the 統一的な公表様式 announced
2026-12-15 fixes a field set and a layout, and the 告示 is expected early 2027. Until it issues,
every filer builds its own shape. If three filings nevertheless supply the same leaves in the same
FORM, a de-facto standard is emerging and a generator can be built against it. If they do not, the
product is a mapping service per client and not a schema.

WHAT "COMMON FORM" MEANS HERE, stated before it is measured, because a loose definition would
answer the question by itself:
  * STRICT  — all three supply the leaf AND all three carry at least one number. Only this
              makes a leaf comparable across filers.
  * LOOSE   — all three supply the leaf in any form, prose included.
Both are printed. Neither is allowed to stand in for the other.
"""
import json, sys, os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "p155-article28"))
import schema_art28 as s


def numeric(v):
    if isinstance(v, bool):
        return False
    if isinstance(v, (int, float)):
        return True
    if isinstance(v, dict):
        return any(numeric(x) for x in v.values())
    if isinstance(v, (list, tuple)):
        return any(numeric(x) for x in v)
    if isinstance(v, str):
        return any(ch.isdigit() for ch in v)
    return False


def leaves_of(rep):
    out = {}
    for item in rep.get("items", []):
        for leaf, v in (item.get("data") or {}).items():
            out[f"{item['key']}.{leaf}"] = v
    return out


def main(paths):
    reps, names = [], []
    for p in paths:
        r = json.load(open(p, encoding="utf-8"))
        reps.append(leaves_of(r))
        names.append(r.get("provider", os.path.basename(p)))

    allleaves = []
    for spec in s.items_for("v2026"):
        if spec.get("unspecified"):
            continue
        for leaf in spec["leaves"]:
            allleaves.append(f"{spec['key']}.{leaf}")

    w = max(len(x) for x in allleaves) + 2
    print(f"{'leaf (42 scored, v2026)':{w}}" + "".join(f"{n.split()[0][:12]:>14}" for n in names))
    print("-" * (w + 14 * len(names)))
    strict = loose = 0
    strict_list, loose_only = [], []
    for leaf in allleaves:
        cells, present, nums = "", 0, 0
        for r in reps:
            if leaf in r:
                present += 1
                isnum = numeric(r[leaf])
                nums += 1 if isnum else 0
                cells += f"{('NUM' if isnum else 'prose'):>14}"
            else:
                cells += f"{'--':>14}"
        print(f"{leaf:{w}}{cells}")
        if present == len(reps):
            loose += 1
            if nums == len(reps):
                strict += 1
                strict_list.append(leaf)
            else:
                loose_only.append(leaf)
    print("-" * (w + 14 * len(names)))
    print(f"{'supplied by ALL THREE (loose)':{w}}{loose:>14} of {len(allleaves)}")
    print(f"{'...and numeric in all three (STRICT)':{w}}{strict:>14} of {len(allleaves)}")
    print()
    if strict_list:
        print("COMMON FORM (strict) — the leaves a generator could target today:")
        for x in strict_list:
            print("  *", x)
    if loose_only:
        print("\nSupplied by all three but NOT comparable (prose in at least one):")
        for x in loose_only:
            print("  *", x)
    print()
    for n, r in zip(names, reps):
        print(f"{n}: {len(r)} of {len(allleaves)} leaves supplied")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["real_report_youtube.json", "real_report_meta.json",
                                   "real_report_lycorp.json"]))
