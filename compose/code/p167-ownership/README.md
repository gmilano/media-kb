# Pass 167 — the OWNERSHIP plane

Instruments for the pass that closed `166-G5` (who owns the permissive localisation code),
counted the second-licence-file class (`158-R3`), and read Mexico's Article 29 verbatim.

## The channel, first — because it determines what everything else is worth

| call | result | class |
|---|---|---|
| `repos/{owner}/{repo}` on an **unattached** repo | 403 *"GitHub access to **this repository** is not enabled… use `add_repo`"* | **repository SCOPE** — liftable |
| `repos/{owner}/{repo}` on an **attached** repo | **200**, serves `license`, `stargazers_count`, `owner.type` | ✅ served |
| `users/{login}`, `orgs/{org}` | 403 *"This GitHub API **path** is not available"* | **PATH class** — not liftable |
| `git clone` over the proxy | ✅ succeeded | read channel |
| `git push` over the proxy | 403 *"not in this session's authorized repository set"* | **write channel — separate** |

**`167-R1`: a 403 is not a diagnosis; read the message. And a successful clone is not evidence of push
access — verify the WRITE channel before the research phase.**

## `locsweep2.py` — the owner-location TEST oracle

`search/users` does not return `location` in its payload (21 keys, none of them `location`) but it
**honours the `location:` qualifier**. That makes it a **test** oracle: it confirms a guessed value and
can never enumerate the stored one. **`167-R2`: an absence from it is an absence of the GUESS.** Hence
`UNPLACED-BY-PROBE` everywhere in this pass's output, never "no location".

Measured, and what made the pass affordable:
- repeated `location:` qualifiers **OR** — `user:netflix location:China` 0, `location:"United States"` 1,
  the two together 1 (which excludes AND *and* first-wins, both of which give 0);
- the documented **256-char query ceiling is not enforced** — 80 `user:` qualifiers at 1,280 chars
  return 80. So one request carries a whole region.

`locsweep.py` is **v1, kept deliberately**: one request per batch × term, ~4 h, superseded. Its
partial log is `locsweep_v1_partial.log`.

**Controls in every run** (without them a malformed qualifier and an empty population look identical):
bare `user:` batch must equal batch size (**40/40**); a known-positive term must exceed 0; a must-miss
term must return 0; errors counted (**0**); cross-region ambiguities counted (**0**).

**Result:** APAC 60 · EMEA 38 · North America 21 · **LATAM 0** · **UNPLACED 200 of 319 (62.7 %)**.
The LATAM zero is controlled: the same terms return 272,989 for `location:Brazil`, 60,001 for `Mexico`.

## `fetch_multi.sh` — the second-licence-file sweep

Two arms over the same 4,142 slugs in the same run. Arm A is the pass-166 eight **unchanged**; arm B
adds the spellings arm A cannot see — including `LICENSE-MIT`, the filename of the exemplar pass 166's
own nomination cites (`167-R8`, measured on disk before the first network call).

**37 repos (arm A) vs 107 (arm B): +189.2 %.** Then all 217 files fetched in full and adjudicated by
the **dated clause**, whitespace-normalised: **2 of 217, both the same project under two slugs.**

🔴 **`167-R7` — the REUSE `LICENSES/` directory is a reference shelf, not a grant.** 21 of the 107 are
REUSE repos; a gate reading a second licence file as a second grant would relabel `KDE/kdenlive` and
`KDE/krita` (both GPL-3.0 by `COPYING`) as MIT. This KB reads `COPYING` and has them right.

## `mx/` — Mexico's Article 29, primary-grade text in a secondary container

`dof.gob.mx` and `diputados.gob.mx` both answer `000` at the network layer for real **and invented**
paths alike (`165-R14`), so the statute was reached as a mirror via `search/code`. **Two independent
mirrors agree on Article 29 character-for-character** (354 B vs 358 B — the delta is exactly mirror B's
two markdown bold markers). Both headers read *"Nueva Ley publicada en el Diario Oficial de la
Federación el 22 de mayo de 2026"*, **confirming this KB's published date**.

`inteligencia` = 0 and `artificial` = 0 in **both** mirrors, against positive controls in the same
batch (`Artículo` 87, `audiovisual` 156/157). **The statute binds who performs, and never mentions AI.**

## Files

| file | what it is |
|---|---|
| `build_pop.sh` | population probe — **star floor only, no licence qualifier** (`166-R10`) |
| `locsweep2.py`, `locations.json` | the location oracle and its output, with controls and error counts |
| `locsweep.py`, `locsweep_v1_partial.log` | v1, superseded, kept as the record of why v2 exists |
| `fetch_multi.sh`, `multi_hits.tsv`, `multi_analysis.json` | the two-arm licence-file sweep |
| `fetch_full2.sh`, `multi_targets.tsv` | full-text retrieval of all 217 files for dated adjudication |
| `verify_agents.sh`, `agent_lic.tsv` | per-agent licence read from the FILE, with the AGPL-only clause as discriminant (`164-R3`) |
| `dub_captor.json` | the `dub` captor census — 76 of 78 non-localisation |
| `orphan_detect.py` | row hygiene; finds a header by the SEPARATOR row, not by fixed look-back (`166-R5`) |
| `terr.tsv` | the territory-gating probe with its `language` positive control (`167-P9`) |
| `mx/` | the two statute mirrors |

## Five instrument defects this pass

1. `nohup … &` returned **exit 0** while the child was reaped — a launcher's exit code is not the job's.
2. A **bracket expression over a multi-byte character** (`Art[íi]culo`) matched 0 where the file has 87.
   **It fails closed**, which is indistinguishable from absence.
3. A **transient failure and a structural refusal** collapsed into one return value — in a data query
   that manufactures an `UNPLACED` owner, inflating the mandatory headline number.
4. The **captor detector contained the captor** — a regex with `dub` matched `dubbo`, scoring the
   captor class at 3 % instead of 97 %.
5. **`README.md` as a liveness artefact** — `sloria/TextBlob` ships `README.rst`,
   `renich/LeyesMexicanas` ships none; both were briefly published as dead.

In all five the KB's published values were right where the instrument accused them.
