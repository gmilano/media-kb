# pass 172 — the UNTERMINATED-CLAIM plane

`scope_audit.py` asks pass 171's as-of question twice, because pass 171's gate conflated two
different defects into one number.

- **(A) section-bounded** — rows from a claim to the end of its OWN `## ` section. A row here that
  postdates the claim means the claim was **false when written**. This is nomination 2's question,
  asked exactly. Answer: **1 of 52 by the blame oracle, 0 of 52 by the creation oracle.**
- **(B) overreach** — rows from the end of the claim's own section to the next as-of header. These
  are rows the claim *reaches* under pass 171's attribution and never spoke for. Answer: **40 of 52
  claims overreach; the widest owns 1,042 rows it never spoke for, newest 20.6 days after the claim;
  100.0 % of pass 171's "postdating" figure lives here.**

## Why the oracle had to change (`172-R1`)

`git blame` dates a line's **last edit**, not its creation. In a catalogue that corrects its own
rows, a repaired row is therefore indistinguishable from a late-inserted one, and the audit charges
the repair as the defect. The single in-section accusation in 18,098 rows is
`ColinGPT9/clips-studio`, blamed to `0d5d442` — **the pass-170 commit that fixed `170-D2`** — and
created `2026-11-26T11:55:38Z`, the exact day its own section claims. `git log --reverse -S<slug>`
dates creation and clears it.

## Instrument defects found in this gate, by me, this pass

- `172-D1` — (A) and (B) must **partition** a claim's reach. 5 of 52 claims sit in a section that
  contains the next as-of header, so `sect_end > reach_end` and the (A) span swallowed rows the next
  claim also owned. Fixed with `sect_end = min(sect_end, reach_end)`.
- `172-D2` — not in this file but in the nomination-4 join: "not placed" without the **probed**
  denominator conflates UNPLACED-BY-PROBE with NEVER-PROBED (`167-R2`) and invented a 52.2-point
  licence gap while flipping a null result to a positive one.
- `172-D3` — `YangGuiBee/AILawMap` is a **path inside** `YangGuiBee.github.io`, not a repository. Read
  as a slug it faked 5.0 % link rot against a true 0.0 %.

## Reproducing

    make scope    # this gate
    make asof     # pass 171's, for the contrast
    make gate     # the licence gates

All three print their controls (`168-R1`) and fail loudly rather than returning 0 when the oracle is
missing (`169-R4`) — a shallow clone cannot answer any of these questions.
