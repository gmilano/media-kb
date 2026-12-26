"""
adapter.py — turn an AS-PUBLISHED Article 28 report into the keyed shape validate.py reads.

Why this exists. Pass 155's scorecard called validating its own synthetic output "the weakest
possible test", and `156-P2a` was sealed predicting that a real report cannot reach the validator
without a transcription step. It cannot. A published report is a DOCUMENT: Japanese headings in
statutory order, numbers in a table, no keys, no cross-references, no revision marker. The
validator reads a mapping keyed by statutory cross-reference, because `155-R2` established that
item ORDINALS are not stable identifiers. Those two shapes are not the same shape.

This module is the bridge, and it is deliberately the fragile half of this pass:

    published shape   --adapt()-->   keyed report   --validate.py-->   verdict

Heading -> key mapping is by the statutory item NUMBER written in the heading (1号, 2号, ...),
resolved THROUGH the revision, never by ordinal position in the document and never by matching
the prose of the heading. A document that lists its items out of order still adapts correctly;
a document published under the wrong revision does not silently adapt, it raises.
"""
import datetime, json, re, sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/../p155-article28")
import schema_art28 as s                                           # noqa: E402

ITEM_NO = {1: "\u4e00", 2: "\u4e8c", 3: "\u4e09", 4: "\u56db", 5: "\u4e94", 6: "\u516d", 7: "\u4e03"}


class AdapterError(Exception):
    pass


def _ordinal_from_heading(h):
    """'4号 送信防止措置の実施状況' -> 4. Accepts arabic or kanji numerals."""
    m = re.match(r"\s*(\d+)\s*\u53f7", h)
    if m:
        return int(m.group(1))
    for n, k in ITEM_NO.items():
        if re.match(rf"\s*\u7b2c?{k}\s*\u53f7", h):
            return n
    raise AdapterError(f"no statutory item number in heading: {h!r}")


def adapt(published, revision):
    """published: {'publication_year': {...}, 'sections': {heading: payload}} -> keyed report."""
    specs = s.items_for(revision)
    by_ord = {spec["ordinal"][revision]: spec for spec in specs}
    seen, items = {}, []

    for heading, payload in published.get("sections", {}).items():
        n = _ordinal_from_heading(heading)
        if n not in by_ord:
            raise AdapterError(
                f"heading {heading!r} claims item {n}, which does not exist in {revision} "
                f"(it has {len(specs)} items) - wrong revision, or a renumbered document")
        if n in seen:
            raise AdapterError(f"item {n} appears twice: {seen[n]!r} and {heading!r}")
        seen[n] = heading
        spec = by_ord[n]
        items.append({
            "key": spec["key"],
            "ordinal": n,
            "statute_cite": spec["statute_cite"],
            "heading_as_published": heading,
            "data": {} if spec.get("unspecified") else (payload or {}),
        })

    items.sort(key=lambda i: i["ordinal"])
    py = published.get("publication_year", {})
    rep = {
        "revision": revision,
        "statutory_item_count": len(items),        # as PUBLISHED, not as required - C1 compares
        "publication_year": py,
        "items": items,
        "publication_requirements": published.get("publication_requirements", []),
        "publication_deadline": s.PUBLICATION_REQUIREMENTS["deadline"],
    }
    if py.get("end"):
        rep["publication_deadline_computed"] = _deadline(py["end"]).isoformat()
    return rep


def _deadline(period_end_iso):
    """\u6c11\u6cd5 143(2) INCLUDING the \u305f\u3060\u3057\u66f8 proviso - see deadline_external.py (156-D2)."""
    import calendar
    start = datetime.date.fromisoformat(period_end_iso) + datetime.timedelta(days=1)
    m = start.month + 2
    y = start.year + (m - 1) // 12
    m = (m - 1) % 12 + 1
    last = calendar.monthrange(y, m)[1]
    if start.day > last:
        return datetime.date(y, m, last)
    return datetime.date(y, m, start.day) - datetime.timedelta(days=1)


def synth_published(revision, year_start, year_end, note):
    """Build a STRUCTURALLY faithful published shape with SYNTHETIC numbers.

    The headings and the leaf names are real - they come from the Act and from 施行規則 art.18
    as read in pass 155. The NUMBERS are invented and must never be cited as any platform's
    figures: the real reports are PDFs on a host this environment cannot reach (156-G2).
    """
    out, n = {}, 0
    for spec in s.items_for(revision):
        heading = f"{spec['ordinal'][revision]}\u53f7 {spec['key']}"
        if spec.get("unspecified"):
            out[heading] = None
            continue
        payload = {}
        for leaf in spec["leaves"]:
            n += 1
            if leaf in spec.get("partitioned_leaves", set()):
                payload[leaf] = {p: 10 + n for p in spec["partition"]}
            else:
                payload[leaf] = 100 + n
        out[heading] = payload
    return {
        "_SYNTHETIC": note,
        "publication_year": {"start": year_start, "end": year_end},
        "publication_requirements": [
            {"ja": r["ja"]} for r in s.PUBLICATION_REQUIREMENTS["requirements"]],
        "sections": out,
    }


if __name__ == "__main__":
    rev = sys.argv[1] if len(sys.argv) > 1 else "v2026"
    pub = synth_published(rev, "2025-04-01", "2026-03-31",
                          "structure real, numbers invented - not any platform's data")
    json.dump(pub, open("published_shape.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    rep = adapt(pub, rev)
    json.dump(rep, open("adapted_report.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"published_shape.json: {len(pub['sections'])} sections")
    print(f"adapted_report.json:  {len(rep['items'])} items, "
          f"deadline {rep.get('publication_deadline_computed')}")
