# p133-turnover-gate

Instruments for pass 133 (assistant editing, conform & turnover).

| File | What it does |
|---|---|
| `licence_law.py` | **The pass's main result.** Both licence laws, with a self-test over the corpus this pass actually read. `python3 -I licence_law.py --selftest` → **10/10 EXACT**. Pass a path to classify any other licence file. |
| `corpus/` | The 10 licence files read this pass, verbatim, so the self-test is reproducible without network access. |
| `p177_remeasure.sh` | Re-runs `Pattern 177`'s (pass 68) three named queries plus `EDL conform`, verbatim. **This is the eighth term in executable form.** |
| `term8_preseal.sh` | The seven-term shelf probe over the committed tree, run **before** sealing. Content denominator excludes `predictions_*_scored.md` (`132-G0b`). |
| `licence_bytes.sh` | 22-spelling × 2-branch licence probe, gated on `%{http_code}`. |
| `control.sh` | Generates a random negative control and probes it. Expect 0. |

## Reproducing the pass-133 licence result

```sh
python3 -I licence_law.py --selftest       # 10/10 EXACT, no network needed
./p177_remeasure.sh                        # 4 API calls, ~8s: 0 / 0 / 0 / 6
./control.sh                               # expect total_count=0
```

## The laws

```
MIT_bytes     = 1026 + len(title) + len(copyright) + (1 if ends with LF else 0)    # 7/7
Apache2_bytes = 11357 + leading_blank + (len(filled_identifier) - 32)              # 3/3
```

**`1037` is retired** — it was `1026 + len("MIT License")`, so the two-term formula misreports any grant
titled `The MIT License (MIT)`; `markreidvfx/pyaaf2` (179★) is one, off by +10.
**`11311` is retired** — no file this KB has read had that length. apache.org serves the canonical 11,357
bytes with one extra leading blank line (11,358); that one byte caused a two-pass "mystery".

## Channel defects confirmed this pass

- ⛔ `gh api repos/{owner}/{repo}` → **HTTP 403** outside the session's authorised set. Stars/forks must
  come from `search/repositories`.
- ⛔ `curl -sI` → **403 for an existing AND a non-existing repository**. Useless as an existence oracle
  (15th consecutive pass across the fleet). Use `git ls-remote`.
- ⛔ `pub.smpte.org`, `www.amwa.tv`, `xmil.biz` → network-blocked from this session.
- ⚠️ `search/repositories` **AND-joins** terms: `"aaf avid library python"` → 0 while `"pyaaf2"` → 179★.
  Probe the artefact NAME.
