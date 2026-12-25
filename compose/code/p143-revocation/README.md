# p143-revocation — shelf debt 1, BUILT: a consent that can be withdrawn

**What this is.** Pass 141 built the voucher. Pass 142 signed it and found `revocation` to be the
one schema-REQUIRED term with no column anywhere in the base. A consent that cannot be withdrawn is
a receipt. This directory withdraws one, and measures what the withdrawal costs.

## Run it

```sh
python3 -I build_revocation.py     # rebuilds 141+142, adds revocation, signs, then REVOKES
python3 -I verify_revocation.py    # independent verifier: reads out/ only, no DB, no network
python3 -I manifest_survival.py    # shelf debt 4: does the credential survive ffmpeg?
./chase_the_30.sh /path/to/30.txt  # shelf debt 3: the 30 licence-file absences, second channel
./verify_cited.sh cited_repos.txt  # every repo this pass cites, verified by bytes
python3 -I orphan_gate.py          # quality gate, from the repo root; prints its denominator
```

`output.txt` is the transcript of the run that produced `Patterns 410`–`413`.
`out/` **is committed**: the `.canonical` / `.sig` / `.pub` / status-list set is independently
verifiable by anyone who clones this repository. The signing key is generated per run (`143-R4`),
so re-running replaces the set with a new, self-consistent one.
`survival/*.mkv` and `*.mp4` are **not** committed — they regenerate in seconds;
`survival/survival_results.json` is the record.

## What it establishes

| Claim | Result |
|---|---|
| Revocation's DDL cost on the adopted MIT base | **1 table, 0 columns** — the predicted status column is derivable by `LEFT JOIN` |
| Vocabulary terms invented | **0** — `fcc.consent_request@1` already carries all of them |
| A revoked consent invalidates a signed export **without re-signing** | ✅ via a **second signed artefact** |
| Tamper vs revocation distinguishable | ✅ `TAMPERED` / `REVOKED` / `VALID`, three verdicts |
| Does the credential survive a re-encode? | ❌ — but the **metadata survives** and the **hash breaks** |
| Do the 30 licence absences hold up? | **6 of 30** resolve in a second channel; **3 were spelling** |

## What it does NOT establish

🔴 **This is not a C2PA manifest.** `c2patool` is ABSENT and `c2pa.org` / `spec.c2pa.org` do not
resolve here. `manifest_survival.py` tests the **two mechanisms** a real manifest depends on — the
manifest's presence and the asset hash it binds to — using a container metadata tag and a decoded
pixel hash as proxies. **No JUMBF box is written and no C2PA validator has seen anything here.**

🔴 **A revocation that verifies is not a revocation that is owed.** The build models a withdrawal;
pass 143's regional research found that **no performer-specific instrument in any of the four
regions grants a withdrawal right.** The product can express something the law does not require,
and that gap is the finding, not a feature.

🔴 **SQLite, not MySQL** (inherited from pass 141). No MySQL engine or Docker daemon is available.

## The instrument breaks, caught by controls and not by inspection

**Three in one pass**, which is why the controls are the point:

1. **`manifest_survival.py` v1** wrote the credential into `.mp4` with a bare `-metadata` and
   reported `LOST` four times — **including under `-c copy`**, which is impossible if the tag was
   ever written. MP4 accepts only a restricted tag set. v1 measured **nothing** on that limb and
   looked clean doing it.
2. **v2** moved to Matroska and **aborted at its own guard**: Matroska **uppercases** tag keys, and
   v2's membership test was case-sensitive, so a **present tag read as absent**. Same trap as
   `48-L3`, different tool. v2 refused to emit a number rather than emitting a wrong one.
3. **`orphan_gate.py` v1** raised **10 findings, all 10 its own defects** — escaped pipes `\|` in
   shell snippets, and the word "placeholder" in prose *describing* a placeholder defect elsewhere.
   v2 inspects **2,194 tables / 13,719 rows** and reports **0**, and prints that denominator because
   pass 142's gate was caught reporting clean on tables it never examined.
