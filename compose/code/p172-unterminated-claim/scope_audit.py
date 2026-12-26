#!/usr/bin/env python3
"""pass 172 -- the UNTERMINATED-CLAIM gate.

Pass 171's `asof_audit.py` prints "4,401 of 7,789 attributed rows (56.5 %) postdate
the nearest claim above them" and declines to accuse. Nomination 2 of pass 171 reads
that as evidence that the 47 remaining HISTORICAL section claims are a habit, and asks
for them to be promoted to accusations.

Reading 171's source first says the same number has a second cause. Its attribution ends
a claim's span at the NEXT AS-OF HEADER and nowhere else. There is no section boundary.
In an append-only file a dated claim therefore owns every data row until the next as-of
header -- which may be thousands of rows and dozens of passes later.

This gate separates the two causes by measuring each claim TWICE:

  (A) SECTION-BOUNDED  -- rows from the claim to the end of its OWN '## ' section.
      A row here that postdates the claim means the claim was FALSE WHEN WRITTEN.
      This is nomination 2's question, asked exactly.

  (B) OVERREACH        -- rows from the end of its own section to the next as-of header.
      A row here is a row the claim REACHES but never spoke for. The claim can be
      perfectly true of (A) and still be false about (B), and no re-dating fixes it.

168-R1: controls are PRINTED, never asserted.
169-R4: a gate that cannot find its oracle FAILS LOUDLY -- git blame on a shallow clone
        returns nothing and a zero would read as a pass.
171-R4: spans NEST, so nothing here is summed across claims; (A) and (B) partition
        each claim's reach and are reported per claim.
"""
import re, subprocess, sys, datetime, os, statistics

HEADER = re.compile(r'(?:Every row below was verified on|All rows verified)\s+(\d{4}-\d{2}-\d{2})')
QUOTED = re.compile(r'used to read\s+["\u201c]\s*$')
H2 = re.compile(r'^## ')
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

SLUG = re.compile(r'github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)')

def created_at(root, path, row):
    """172-R1: `git blame` dates a line's LAST EDIT. A row this KB CORRECTED in a later
    pass is therefore indistinguishable from a row INSERTED in a later pass, and the
    blame oracle charges the repair as the defect. `git log --reverse -S<slug>` dates the
    commit that first changed the slug's occurrence count -- i.e. its creation."""
    m = SLUG.search(row)
    if not m:
        return None
    r = sh("git", "-C", root, "log", "--reverse", "--format=%at", "-S", m.group(1), "--", path)
    out = [x for x in r.stdout.strip().split("\n") if x]
    return (int(out[0]), m.group(1)) if out else None

