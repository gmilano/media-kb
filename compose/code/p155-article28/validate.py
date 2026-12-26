"""
validate.py — fail a report that is not Article 28 conformant.

  python3 -I validate.py report_v2027.json --revision v2027

Checks, in order:
  C1 statutory item COUNT matches the revision
  C2 every item present, at the revision's ordinal, keyed by statute cross-reference
  C3 every expected leaf present and non-empty  (the item with no implementing
     specification is exempt and reported as UNSPECIFIED, not as a pass)
  C4 partitioned (区分) fields are mappings, not bare scalars
  C5 both publication-method requirements asserted (施行規則 art.18 para 1)
  C6 the report is machine-readable: it round-trips through a JSON parser (para 1 item 2)

Exit 0 = conformant. Exit 1 = at least one failure. Exit 2 = could not read.
"""
import argparse, json, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import schema_art28 as s

def validate(rep, revision):
    fails, notes = [], []
    meta = s.REVISIONS[revision]
    items = s.items_for(revision)

    if rep.get("statutory_item_count") != meta["item_count"]:
        fails.append(f"C1 item count: report says {rep.get('statutory_item_count')}, "
                     f"{revision} requires {meta['item_count']}")
    if len(rep.get("items", [])) != meta["item_count"]:
        fails.append(f"C1 items present: {len(rep.get('items', []))} != {meta['item_count']}")

    by_key = {i.get("key"): i for i in rep.get("items", [])}
    for spec in items:
        k = spec["key"]
        got = by_key.get(k)
        if got is None:
            fails.append(f"C2 missing item {k} (ordinal {spec['ordinal'][revision]})")
            continue
        if got.get("ordinal") != spec["ordinal"][revision]:
            fails.append(f"C2 {k}: ordinal {got.get('ordinal')} != "
                         f"{spec['ordinal'][revision]} for {revision}")
        if got.get("statute_cite") != spec["statute_cite"]:
            fails.append(f"C2 {k}: statute_cite drifted")

        if spec.get("unspecified"):
            notes.append(f"C3 {k}: UNSPECIFIED — no implementing paragraph in 施行規則 art.18; "
                         f"not scored as conformant")
            continue
        data = got.get("data") or {}
        for leaf in spec["leaves"]:
            if leaf not in data:
                fails.append(f"C3 {k}: missing leaf {leaf}")
            elif data[leaf] in (None, "", {}, []):
                fails.append(f"C3 {k}: empty leaf {leaf}")
        # C4 is PER SUB-ITEM. 施行規則 art.18 attaches 区分 to individual sub-items, not to
        # the item as a whole: 19 of 42 leaves carry it, 23 do not. Applying it item-wide
        # fails a conformant report — see INSTRUMENT DEFECT 155-D3 in README.md.
        for leaf in spec.get("partitioned_leaves", set()):
            v = data.get(leaf)
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                fails.append(f"C4 {k}.{leaf}: bare scalar where 施行規則 art.18 "
                             f"requires partition by {'/'.join(spec['partition'])}")

    want = {r["ja"] for r in s.PUBLICATION_REQUIREMENTS["requirements"]}
    have = {r.get("ja") for r in rep.get("publication_requirements", [])}
    for miss in want - have:
        fails.append(f"C5 publication requirement not asserted: {miss}")
    if not rep.get("publication_deadline_computed"):
        fails.append("C5 no computed publication deadline")

    try:
        json.loads(json.dumps(rep, ensure_ascii=False))
    except Exception as e:                                    # pragma: no cover
        fails.append(f"C6 not machine-readable: {e}")
    return fails, notes

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--revision", default="v2027", choices=list(s.REVISIONS))
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    try:
        rep = json.load(open(a.report, encoding="utf-8"))
    except Exception as e:
        print(f"cannot read {a.report}: {e}")
        return 2
    fails, notes = validate(rep, a.revision)
    if not a.quiet:
        for n in notes:
            print("  NOTE   ", n)
        for f in fails:
            print("  FAIL   ", f)
        print(f"{a.report} [{a.revision}]: {len(fails)} failure(s), {len(notes)} note(s) "
              f"-> {'CONFORMANT' if not fails else 'NOT CONFORMANT'}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
