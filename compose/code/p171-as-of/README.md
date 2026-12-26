# pass 171 — the AS-OF plane

`asof_audit.py` is the gate. Run it from the repository root:

    python3 -I compose/code/p171-as-of/asof_audit.py .

or `make asof`. It exits **1** when the KB carries a file-level as-of claim
("Every row below was verified on <date>") that is false for rows below it, **2**
when it cannot reach its oracle, and **0** when every claim holds.

## Why this gate and not the column nomination 1 asked for

Pass 170's nomination 1 asked for an **as-of column** on the licence cell, because
`170-D1` (correct when written, gone stale) and `170-D2` (never true) are
indistinguishable without one. Before adding a column, this pass tested the as-of
claim the KB **already ships in prose** — and 43 of 47 of them are false for the
rows they sit above.

A census-stamped column would have been worse than nothing: it dates every row by
the day the gate last ran, which is *today* for all 4,143 repositories, and tells a
client nothing about a row written in pass 131.

## Oracle

`git blame` author-time per line — committed history, in every clone, not a cached
census (`165-R9`). A shallow clone cannot answer the question, so the gate exits 2
and says so rather than returning 0 (`169-R4`: git reads a zero as a pass).

## My own instrument's defect, kept in the file

The first aggregate this gate printed was **48,856 rows**. The spans **nest** —
every later header's rows are also below every earlier one — so summing them
double-counts by 6.9×. The committed version attributes each row to its **nearest
preceding** header instead and reports **7,077 rows, 3,685 (52.1 %) postdating
their own claim**. The wrong number is recorded here because the gate printed it
before anyone read it.

## Files

| file | what it is |
|---|---|
| `asof_audit.py` | the gate |
| `controls.txt` | every control this pass printed, with the command to reproduce it |
| `licence_live_top50.tsv` | live licence read, 50 most-cited repos, by FILE (nomination 1) |
| `licread.sh` | the reader: 16 spellings × 3 branches, classified by TITLE and GRANT VERB, never by byte span (`170-R2`) |
| `cited_repos.txt` | the 30 repositories this pass cites, for the rot check |
| `kr_decree_art23_m1.txt` / `_m2.txt` | Article 23 of the Korean Enforcement Decree, two independent mirrors, byte-identical after normalisation |
