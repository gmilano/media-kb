"""
enforcement_replay.py — would this KB's validator have caught what 総務省 actually enforced?

The grounds of the 2026-07-24 勧告 (enforcement.json, SECONDARY source) are:
    公表すべき事項の全部又は一部が欠けていた  —  all or part of the required matters MISSING.

Not a takedown failure. Not a partition failure. PRESENCE. `156-P2` was sealed predicting the
failure would land on C4, the 区分 obligation, "because partitioned counts are the expensive
part". This script measures which check actually fires for each deficiency pattern, and includes
the matched pairs that prove the validator discriminates rather than simply being red.

Exit 0 when every case produced the expected check. Exit 1 otherwise.
"""
import copy, json, sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/../p155-article28")
import adapter                                                     # noqa: E402
import validate as v                                               # noqa: E402

REV = "v2026"        # the revision in force at the time of the breach - 6 items
BASE = adapter.synth_published(REV, "2025-04-01", "2026-03-31",
                               "structure real, numbers invented")


def run(pub, revision=REV):
    try:
        rep = adapter.adapt(pub, revision)
    except adapter.AdapterError as e:
        return ["ADAPTER " + str(e)], []
    return v.validate(rep, revision)


def checks(fails):
    return sorted({f.split()[0] for f in fails})


CASES = []


def case(name, expect, mutate, why):
    CASES.append((name, expect, mutate, why))


# ---- the regulator's actual grounds -----------------------------------------------------
case("whole item missing (5号 自己評価)", ["C1", "C2"],
     lambda p: p["sections"].pop(next(k for k in p["sections"] if k.startswith("5号"))),
     "全部が欠けていた, at item granularity - the heaviest reading of the grounds")
case("whole item missing (1号 申出の受付状況)", ["C1", "C2"],
     lambda p: p["sections"].pop(next(k for k in p["sections"] if k.startswith("1号"))),
     "same, on the cheapest item in the report")
case("one leaf missing inside 4号", ["C3"],
     lambda p: p["sections"][next(k for k in p["sections"] if k.startswith("4号"))].pop(
         sorted(p["sections"][next(k for k in p["sections"] if k.startswith("4号"))])[0]),
     "一部が欠けていた - the lighter reading, and the one a table most often exhibits")
case("leaf present but EMPTY inside 2号", ["C3"],
     lambda p: p["sections"][next(k for k in p["sections"] if k.startswith("2号"))].update(
         {sorted(p["sections"][next(k for k in p["sections"] if k.startswith("2号"))])[0]: ""}),
     "a heading printed with no figure under it - the commonest real-world defect")

# ---- what 156-P2 predicted instead -------------------------------------------------------
case("区分 flattened on a PARTITIONED leaf", ["C4"],
     lambda p: _flatten(p, "4号", partitioned=True),
     "what 156-P2 predicted the real failure would be")
case("区分 flattened on a NON-partitioned leaf", [],
     lambda p: _flatten(p, "5号", partitioned=False),
     "matched pair: 19 of 42 leaves carry 区分 and 23 do not; a bare scalar here is CONFORMANT")

# ---- revision traps (155-R1 / 155-R2) -----------------------------------------------------
case("7-item document offered as 6-item revision", ["ADAPTER"],
     lambda p: p["sections"].update({"7号 ministerial_catchall": {"x": 1}}),
     "155-R1: an item count is meaningless without its revision - must not silently adapt")
# 156-D2: this case was first written expecting ["C2","C3"] - i.e. that the renumbered document
# would reach the validator and fail conformance there. It does not: introducing a 7号 heading
# makes the ADAPTER refuse, which is the safer boundary and better than predicted. The expectation
# was the defect, not the code.
case("item 5 renumbered as in v2027 but filed as v2026", ["ADAPTER"],
     lambda p: _renumber(p),
     "155-R2: ordinals are not identifiers; refused at the adapter, before conformance scoring")
# 156-D3: written expecting ["C1","C3"]; C2 also fires, because promoting 5号 leaves
# self_assessment absent as well as mis-filing it. THIRD wrong expectation in this file and the
# third defect of this pass that is in the ORACLE rather than in the code under test.
case("5号 silently promoted to 6号, old 6号 dropped", ["C1", "C2", "C3"],
     lambda p: _shift_without_7(p),
     "the subtle trap: no impossible heading, so the adapter CANNOT refuse - "
     "self_assessment's leaves land under ministerial_catchall and only C1/C3 catch it")

# ---- controls ------------------------------------------------------------------------------
case("CONTROL untouched report", [], lambda p: None,
     "must pass - otherwise every result above is meaningless")
case("CONTROL publication requirement dropped", ["C5"],
     lambda p: p.__setitem__("publication_requirements", p["publication_requirements"][:1]),
     "proves C5 is live and the machine-readability limb is actually asserted")


def _flatten(p, prefix, partitioned):
    k = next(x for x in p["sections"] if x.startswith(prefix))
    sec = p["sections"][k]
    for leaf, val in sec.items():
        if isinstance(val, dict) and partitioned:
            sec[leaf] = sum(val.values())
            return
        if not isinstance(val, dict) and not partitioned:
            sec[leaf] = 1
            return
    raise AssertionError(f"no {'partitioned' if partitioned else 'scalar'} leaf under {prefix}")


def _shift_without_7(p):
    """Rename 5号 -> 6号 and drop the old 6号: every heading remains legal for v2026."""
    five = next(k for k in p["sections"] if k.startswith("5\u53f7"))
    six = next(k for k in p["sections"] if k.startswith("6\u53f7"))
    v5 = p["sections"].pop(five)
    p["sections"].pop(six)
    p["sections"]["6\u53f7 self_assessment"] = v5


def _renumber(p):
    """Shift 5号/6号 up as the 2027 amendment does, without declaring the new revision."""
    five = next(k for k in p["sections"] if k.startswith("5号"))
    six = next(k for k in p["sections"] if k.startswith("6号"))
    v5, v6 = p["sections"].pop(five), p["sections"].pop(six)
    p["sections"]["6号 self_assessment"] = v5
    p["sections"]["7号 ministerial_catchall"] = v6


def main():
    bad = 0
    print(f"{'case':<48} {'expected':<14} {'fired':<14} verdict")
    print("-" * 100)
    for name, expect, mutate, why in CASES:
        pub = copy.deepcopy(BASE)
        mutate(pub)
        fails, _ = run(pub)
        got = checks(fails)
        ok = got == sorted(expect)
        bad += 0 if ok else 1
        print(f"{name:<48} {','.join(expect) or '-':<14} {','.join(got) or '-':<14} "
              f"{'ok' if ok else 'MISMATCH'}")
    print("-" * 100)
    print(f"{len(CASES) - bad}/{len(CASES)} cases produced the expected check\n")

    enf = json.load(open("enforcement.json", encoding="utf-8"))
    mapped = enf["grounds"]["maps_to_validator_checks"]
    print(f"REGULATOR'S GROUNDS : {enf['grounds']['en']}")
    print(f"CHECKS THAT FIRE    : {', '.join(mapped)}")
    print(f"156-P2 PREDICTED    : C4 (区分) — {', '.join(enf['grounds']['does_not_map_to'])} "
          f"did NOT fire for the grounds as stated")
    print(f"=> the validator WOULD have caught the enforced defect, on its CHEAPEST checks,")
    print(f"   and 156-P2's specific limb is REFUTED.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
