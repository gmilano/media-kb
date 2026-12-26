#!/usr/bin/env python3
"""pass 171 -- the AS-OF gate.

Nomination 1 of pass 170 asked for an as-of COLUMN on the licence cell, because
`170-D1` (a correct row gone stale) and `170-D2` (a row never true) are
indistinguishable without one.

This gate tests something cheaper and prior: this KB already ships a FILE-LEVEL
as-of claim in prose -- "Every row below was verified on <date>" -- and a prose
header is only an as-of date if it is TRUE of the rows below it.

Oracle: `git blame` author-time per line. It is committed history, not a cached
census (165-R9), and it is in the repository every clone gets.

169-R4: a gate that cannot find its oracle must FAIL LOUDLY, because git reads a
zero as a pass. A shallow clone cannot answer this question, so say so and exit 2.
"""
import re, subprocess, sys, datetime, os

HEADER = re.compile(r'(?:Every row below was verified on|All rows verified)\s+(\d{4}-\d{2}-\d{2})')
# 171-D2, my own instrument: a header QUOTED inside a correction notice is textually
# identical to the header itself, so the gate accused this pass's own repair of the thing
# it repaired. A KB must be able to quote its own history. Same shape as 170-R3 (a family
# matcher that matched the words it was told to look for, wherever they appeared).
QUOTED = re.compile(r'used to read\s+["\u201c]\s*$')
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]

def sh(*a):
    return subprocess.run(a, capture_output=True, text=True, check=False)

def blame_times(root, path):
    r = sh("git", "-C", root, "blame", "--line-porcelain", "--", path)
    if r.returncode != 0:
        return None
    out, t = [], None
    for line in r.stdout.split("\n"):
        if line.startswith("author-time "):
            t = int(line.split()[1])
        elif line.startswith("\t"):
            out.append((t, line[1:]))
    return out