def cutoff_of(d):
    return int(datetime.datetime.strptime(d, "%Y-%m-%d")
               .replace(hour=23, minute=59, second=59,
                        tzinfo=datetime.timezone.utc).timestamp())

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    if sh("git", "-C", root, "rev-parse", "--is-shallow-repository").stdout.strip() == "true":
        print("scope: SHALLOW CLONE -- blame cannot date a row. 169-R4: failing loudly.", file=sys.stderr)
        return 2

    print("— scope gate (pass 172): does a dated claim END where its own section ends? —")
    claims = []
    for path in FILES:
        full = os.path.join(root, path)
        if not os.path.exists(full):
            print(f"  {path}: ABSENT — a missing input, not a pass", file=sys.stderr)
            return 2
        lines = blame_times(root, path)
        if lines is None:
            print(f"  {path}: blame FAILED", file=sys.stderr)
            return 2
        n = len(lines)
        h2_idx = [i for i, (_, t) in enumerate(lines) if H2.match(t)]
        first_h2 = h2_idx[0] if h2_idx else n
        # every as-of header, and the two spans that partition its reach
        hdr_idx = []
        for i, (_, t) in enumerate(lines):
            m = HEADER.search(t)
            if m and not QUOTED.search(t[:m.start()]):
                hdr_idx.append((i, m.group(1)))
        for k, (i, claimed) in enumerate(hdr_idx):
            co = cutoff_of(claimed)
            # (A) end of this claim's OWN section = next '## ' at or after i
            sect_end = next((j for j in h2_idx if j > i), n)
            # (B) reach under 171's rule = next as-of header
            reach_end = hdr_idx[k + 1][0] if k + 1 < len(hdr_idx) else n
            # 172-D1, my own instrument: 5 of 52 claims sit in a section that CONTAINS the
            # next as-of header, so sect_end > reach_end and the (A) span swallowed rows the
            # next claim also owns. (A) and (B) must PARTITION the reach, never overlap it.
            sect_end = min(sect_end, reach_end)
            a_rows = [(t, s) for (t, s) in lines[i + 1:sect_end] if is_data_row(s)]
            b_rows = [(t, s) for (t, s) in lines[sect_end:reach_end] if is_data_row(s)] \
                     if reach_end > sect_end else []
            a_bad = [(t, s) for (t, s) in a_rows if t > co]
            b_bad = [t for (t, _) in b_rows if t > co]
            worst = max([t for (t, _) in b_rows], default=0)
            days = ((worst - co) / 86400.0) if worst > co else 0.0
            scope = "FILE-LEVEL" if i < first_h2 else "section"
            claims.append(dict(path=path, claimed=claimed, scope=scope,
                               a_n=len(a_rows), a_bad=len(a_bad), a_rows_bad=a_bad,
                               b_n=len(b_rows), b_bad=len(b_bad), days=days))

    # ---- controls, PRINTED (168-R1) ----
    print("  — controls —")
    print(f"    files scanned                   : {len(FILES)} (must be 8)")
    print(f"    as-of claims found              : {len(claims)} (must be 52 — pass 171's count; a different number means the regex moved, not the KB)")
    top = blame_times(root, 'agents/top.md') or []
    probe = [s for (_, s) in top if is_data_row(s)]
    print(f"    known-positive: agents/top.md rows = {len(probe)} (must be > 0)")
    print(f"    must-miss: data rows matching the header regex = {sum(1 for s in probe if HEADER.search(s))} (must be 0)")
    print(f"    sanity: claims with a non-empty own section = {sum(1 for c in claims if c['a_n'])} (0 would mean the '## ' bound is wrong)")

    # ---- (A) nomination 2's question, asked exactly ----
    a_false = [c for c in claims if c["a_bad"] > 0]
    print("  — (A) SECTION-BOUNDED: was the claim FALSE ON THE DAY ITS OWN SECTION WAS WRITTEN? —")
    upheld = 0
    for c in a_false:
        print(f"    blame-accused       {c['path']:26s} claims '{c['claimed']}'  own-section rows={c['a_n']:4d}  postdating by BLAME={c['a_bad']:4d}")
        for (t, s) in c["a_rows_bad"]:
            ca = created_at(root, c["path"], s)
            if ca is None:
                print("      (no slug — cannot re-test, counted as upheld)"); upheld += 1; continue
            ct, slug = ca
            co = cutoff_of(c["claimed"])
            verdict = "UPHELD (created after its claim)" if ct > co else \
                      "FALSE ACCUSATION — row was CREATED on/before the claim and merely EDITED later"
            print(f"      {slug:46s} blame={datetime.datetime.fromtimestamp(t, datetime.timezone.utc).date()}"
                  f"  created={datetime.datetime.fromtimestamp(ct, datetime.timezone.utc).date()}  -> {verdict}")
            if ct > co:
                upheld += 1
    print(f"    claims blame-accused within their own section : {len(a_false)} of {len(claims)}")
    print(f"    claims UPHELD after the creation re-test      : {upheld} of {len(claims)}   <- nomination 2's number")

    # ---- (B) the pass's own axis ----
    over = [c for c in claims if c["b_n"] > 0]
    print("  — (B) OVERREACH: rows the claim REACHES under 171's attribution but never spoke for —")
    for c in sorted(over, key=lambda c: -c["b_n"])[:8]:
        print(f"    OVERREACH  {c['path']:26s} claims '{c['claimed']}'  beyond-section rows={c['b_n']:5d}  "
              f"of which postdate it={c['b_bad']:5d}  widest gap={c['days']:6.1f} d")
    tot_b = sum(c["b_n"] for c in over); tot_bb = sum(c["b_bad"] for c in over)
    tot_a = sum(c["a_n"] for c in claims); tot_ab = sum(c["a_bad"] for c in claims)
    print(f"    claims that reach beyond their own section: {len(over)} of {len(claims)}")
    print(f"    rows owned IN-SECTION  : {tot_a:5d}   postdating their claim: {tot_ab:5d}")
    print(f"    rows owned BY OVERREACH: {tot_b:5d}   postdating their claim: {tot_bb:5d}")
    if tot_a + tot_b:
        print(f"    share of the 171 figure produced by OVERREACH rather than by the claims: "
              f"{100.0 * tot_bb / max(1, tot_ab + tot_bb):.1f} %")
    wid = max(over, key=lambda c: c["b_n"], default=None)
    if wid:
        print(f"    widest single span: {wid['path']} '{wid['claimed']}' owns {wid['b_n']} rows "
              f"it never spoke for, the newest {wid['days']:.1f} days after the claim")
    print(f"SECTION-BOUNDED ACCUSATIONS, blame oracle       : {len(a_false)}")
    print(f"SECTION-BOUNDED ACCUSATIONS, creation oracle    : {upheld}   (nomination 2 predicted >= 5 of 47)")
    print(f"OVERREACHING CLAIMS (this pass's question): {len(over)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
