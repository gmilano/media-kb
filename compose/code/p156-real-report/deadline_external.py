"""
deadline_external.py — check pass 155's deadline rule against the deadline the REGULATOR
actually applied, and against hand-computed cases that do NOT re-derive the formula.

Why this exists. Pass 155 built `generate.deadline()` for 毎公表年度経過後二月以内 and recorded
INSTRUMENT DEFECT 155-D2: the first version returned the corresponding day rather than the day
before it, and the first control RE-DERIVED THE SAME WRONG FORMULA and reported 24 green cases
(`155-R10`). This pass has something pass 155 did not: an EXTERNAL application of the same rule
by 総務省 itself. 令和7年度 reports were due 令和8年5月31日. That is a fact about the regulator's
arithmetic, not about this KB's.

民法 143(2), read in full this pass:
    週、月又は年の初めから期間を起算しないときは、その期間は、最後の週、月又は年において
    その起算日に応当する日の前日に満了する。ただし、月又は年によって期間を定めた場合に
    おいて、最後の月に応当する日がないときは、その月の末日に満了する。

Two branches, and pass 155 implemented only the first:
  (a) normal     -> the day BEFORE the corresponding day;
  (b) PROVISO    -> where the final month HAS NO corresponding day, the LAST DAY of that month.

Every case below is hand-computed from the text, by hand, and written as a literal.
"""
import datetime, sys, calendar

CASES = [
    # (publication-year end, expected last lawful publication date, why, branch)
    ("2026-03-31", "2026-05-31", "令和7年度; 総務省 applied 令和8年5月31日 — EXTERNAL", "a"),
    ("2027-03-31", "2027-05-31", "令和8年度, the first year under the 7-item revision", "a"),
    ("2028-03-31", "2028-05-31", "pass 155's own docstring example", "a"),
    ("2026-12-31", "2027-02-28", "start 2027-01-01, corresponding 2027-03-01, day before", "a"),
    ("2027-12-31", "2028-02-29", "same, but 2028 is a leap year", "a"),
    ("2026-01-30", "2026-03-30", "start 01-31, corresponding 03-31, day before", "a"),
    # PROVISO cases: the start day does not exist in the final month.
    ("2025-12-30", "2026-02-28", "start 2025-12-31; February has no 31st -> 末日", "b"),
    ("2026-12-30", "2027-02-28", "start 2026-12-31; February has no 31st -> 末日", "b"),
    ("2027-12-30", "2028-02-29", "start 2027-12-31; Feb 2028 has no 31st -> 末日 (leap)", "b"),
    # 156-D1: this literal was first written 2027-01-30 — the CORRESPONDING day, not the day
    # before it. Both implementations disagreed with the literal and agreed with each other,
    # which is how it was caught. A hand-computed control is not automatically the oracle.
    ("2026-11-29", "2027-01-29", "start 11-30; January HAS a 30th -> normal branch, day before", "a"),
]


def deadline_155(period_end_iso):
    """Pass 155's function, copied verbatim from p155-article28/generate.py."""
    start = datetime.date.fromisoformat(period_end_iso) + datetime.timedelta(days=1)
    m = start.month + 2
    y = start.year + (m - 1) // 12
    m = (m - 1) % 12 + 1
    last = calendar.monthrange(y, m)[1]
    corresponding = datetime.date(y, m, min(start.day, last))
    return corresponding - datetime.timedelta(days=1)


def deadline_156(period_end_iso):
    """Both branches of 民法 143(2)."""
    start = datetime.date.fromisoformat(period_end_iso) + datetime.timedelta(days=1)
    m = start.month + 2
    y = start.year + (m - 1) // 12
    m = (m - 1) % 12 + 1
    last = calendar.monthrange(y, m)[1]
    if start.day > last:                      # ただし書: no corresponding day
        return datetime.date(y, m, last)      # ...末日に満了する
    return datetime.date(y, m, start.day) - datetime.timedelta(days=1)


def main():
    bad155 = bad156 = 0
    print(f"{'year end':<12} {'expected':<12} {'pass155':<12} {'pass156':<12} branch  note")
    for end, want, why, branch in CASES:
        g155, g156 = deadline_155(end).isoformat(), deadline_156(end).isoformat()
        f155 = "" if g155 == want else "  <-- 155 WRONG"
        if g155 != want:
            bad155 += 1
        if g156 != want:
            bad156 += 1
        print(f"{end:<12} {want:<12} {g155:<12} {g156:<12} {branch:<7} {why}{f155}")
    print()
    print(f"pass 155 function: {bad155} wrong of {len(CASES)}")
    print(f"pass 156 function: {bad156} wrong of {len(CASES)}")
    print()
    ext = [c for c in CASES if "EXTERNAL" in c[2]]
    for end, want, _, _ in ext:
        ok = deadline_155(end).isoformat() == want
        print(f"EXTERNAL CHECK 令和7年度 ({end}) -> 総務省 applied {want}: "
              f"pass 155's rule {'AGREES' if ok else 'DISAGREES'}")
    # The control that matters: the defect must be UNREACHABLE for this statute's own
    # publication years, which always end on 3-31 (start day 1, always corresponding).
    fiscal = [f"{y}-03-31" for y in range(2026, 2041)]
    drift = [d for d in fiscal if deadline_155(d) != deadline_156(d)]
    print(f"\n15 statutory publication years (all ending 03-31): "
          f"{len(drift)} disagreement(s) between the two functions -> "
          f"{'defect is LATENT for Article 28' if not drift else 'defect BITES Article 28'}")
    return 1 if bad156 else 0


if __name__ == "__main__":
    sys.exit(main())
