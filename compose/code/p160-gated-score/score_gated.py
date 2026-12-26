#!/usr/bin/env python3
"""p160 — the GATED SCORECARD.

Nomination 1 for pass 160: score the five designated VLOPs against the FULL gated schema,
all 11 sections, and ask whether what remains after correct gating is a POSTURE (two
populations, nothing in between) or a DEGREE (a continuum).

`160-P1` declared the threshold BEFORE the first search: "no filer in between" means no
filer whose gated completion rate falls in the 25-75 % band.

Gating rule, stated explicitly because `159-R5` is that an emptiness ranking computed
without the instrument's own applicability column is worthless:
  a designated VLOP is ALSO an online platform AND a hosting provider, so the rows that
  BIND it are ap in {ALL, VLOP_ONLY, PLATFORM, HOSTING}. Rows marked UNMARKED / FREETEXT /
  NOCOL are NOT counted as binding -- they are counted and reported separately, because
  calling an unreadable applicability cell "binding" is the same error as calling it blank.

Imports p159's `scan` rather than re-implementing it (the oracle is byte-reproducible:
replaying it on a fresh clone reproduced `section_census_v3.json` md5-identically).
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p159-leafmap"))
from census_sections_v3 import scan, LONG, WIDE, SECTIONS   # noqa: E402

BINDING = {"ALL", "VLOP_ONLY", "PLATFORM", "HOSTING"}
UNREADABLE = {"UNMARKED", "FREETEXT", "NOCOL"}


def main():
    root, vlop_path = sys.argv[1], sys.argv[2]
    designated = {s["service"].strip().lower()
                  for s in json.load(open(vlop_path))["coverage"]["services"]}
    VLOP_MAP = {"linkedin": "linkedin", "pinterest": "pinterest", "wikipedia": "wikipedia",
                "reddit": "reddit", "roblox": "roblox"}
    assert set(VLOP_MAP.values()) <= designated, set(VLOP_MAP.values()) - designated

    filers = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)))
    res = {}
    for f in filers:
        res[f] = {s: scan(os.path.join(root, f, s + ".csv"), "LONG" if s in LONG else "WIDE")
                  for s in SECTIONS}

    print("=== THE GATED SCORECARD: five designated VLOPs, all 11 sections ===")
    print("binding = applicability in {ALL, VLOP_ONLY, PLATFORM, HOSTING}")
    print("unreadable applicability cells counted separately, never as binding\n")
    hdr = f"{'filer':12} {'bind':>6} {'suppl':>6} {'gated%':>8} {'unread':>7} {'u-suppl':>8} {'sections':>9}"
    print(hdr); print("-" * len(hdr))
    scorecard = {}
    for f in sorted(VLOP_MAP):
        bind = sup = unread = unread_sup = 0
        secs_with_binding = 0
        per_sec = {}
        for s in SECTIONS:
            d = res[f][s]
            if not d or d.get("parse") != "OK":
                per_sec[s] = None
                continue
            b = t = 0
            for r in d["rows"]:
                if r["ap"] in BINDING:
                    b += 1; t += bool(r["supplied"])
                elif r["ap"] in UNREADABLE:
                    unread += 1; unread_sup += bool(r["supplied"])
            bind += b; sup += t
            if b:
                secs_with_binding += 1
            per_sec[s] = (t, b)
        pct = 100.0 * sup / bind if bind else None
        scorecard[f] = dict(binding=bind, supplied=sup, gated_pct=pct,
                            unreadable=unread, unreadable_supplied=unread_sup,
                            sections_with_binding=secs_with_binding, per_section=per_sec)
        ps = f"{pct:7.1f}%" if pct is not None else "     n/a"
        print(f"{f:12} {bind:6} {sup:6} {ps} {unread:7} {unread_sup:8} {secs_with_binding:9}")

    print("\n=== 160-P1: two populations, or a continuum? (band declared in advance: 25-75 %) ===")
    rates = {f: v["gated_pct"] for f, v in scorecard.items() if v["gated_pct"] is not None}
    inband = {f: r for f, r in rates.items() if 25.0 <= r <= 75.0}
    for f, r in sorted(rates.items(), key=lambda kv: -kv[1]):
        mark = "  <-- IN THE 25-75 BAND" if f in inband else ""
        print(f"  {f:12} {r:6.1f} %{mark}")
    print(f"\n  filers in the declared band: {len(inband)} -> "
          f"{', '.join(sorted(inband)) if inband else '(none)'}")
    print(f"  VERDICT on 160-P1: {'TWO POPULATIONS (no filer in band)' if not inband else 'CONTINUUM (band occupied)'}")

    print("\n=== 160-P1a: does the AI-limb 4-vs-1 split reproduce across all 11 sections? ===")
    print("  (pass 159: four of five supply nothing in section 08_automated_means)")
    for f in sorted(VLOP_MAP):
        s8 = scorecard[f]["per_section"].get("08_automated_means")
        s8s = f"{s8[0]}/{s8[1]}" if s8 else "n/a"
        print(f"  {f:12} section 08: {s8s:>8}   all-section gated: "
              f"{scorecard[f]['gated_pct']:6.1f} %" if scorecard[f]['gated_pct'] is not None
              else f"  {f:12} section 08: {s8s:>8}   all-section gated:    n/a")

    print("\n=== per-section gated detail ===")
    h2 = f"{'section':28} " + " ".join(f"{f[:9]:>10}" for f in sorted(VLOP_MAP))
    print(h2); print("-" * len(h2))
    for s in SECTIONS:
        cells = []
        for f in sorted(VLOP_MAP):
            v = scorecard[f]["per_section"].get(s)
            cells.append(f"{v[0]:>4}/{v[1]:<4}" if v else "     n/a  ")
        print(f"{s:28} " + " ".join(f"{c:>10}" for c in cells))

    if "--json" in sys.argv:
        json.dump(scorecard, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
        print("\nwrote scorecard")


if __name__ == "__main__":
    main()
