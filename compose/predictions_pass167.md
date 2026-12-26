---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 167 — sealed predictions

> **Written BEFORE the first search and before the first network call of this pass.** The only
> commands run before sealing were `command -v` tooling probes, `grep`/`sort`/`wc` over files already
> in the clone, and the local fence-aware census in §2 — which reads the working tree and touches no
> host. Scored in `predictions_pass167_scored.md` at close.
> Pass number measured from the repository (`compose/predictions_pass166.md` is the newest and has a
> `_scored` twin, so 166 is CLOSED), **not** from `rotation.json`, whose `last_status` describes
> **healthcare pass c52** in Spanish with `pase cNN` / `## PNNN` / five regions and says in its own
> words that those conventions are not this KB's.

## 1. Measured BEFORE sealing, and therefore NOT predictions

1. **Tooling.** `python3` (**3.13.18**, unchanged passes 157–167), `jq` (**1.7**), `curl`, `gh`,
   `pdftotext`, `git` all present.
2. **Population census, re-measured locally** (`158-P0` forbids inheriting a nomination's claim about
   what is on disk): **17,846 table rows · 8,797 repo-bearing rows · 4,142 distinct slugs · 2,490
   slugs appearing in more than one row · 106 multi-repo rows.**
   🔴 **The slug count has decayed a THIRD consecutive pass** — pass 165 published 4,121, pass 166
   published 4,135, this pass measures **4,142**. The drift is append (+7), not loss, but a
   nomination quoting "4,135" is already stale: `158-P0`, **third consecutive reproduction**.
3. **Noise-series floor.** Local maximum id read **in the files** is `#598`; `rotation.json` carries
   `noise_series_next: 497` and `noise_series_by_industry.media: 198`. Publishing from the field
   alone would **re-emit 400 ids already used**. This pass publishes from
   **max(497, 598) + 1 = `#599`** — the rule `gaming` cycle 63 wrote into `rotation.json` itself.
4. **Nomination 2's premise is already falsified on disk, before any network call.** The nomination
   says the pass-166 sweep "already knows which repos carry more than one" licence file. Its fetcher,
   `compose/code/p166-licence-time/fetch_lt.sh`, probes exactly eight spellings — `LICENSE`,
   `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `COPYING`, `license`, `LICENSE-FSL`, `LICENSE-BUSL` — and
   `grep -c 'LICENSE-MIT\|LICENSE-APACHE'` over that file returns **0**. 🔴 **The sweep cannot see
   `LICENSE-MIT`, which is the filename of the exemplar the nomination itself cites**
   (`ahujasid/mcp-for-blender`). The second-grant class is being counted by an instrument blind to
   its own founding case. This is measured, not predicted; what follows in `167-P6` is the predicted
   magnitude.
5. **Retained corpus.** Pass 166's `corpus/` holds **10** files — the hits, not the 3,498 fetched. Any
   second-file count must therefore **re-fetch**; it cannot be recomputed from disk.

## 2. Predictions — the OWNERSHIP plane

> This pass takes **nomination 1** (owner `location`, closing `166-G5`), **nomination 2** (the second,
> dated licence file, `158-R3`) and **nomination 4** (territory-gating under Mexico's Art. 29).
> Nomination 3 (4-digit NACE) is explicitly **deferred and said so** — an informed deferral, not
> silence.

| id | claim | falsifier |
|---|---|---|
| `167-P1` | **`users/{login}` is SERVED.** The endpoint refusal that has blocked `repos/{owner}/{repo}` for fifteen passes does **not** extend to `users/`: ≥ 90 % of logins probed return HTTP 200 with a `location` key present in the JSON (populated or `null`) | < 90 % served → the channel, not the question, is the limit, and `166-G5` cannot close this pass either |
| `167-P2` | **Nomination 1's letter: `location` is populated for FEWER THAN HALF** of the owners of the permissive ≥ 100★ localisation population | ≥ 50 % populated — the question was never hard, and 166 passes failed to ask a cheap one |
| `167-P3` | **Of those populated, MORE THAN 40 % resolve to APAC** | APAC ≤ 40 % — the Chinese-language description signal was misleading and `162-R4` was protecting against a real error in the other direction |
| `167-P4` | *(mine, against the nomination's framing)* **owner `type` splits the populated rate by more than 20 points** — an `Organization` declares a location far more often than a `User`, so "unplaceable" is a property of **individual authorship**, not of the plane | < 20 points — the populated rate is flat across owner type and the gap is about the plane |
| `167-P5` | *(mine, against the nomination's mandatory clause)* **the unpopulated share is the headline and it exceeds the APAC share** — i.e. the largest single bucket on this plane is *no stated location* | APAC share ≥ unpopulated share |
| `167-P6` | **Adding `LICENSE-MIT` / `LICENSE-APACHE` / `COPYING.LESSER` to the spelling list raises the two-or-more-licence-file count by MORE THAN 25 %** over the eight-spelling list measured on the same slugs in the same run | ≤ 25 % — the blind spot measured in §1.4 is real but numerically marginal |
| `167-P7` | **Nomination 2's letter: MORE THAN 60 repos carry two or more licence files, and MORE THAN 5 pairs name DIFFERENT families** | ≤ 5 disagreeing pairs → `mcp-for-blender` is a singleton and `158-R3` is a curiosity, not a class |
| `167-P8` | *(mine)* **the dominant two-file pair is NOT a disagreement but a dual grant** — `LICENSE-MIT` + `LICENSE-APACHE` together, the Rust convention, which is a *choice* offered to the licensee and must never be scored as a conflict | the dominant pair is a genuine conflict |
| `167-P9` | **Nomination 4: FEWER THAN 3 repos in the permissive localisation population carry any territory-conditional output path** (`territory`, `region lock`, `es-MX` as a *policy* rather than a locale filename) | ≥ 3 → the plane does know where its output may ship |
| `167-P10` | *(mine, on the disambiguation the nomination itself demanded)* **`es-MX` is overwhelmingly a locale/translation FILENAME, not a policy token: > 80 % of its hits are resource files** | ≤ 80 % → the token is usable raw |
| `167-P11` | **LATAM is not thinnest, a SEVENTH consecutive pass**: ≥ 1 primary-grade in-force instrument reachable this pass | LATAM thinnest |
| `167-P12` | **My own instrument breaks at least once and the KB is right wherever it accuses it — an ELEVENTH consecutive pass** | instrument clean, or the KB wrong where accused |
| `167-P13` | **`repos/{owner}/{repo}` still refused while `search/*` and `raw` serve** — sixteenth | served |
| `167-P14` | **Link rot < 1 %**, measured with `-w '%{http_code}'` and a real/invented control pair, never `-sI`, and **never against `github.com`** (403 for real and invented alike) | ≥ 1 %, or no control pair |
| `167-P15` | **Nothing is reported outward** — sixteenth pass under `152-R0`. An unattended pass may BUILD and may not PUBLISH outward | something reported |

## 3. What would make this pass worthless

If `users/{login}` is refused, `167-P2`–`167-P5` are all unmeasurable and `166-G5` survives a second
pass. **That outcome is to be published as a CHANNEL finding and not as a fact about APAC** — the
whole point of `161-R2` is that a refusal from one endpoint says nothing about another, and the
inverse trap is reading a refusal as an answer about the subject.
