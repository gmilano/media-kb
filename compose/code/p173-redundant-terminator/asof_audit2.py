#!/usr/bin/env python3
"""pass 173 -- THE TERMINATOR, PUT IN THE CALL PATH (nominations 1 and 2 of pass 172).

Pass 171 built `asof_audit.py`, whose non-overlapping attribution ends a claim's span at the NEXT
AS-OF HEADER and nowhere else. Pass 172 measured the consequence: 40 of 52 claims reach past the end
of their own `## ` section and 100.0 % of the postdating figure is that overreach. It then shipped
`Pattern 502` -- an `<!-- as-of-scope: BEGIN/END -->` annotation -- around its own five sections, and
nominated spreading it to the 39 historical claims.

That nomination contains two different remedies and only one of them can be measured:

  (1) BOUND THE SPAN IN THE GATE.      ~10 lines, no files touched, applies to all 52 claims at once.
  (2) ANNOTATE 39 HISTORICAL CLAIMS.   39 edits, and it only works if the gate reads the annotation.

This gate runs the attribution in FOUR modes in ONE pass so the two are separable:

  none    : pass 171's rule (span ends only at the next as-of header)            <- the baseline
  section : span also ends at the next '## ' heading                             <- remedy (1)
  marker  : span also ends at an `as-of-scope: END` comment                      <- remedy (2)
  both    : section + marker

If `section` and `both` print the SAME numbers, the END markers contribute nothing: the `## `
heading is ALREADY a terminator, the gate only ever needed to read it, and `Pattern 502`'s
annotation step is ceremony (173-P2, sealed before the measurement).

172-R1: `git blame` dates a line's LAST EDIT, so it charges a self-correcting catalogue for
correcting itself. `--creation` re-tests every blame-postdating row with
`git log --reverse -S<slug>`, cached per (file, slug), which is the CREATION oracle nomination 2
asked for. Creation <= last edit always, so only blame-postdating rows can ever flip: that bounds
the re-test population exactly, with no sampling.

169-R4: a gate that cannot find its oracle FAILS LOUDLY -- a shallow clone exits 2.
168-R1: controls are PRINTED, never asserted.
"""
import re, subprocess, sys, datetime, os, json

HEADER = re.compile(r'(?:Every row below was verified on|All rows verified)\s+(\d{4}-\d{2}-\d{2})')
QUOTED = re.compile(r'used to read\s+["\u201c]\s*$')          # 171-D2
END_MARK = re.compile(r'as-of-scope:\s*END')
SLUG = re.compile(r'github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)')
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
MODES = ["none", "section", "marker", "both"]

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

def cutoff(datestr):
    return int(datetime.datetime.strptime(datestr, "%Y-%m-%d")
               .replace(hour=23, minute=59, second=59, tzinfo=datetime.timezone.utc).timestamp())

_cc = {}
def creation_time(root, path, slug):
    """CREATION oracle: the first commit whose diff on this file ADDED this slug (172-R1)."""
    k = (path, slug)
    if k in _cc:
        return _cc[k]
    r = sh("git", "-C", root, "log", "--reverse", "-S", slug, "--format=%at", "--", path)
    v = int(r.stdout.split("\n")[0]) if r.stdout.strip() else None
    _cc[k] = v
    return v

