"""
renumber_check.py — does the Enforcement Regulation still point at the right statutory items
after 2027-03-01?

施行規則 (令和四年総務省令第三十九号) art.18, as of its 2026-05-27 revision
(504M60000008039_20260527_508M60000008070), cites 法第二十八条第一号 .. 第六号 and
cites 第七号 ZERO times. Measured this pass directly from the XML.

The Act gains a SEVENTH item on 2027-03-01, inserted at position 5. So the ordinance's
cross-references are correct for the SIX-item Act and must be checked against the SEVEN-item one.

Run:  python3 -I renumber_check.py
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import schema_art28 as s

# What the ordinance asserts, verbatim, paragraph -> the statutory item number it names.
# Transcribed from the 2026-05-27 XML; counts verified: 一..六 appear once each, 七 zero times.
ORDINANCE_CITES = {
    2: 1,   # 法第二十八条第一号に掲げる事項は…
    3: 2,   # 法第二十八条第二号に掲げる事項は…
    4: 3,   # 法第二十八条第三号に掲げる事項は…
    5: 4,   # 法第二十八条第四号に規定する送信防止措置の実施状況は…
    6: 5,   # 法第二十八条第五号に規定する評価を実施するに当たっては…
    7: 6,   # 法第二十八条第六号の総務省令で定める事項は…
}
ORDINANCE_REVISION = "504M60000008039_20260527_508M60000008070"


def check(revision, cites=None):
    """For each ordinance paragraph, does the item it NAMES match the item it MEANS?"""
    cites = ORDINANCE_CITES if cites is None else cites
    by_para = {i["ordinance_para"]: i for i in s.ITEMS if i["ordinance_para"] is not None}
    rows, bad = [], 0
    for para, named_ordinal in sorted(cites.items()):
        item = by_para[para]
        actual = item["ordinal"].get(revision)
        ok = (actual == named_ordinal)
        if not ok:
            bad += 1
        rows.append((para, named_ordinal, actual, item["key"], ok))
    return rows, bad


def unspecified(revision):
    return [i for i in s.items_for(revision) if i.get("unspecified")]


def main():
    print(f"ordinance revision under test: {ORDINANCE_REVISION}")
    print(f"ordinance paragraphs citing an Article 28 item: {len(ORDINANCE_CITES)}")
    print(f"ordinance references to 法第二十八条第七号: 0 (measured)\n")

    exit_code = 0
    for rev in ("v2026", "v2027"):
        meta = s.REVISIONS[rev]
        rows, bad = check(rev)
        print(f"=== Act revision {rev}  ({meta['law_revision_id']}, "
              f"items={meta['item_count']}, from {meta['in_force_from']})")
        print(f"{'ord.para':>9} {'names item':>11} {'actual item':>12}  {'key':30s} verdict")
        for para, named, actual, key, ok in rows:
            print(f"{para:>9} {named:>11} {str(actual):>12}  {key:30s} "
                  f"{'ok' if ok else 'MISMATCH'}")
        uns = unspecified(rev)
        print(f"  mismatched cross-references: {bad}")
        print(f"  statutory items with NO implementing paragraph: "
              f"{len(uns)}" + (f"  -> {[u['key'] for u in uns]}" if uns else ""))
        if bad or uns:
            exit_code = 1
        print()

    # CONTROL: the check must be capable of returning clean. Re-run v2027 against a
    # hypothetical repaired ordinance, to prove the instrument is not simply always-red.
    print("=== CONTROL: same checker, hypothetically repaired ordinance (paras 6,7 -> items 6,7)")
    repaired = {**ORDINANCE_CITES, 6: 6, 7: 7}
    rows, bad = check("v2027", cites=repaired)
    print(f"  mismatched cross-references under repair: {bad}"
          f"   ({'checker CAN return clean' if bad == 0 else 'CHECKER IS BROKEN — always red'})")
    # the control's own falsifier: it must still flag the unspecified item
    print(f"  but item 5 remains unspecified even after repair: "
          f"{[u['key'] for u in unspecified('v2027')]}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())

# ---------------------------------------------------------------------------
# INSTRUMENT DEFECT 155-D1, recorded here rather than silently fixed.
# The control was first written as `global ORDINANCE_CITES` inside main() AFTER the
# module-level dict had already been read in main()'s body -> SyntaxError, caught by the
# interpreter before any result was produced. Rewritten to pass `cites` as a parameter,
# which is also the only form in which the control is honest: mutating module state and
# restoring it would have left the checker's clean run and its red run sharing a variable.
# ---------------------------------------------------------------------------