def is_data_row(s):
    s = s.strip()
    return s.startswith("|") and "github.com/" in s and not re.fullmatch(r'\|[-:\s|]+\|', s)

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    if sh("git", "-C", root, "rev-parse", "--is-shallow-repository").stdout.strip() == "true":
        print("asof: SHALLOW CLONE -- blame cannot date a row. 169-R4: failing loudly, not returning 0.",
              file=sys.stderr)
        return 2

    print("— as-of gate (pass 171): is this KB's own file-level as-of claim TRUE? —")
    # 171-D0, my own instrument: summing "rows below each header" DOUBLE-COUNTS, because
    # the spans nest -- every later header's rows are also below every earlier one. The
    # only non-overlapping attribution is to the NEAREST PRECEDING header, so that is what
    # the aggregate reports, and the per-header spans are printed as spans, not summed.
    findings = []
    attributed = {}   # path -> (rows attributed, rows postdating their own nearest header)
    for path in FILES:
        full = os.path.join(root, path)
        if not os.path.exists(full):
            print(f"  {path}: ABSENT — not a pass, a missing input", file=sys.stderr)
            return 2
        lines = blame_times(root, path)
        if lines is None:
            print(f"  {path}: blame FAILED", file=sys.stderr)
            return 2
        first_h2 = next((i for i, (_, t) in enumerate(lines) if t.startswith("## ")), len(lines))
        # find every as-of header and the line it sits on
        for idx, (htime, text) in enumerate(lines):
            m = HEADER.search(text)
            if not m:
                continue
            if QUOTED.search(text[:m.start()]):
                continue          # a quoted prior claim, not a live one
            claimed = m.group(1)
            cutoff = int(datetime.datetime.strptime(claimed, "%Y-%m-%d")
                         .replace(hour=23, minute=59, second=59,
                                  tzinfo=datetime.timezone.utc).timestamp())
            rows = [(t, s) for (t, s) in lines[idx + 1:] if is_data_row(s)]
            after = [1 for (t, _) in rows if t > cutoff]
            pct = (100.0 * len(after) / len(rows)) if rows else 0.0
            # A header in the file's PREAMBLE speaks for the whole file and must be true
            # of it. A header inside a dated pass section speaks only for that section and
            # was true when written; rewriting it would be rewriting history, which this KB
            # forbids for the trending files. The gate accuses the first and reports the second.
            # 171-D3, my own instrument: "preamble = first 20 lines" is wrong for a file
            # whose NEWEST section is at the TOP. agents/trending.md and repos/trending.md
            # PREPEND; the catalogue files APPEND. Position means opposite things in the two
            # families, so classify STRUCTURALLY: a claim is file-level only if it stands
            # before the file's first '## ' heading, which is the preamble in both orderings.
            scope = "FILE-LEVEL" if idx < first_h2 else "section"
            if scope == "FILE-LEVEL":
                verdict = "FALSE-FOR" if after else "true"
            else:
                verdict = "historical" if after else "true"
            findings.append((path, claimed, len(rows), len(after), pct, verdict, scope))
            if scope == "FILE-LEVEL" or verdict == "FALSE-FOR":
                print(f"  {scope:10s} {path:26s} claims '{claimed}'  rows below={len(rows):5d}  "
                      f"postdate the claim={len(after):5d} ({pct:5.1f} %)  -> {verdict}")

    # non-overlapping attribution: each data row belongs to its NEAREST PRECEDING header,
    # and a claim STOPS at the next '## ' heading.
    #
    # 174, nomination 2 — two fixes, both at THIS call site, which is the one that was missed:
    #
    #   (a) 173-R4 / Pattern 503, THE SECTION BOUND. A dated claim speaks for its own section
    #       and not for the file below it. Pass 173 measured the bound four ways and found the
    #       '## ' heading removes 3,868 of 3,869 postdating rows -- 100.0 % of the baseline --
    #       while Pattern 502's `as-of-scope` END markers remove 0 on top of it. The bound was
    #       put in asof_audit2.py (`make term`) and THIS script, which `make asof` runs, was
    #       left pointing at the unbounded rule. 166-R2: a rule in prose, not in the call path.
    #
    #   (b) 173-R5 / 171-D2, THE QUOTED CLAIM, applied in BOTH loops. The reporting loop above
    #       already skips a header quoted inside a correction notice; this loop did not, so 2
    #       non-live claims owned 590 rows of which 551 postdated -- 14.3 % of a figure this KB
    #       published for two passes. A rule applied at ONE of a gate's TWO call sites is a
    #       defect of the gate, not of the rule.
    for path in FILES:
        lines = blame_times(root, path) or []
        cur = None
        n = bad_n = 0
        for (t, text) in lines:
            # (a) the terminator: any '## ' heading closes the claim above it.
            if text.startswith("## "):
                cur = None
            m = HEADER.search(text)
            if m:
                # (b) 171-D2 in the ATTRIBUTION loop, not only in the REPORTING loop.
                if QUOTED.search(text[:m.start()]):
                    continue
                cur = int(datetime.datetime.strptime(m.group(1), "%Y-%m-%d")
                          .replace(hour=23, minute=59, second=59,
                                   tzinfo=datetime.timezone.utc).timestamp())
                continue
            if cur is not None and is_data_row(text):
                n += 1
                if t > cur:
                    bad_n += 1
        attributed[path] = (n, bad_n)

    # printed controls (168-R1: printed, never asserted)
    print("  — controls —")
    print(f"    files scanned                 : {len(FILES)} (must be 8)")
    print(f"    files carrying an as-of header: {len(findings)} (0 would mean the regex, not the KB, is the finding)")
    probe = [s for (_, s) in (blame_times(root, 'agents/top.md') or []) if is_data_row(s)]
    print(f"    known-positive: agents/top.md data rows = {len(probe)} (must be > 0)")
    print(f"    must-miss: rows matching the header regex = "
          f"{sum(1 for s in probe if HEADER.search(s))} (must be 0)")

    bad = [f for f in findings if f[5] == "FALSE-FOR"]
    tr = sum(v[0] for v in attributed.values()); ta = sum(v[1] for v in attributed.values())
    print("  — non-overlapping attribution (each row to its NEAREST preceding header) —")
    for path, (n, b) in attributed.items():
        if n:
            print(f"    {path:26s} attributed={n:5d}  postdate their own header={b:5d} ({100.0*b/n:5.1f} %)")
    hist = [f for f in findings if f[5] == "historical"]
    print(f"AS-OF CLAIMS FOUND: {len(findings)}  "
          f"(file-level: {sum(1 for f in findings if f[6]=='FILE-LEVEL')}, "
          f"historical section claims reported not accused: {len(hist)})")
    print(f"ROWS ATTRIBUTED (no double count): {tr}")
    print(f"ROWS THAT POSTDATE THEIR OWN NEAREST CLAIM: {ta} ({100.0*ta/tr:.1f} %)" if tr else "")
    print(f"AS-OF ACCUSATIONS: {len(bad)}")
    if bad:
        print("  A prose header that is false for the rows below it is not an as-of date.")
        print("  Remedy is not a new column: it is to stop claiming a date the rows do not have.")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
