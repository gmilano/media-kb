"""
validate_v2.py — Article 28 conformance, with 157-D2 repaired and the presence/substance
distinction made explicit.

    python3 -I validate_v2.py real_report_meta.json --revision v2026

p155's validate.py stays as shipped: it is the historical instrument and three passes of
findings are keyed to its output. This file supersedes it. What changed, and why:

  C5  REPAIRED (157-D2). p155 checked that each publication-method requirement was NAMED.
      It never looked at `met`. Verified three ways in pass 157: both limbs asserted with
      met=False -> 0 failures; the `met` key removed entirely -> 0 failures; one limb deleted
      -> 1 failure. A provider could therefore state in terms that it does not satisfy the
      machine-readability mandate and still clear the check. C5 now fails on met=False and on
      a missing `met` key, separately, because the two are different defects: one is a
      confession and the other is silence.

  C7  NEW — machine-readability is decided by the ARTEFACT, not by the assertion. The second
      limb of 施行規則 art.18 para 1 requires the publication be readable by electronic data
      processing. `source_format: pdf` cannot satisfy it, whatever the report asserts. This is
      the one defect visible from the file extension, and p155's validator was silent on it.

  C8  NEW — SUBSTANCE, not presence (157-R4, generalised). A leaf whose name promises a COUNT
      must carry a number somewhere in its value tree. Measured consequence: Meta's
      `japanese_reading_reviewers_count_and_training` supplies the training and sets the count
      to null, and p155's C3 passes it because the key exists and the value is non-empty.

  C9  NEW — PARTITION COMPLETENESS. p155's C4 fails a partitioned leaf only when it is a bare
      scalar: it tests that a breakdown EXISTS, never that it is COMPLETE. A filer may merge
      two statutory categories, say so in a footnote, and clear C4. C9 reports every partition
      the document itself declares incomplete, and every leaf whose `covers` field admits it
      carries only part of what the leaf names.

C9 and C8 are reported as DEFICIENCIES, counted separately from FAILURES: they are not
grounds the regulator has published (the 勧告 of 2026-07-24 was 公表すべき事項の全部又は一部が
欠けていた — matters missing). Conflating them would overstate exposure. Keeping them separate
is what lets a client be told "this is what you are liable for, and this is what you will be
asked about next".
"""
import argparse, json, sys, os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "p155-article28"))
import schema_art28 as s

MACHINE_READABLE_LIMB = "電子情報処理組織により判読できるものであること"
NON_MACHINE_READABLE_FORMATS = {"pdf", "print", "scan", "image", "html-prose"}


def _numbers_in(v):
    """Any int/float anywhere in the value tree. bool is not a number here."""
    if isinstance(v, bool):
        return False
    if isinstance(v, (int, float)):
        return True
    if isinstance(v, dict):
        return any(_numbers_in(x) for x in v.values())
    if isinstance(v, (list, tuple)):
        return any(_numbers_in(x) for x in v)
    if isinstance(v, str):
        return any(ch.isdigit() for ch in v)
    return False


def validate(rep, revision):
    fails, defic, notes = [], [], []
    meta = s.REVISIONS[revision]
    items = s.items_for(revision)

    # ---- C1 / C2 / C3 / C4: unchanged from p155, deliberately. Three passes of findings
    # are keyed to these numbers and changing them would silently restate history.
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
                continue
            if data[leaf] in (None, "", {}, []):
                fails.append(f"C3 {k}: empty leaf {leaf}")
                continue
            v = data[leaf]
            # ---- C8 substance: a leaf that promises a count must carry one.
            if "count" in leaf and not _numbers_in(v):
                defic.append(f"C8 {k}.{leaf}: the leaf names a COUNT and the value carries no "
                             f"number — present under C3, unsatisfied in substance")
            if isinstance(v, dict) and "count" in v and v["count"] in (None, "", {}, []):
                defic.append(f"C8 {k}.{leaf}: explicit count is null while the sibling "
                             f"description is supplied — C3 passes it")
            # ---- C9 partition completeness
            if isinstance(v, dict) and v.get("covers"):
                defic.append(f"C9 {k}.{leaf}: supplies only part of what the leaf names "
                             f"({v['covers']})")
        for leaf in spec.get("partitioned_leaves", set()):
            v = data.get(leaf)
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                fails.append(f"C4 {k}.{leaf}: bare scalar where 施行規則 art.18 "
                             f"requires partition by {'/'.join(spec['partition'])}")

    for dotted, reasons in (rep.get("declared_partition_defects") or {}).items():
        for r in reasons:
            defic.append(f"C9 {dotted}: partition declared and not delivered — {r}")

    # ---- C5, repaired.
    want = {r["ja"] for r in s.PUBLICATION_REQUIREMENTS["requirements"]}
    have = {r.get("ja"): r for r in rep.get("publication_requirements", [])}
    for req in want:
        if req not in have:
            fails.append(f"C5 publication requirement not asserted: {req}")
            continue
        r = have[req]
        if "met" not in r:
            fails.append(f"C5 publication requirement asserted without a `met` value: {req} "
                         f"— silence is not compliance (157-D2)")
        elif r["met"] is not True:
            fails.append(f"C5 publication requirement asserted and NOT MET: {req} "
                         f"— the filer's own value is met={r['met']!r}")
    if not rep.get("publication_deadline_computed"):
        fails.append("C5 no computed publication deadline")

    # ---- C6 machine-readability of the structure under test
    try:
        json.loads(json.dumps(rep, ensure_ascii=False))
    except Exception as e:                                    # pragma: no cover
        fails.append(f"C6 not machine-readable: {e}")

    # ---- C7 machine-readability of the PUBLISHED ARTEFACT
    fmt = (rep.get("source_format") or "").lower()
    if fmt in NON_MACHINE_READABLE_FORMATS:
        fails.append(f"C7 published artefact is `{fmt}`: cannot satisfy "
                     f"{MACHINE_READABLE_LIMB} — decided by the artefact, not by the assertion")
    elif not fmt:
        defic.append("C7 no source_format declared: machine-readability of the published "
                     "artefact cannot be decided")
    return fails, defic, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--revision", default="v2026", choices=list(s.REVISIONS))
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    try:
        rep = json.load(open(a.report, encoding="utf-8"))
    except Exception as e:
        print(f"cannot read {a.report}: {e}")
        return 2
    fails, defic, notes = validate(rep, a.revision)
    if not a.quiet:
        for n in notes:
            print("  NOTE   ", n)
        for f in fails:
            print("  FAIL   ", f)
        for d in defic:
            print("  DEFIC  ", d)
        print(f"{os.path.basename(a.report)} [{a.revision}]: {len(fails)} failure(s), "
              f"{len(defic)} deficiency(ies), {len(notes)} note(s) -> "
              f"{'CONFORMANT' if not fails else 'NOT CONFORMANT'}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