def attribute(lines, mode):
    """-> list of (row_time, row_text, claim_cutoff) for rows owned by a live claim."""
    owned, cur = [], None
    for (t, text) in lines:
        if END_MARK.search(text) and mode in ("marker", "both"):
            cur = None
            continue
        if text.startswith("## ") and mode in ("section", "both"):
            cur = None
            # fall through: a heading is not a data row
        m = HEADER.search(text)
        if m and not QUOTED.search(text[:m.start()]):
            cur = cutoff(m.group(1))
            continue
        if cur is not None and is_data_row(text):
            owned.append((t, text, cur))
    return owned

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    want_creation = "--creation" in sys.argv
    if sh("git", "-C", root, "rev-parse", "--is-shallow-repository").stdout.strip() == "true":
        print("asof2: SHALLOW CLONE -- neither blame nor `log -S` can date a row. 169-R4.",
              file=sys.stderr)
        return 2

    print("— terminator gate (pass 173): does bounding a claim's span change the number, "
          "and do the MARKERS add anything the '## ' heading does not? —")
    per = {m: {} for m in MODES}
    blames = {}
    for path in FILES:
        full = os.path.join(root, path)
        if not os.path.exists(full):
            print(f"  {path}: ABSENT — not a pass, a missing input", file=sys.stderr)
            return 2
        lines = blame_times(root, path)
        if lines is None:
            print(f"  {path}: blame FAILED", file=sys.stderr)
            return 2
        blames[path] = lines
        for m in MODES:
            owned = attribute(lines, m)
            per[m][path] = (len(owned), sum(1 for (t, _, c) in owned if t > c))

    # controls, printed (168-R1)
    print("  — controls —")
    print(f"    files scanned                  : {len(FILES)} (must be 8)")
    nclaims = sum(1 for p in FILES for (_, t) in blames[p]
                  for m in [HEADER.search(t)] if m and not QUOTED.search(t[:m.start()]))
    print(f"    as-of claims found             : {nclaims} (must be 52 — pass 171's count)")
    nmark = sum(1 for p in FILES for (_, t) in blames[p] if END_MARK.search(t))
    print(f"    as-of-scope END markers found  : {nmark} (0 would mean the marker regex is the finding)")
    probe = [s for (_, s) in blames['agents/top.md'] if is_data_row(s)]
    print(f"    known-positive: top.md rows    : {len(probe)} (must be > 0)")
    print(f"    must-miss: rows matching HEADER: {sum(1 for s in probe if HEADER.search(s))} (must be 0)")

    print("  — attribution, four modes, same run —")
    print(f"    {'file':27s} " + " ".join(f"{m:>18s}" for m in MODES))
    for path in FILES:
        if per['none'][path][0] == 0 and per['both'][path][0] == 0:
            continue
        cells = " ".join(f"{per[m][path][1]:7d}/{per[m][path][0]:<10d}" for m in MODES)
        print(f"    {path:27s} {cells}")
    tot = {m: (sum(v[0] for v in per[m].values()), sum(v[1] for v in per[m].values())) for m in MODES}
    print("    " + "-" * 100)
    print(f"    {'TOTAL postdating/attributed':27s} " +
          " ".join(f"{tot[m][1]:7d}/{tot[m][0]:<10d}" for m in MODES))

    base, sec, mark, both = tot['none'][1], tot['section'][1], tot['marker'][1], tot['both'][1]
    print(f"\n  BASELINE (pass 171's rule)                      : {base} rows postdate their claim")
    print(f"  SECTION-BOUNDED (remedy 1, ~10 lines of gate)   : {sec}")
    print(f"  MARKER-BOUNDED  (remedy 2, {nmark} annotations)        : {mark}")
    print(f"  BOTH                                            : {both}")
    print(f"  WHAT THE '## ' BOUND BUYS  : {base - sec} rows ({100.0*(base-sec)/base:.1f} % of the baseline)")
    print(f"  WHAT THE MARKERS BUY ON TOP: {sec - both} rows   <- 173-P2: 0 means the annotation is ceremony")

    acc = {"baseline": base, "section": sec, "marker": mark, "both": both,
           "markers_found": nmark, "marker_gain_over_section": sec - both}

    if want_creation:
        print("\n  — nomination 2: the CREATION oracle (172-R1), on the ONLY population that can flip —")
        flipped = kept = nodate = 0
        for path in FILES:
            owned = attribute(blames[path], "none")
            for (t, text, c) in owned:
                if t <= c:
                    continue
                m = SLUG.search(text)
                if not m:
                    nodate += 1
                    continue
                ct = creation_time(root, path, m.group(1))
                if ct is None:
                    nodate += 1
                elif ct <= c:
                    flipped += 1
                else:
                    kept += 1
        tested = flipped + kept + nodate
        print(f"    blame-postdating rows re-tested : {tested}")
        print(f"    CREATED on/before the claim     : {flipped}  <- rows this KB CORRECTED, not inserted")
        print(f"    genuinely created after it      : {kept}")
        print(f"    no slug / no creation date      : {nodate}")
        newfig = kept
        print(f"    headline figure, blame oracle   : {base} ({100.0*base/tot['none'][0]:.1f} %)")
        print(f"    headline figure, creation oracle: {newfig} ({100.0*newfig/tot['none'][0]:.1f} %)")
        print(f"    MOVEMENT                        : "
              f"{100.0*base/tot['none'][0] - 100.0*newfig/tot['none'][0]:.1f} points "
              f"(nomination 2 predicted >= 10)")
        acc.update({"creation_tested": tested, "creation_flipped": flipped,
                    "creation_kept": kept, "creation_nodate": nodate})

    json.dump(acc, open(os.path.join(root, "compose/code/p173-redundant-terminator/asof2_run.json"), "w"),
              indent=1)
    print(f"\nTERMINATOR GAIN (section bound): {base - sec}")
    print(f"MARKER GAIN OVER SECTION BOUND : {sec - both}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
