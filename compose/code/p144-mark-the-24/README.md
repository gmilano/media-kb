# p144-mark-the-24 — are any licence-absent repositories recommended as build-ons?

Shelf debt 3 of pass 144. `143-R2` corrected this KB's licence-absence rate to **12.4%** and left
**24 repositories** that state no licence in any channel probed. They are all-rights-reserved by
default and sit beside permissive rows.

## Run

```
./cite_audit.sh > cite_audit.tsv     # run from anywhere; it cd's to the repository root
```

## Result — `144-P6` HIT at the narrowest margin

**8 of the 24 are cited in `compose/patterns.md`. Seven carry an explicit ⛔/⚠️/🔴 licence caution** —
`Pattern 218` (*"unlicensed: reimplement the instrument… do not copy the repo"*) and `Pattern 160`
(*"borrow the shape, not the code… read it and reimplement"*) are the model. **One did not:**
`cta-wave/common-media-server-data`, at **step 3** of `Pattern 32`'s wiring recipe — while its sibling
`cta-wave/common-media-client-data` carries a caution at **step 1 of the same numbered recipe**.

🥇 **The failure mode is the SIBLING, not carelessness.** Same organisation, same kind of artefact,
adjacent steps, one marked and one not — and a reader following a numbered recipe top to bottom
reasonably infers step 3 is clean. `sibling_check.tsv` re-verifies **both** as absent across 22
spellings on both branches. **Fixed in `compose/patterns.md`; generalised as `Pattern 417`.**

## 🔴 A defect in the first run, recorded

v1 of `cite_audit.sh` used `grep -c … || echo 0`, which emitted **two lines** when grep exited 1 and
fed `0\n0` into a numeric test. The counts were readable but the script printed errors and shifted
rows. Fixed to `n=$(grep -c …); n=${n:-0}` before the table above was taken.
