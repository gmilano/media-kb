# p145 — suspension (`144-G2`)

Adds reversible **suspension** beside irreversible **revocation** in pass 143's
`consent_revocation_vrev`, and measures the cost.

```bash
python3 build_suspension.py
```

**Measured: 0 new tables, 1 new column (`vrev_Kind`), verdicts 4 -> 5.**

- A **reinstatement is a ROW, not an un-revoke** — pass 143's repeating group already carried
  reversibility; only the event *kind* was missing.
- Status stays **derived** (latest event per assignment via `ROW_NUMBER()`), no status column — pass
  143 proved that column is a denormalisation and it still is with three kinds.
- SQLite **accepts** `ALTER TABLE … ADD COLUMN … CHECK(…)`, so no table rebuild is needed.
- `SUSPENDED` does **not** collapse into `VALID`: "not valid now, may become valid" is a different
  operational answer from both `VALID` and `REVOKED`.

`suspension.db` is a scratch copy of `../p141-voucher-build/voucher.db`; the script recreates it.
