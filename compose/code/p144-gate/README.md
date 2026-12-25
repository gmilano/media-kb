# p144-gate — the orphan-row gate, with a guard

`144-R8`. Pass 143 caught pass 142's quality gate *"reporting clean on tables it never examined"*.
Pass 144 caught the same defect in the **inherited** gate, in a new form: run with **no arguments**,
`compose/code/p142-orphan-check/orphan_rows_v3.py` prints `RULE DID NOT RUN` beside all five rules,
`files: 0`, `data rows analysed: 0` — and then **`TOTAL DEFECTS: 0`**, exit 0.

🥇 **A gate that cannot distinguish "nothing is wrong" from "nothing was checked" is not a gate.**

`v3` is **preserved unmodified** as the evidence. `orphan_rows_v4.py` adds the guard: it **refuses to
exit 0 without examining a file**, and with no arguments defaults to this KB's eight content files
plus every prediction envelope.

🔴 **v4 then failed on its own first run** with a `NameError` — a missing `os` import in the guard it
had just added. **Fifth consecutive pass in which an instrument broke in the hand.** Fixed, re-run.

## Results at pass 144

| Run | Scope | Defects |
|---|---|---|
| targeted | 8 content files + both pass-144 envelopes — **15,987 rows, 2,205 tables** | **0** on all five rules |
| `scripts/table_hygiene.py` | 93 files, 15,190 data rows | **0** empty rows, **0** header-as-data |
| `v4` default | 74 files, 17,506 rows | **4** R5 column-count defects, **all four in `compose/predictions_pass120.md`** |

🔴 **The four are NOT fixed and must not be.** `126-R5` forbids annotating a sealed envelope. They
are reported so the count is not mistaken for a clean sheet and so no future pass rediscovers them in
the content tier. **The eight content files are clean.**
