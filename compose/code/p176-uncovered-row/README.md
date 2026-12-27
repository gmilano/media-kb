# p176 — the UNCOVERED-ROW plane

Pays pass 175's nomination 1, which was a **bill** rather than a question: `make gate` has printed
`ACCUSATIONS: 0` five times over an oracle that is the pass-170 fingerprint, while `make coverage`
measures **18.3 %** of catalogued slugs absent from it (**65.6 %** over the last ten passes).

## What ran

| script | what it does | result |
|---|---|---|
| `refingerprint.py` | re-fingerprints the **780** absent slugs. Stage A = 8 spellings on the trunk resolved by `git ls-remote --symref`; **stage B** = 23 more spellings, then `master`/`main` as guesses **only where HEAD did not already resolve to one** (`173-R2`, `173-R3`) | 23,088 probes · 26 unreachable · **157 grants** · **597 with no file** · 64 raw `429`s |
| `accuse.py` | compares the licence **cell** published in the eight content files against the **file** this pass read. Does **not** reuse the census (`172-R3`) | **189 agree · 1 accusation raised · 0 upheld** |
| `small_sweep.py` | nominations 3 and 4 on two named small populations: the **26** bare `NOASSERTION` cells, and the **40** sub-1,500 B grant-by-reference candidates | see `bodies_n3/n3.json`, `bodies_n4/n4.json` |

## Channel facts, measured before the seal

- `gh api repos/⟨slug⟩` **and** `repos/⟨slug⟩/license` → **403, per-repository SCOPE**, for a live
  repository. A single call per slug would have replaced this whole method (`174-R3`, 6th).
- `search/repositories` `repo:` → **422** for three live repositories *whose licence bytes this pass
  holds*, **byte-identical** to the body returned for an invented slug, while a fourth live
  repository answers **1**. The 422 says nothing about existence (`168-R5` / `174-D3`, both controls).
- **`curl -sI` works here, and the trap is the FIRST status line**: through the agent proxy it prints
  `HTTP/1.1 200 Connection Established` *and then* the origin's real status. Use
  `-o /dev/null -w '%{http_code}'`.
- Every regulator / publisher host this pass needed — `eur-lex.europa.eu`,
  `reutersinstitute.politics.ox.ac.uk`, `acma.gov.au`, `www.ebu.ch`, `kcc.go.kr`, `www.gov.br` —
  returns **`connect_rejected`, HTTP 403** from the session's network settings, while `pypi.org`,
  `registry.npmjs.org`, `api.github.com` and `raw.githubusercontent.com` answer. ⚠️ **This KB already
  held that fact (`connect_rejected` ×38, `egress` ×121) and pass 176's nomination 2 asked for it
  anyway** — `174-R1` aimed at the author rather than the nomination.

## Defects this pass introduced and fixed in-pass

- **`176-D1`** — `make novel`'s layer 2 was case-sensitive on the query and case-folded on the corpus
  (`NOASSERTION` → token×0 beside raw×1,534), and the raw counter was broken the other way
  (`commons` → token×355 beside raw×265). **Fixed in `p174-absent-exemplar/novel.py`.** Found
  *before* the seal and recorded there.
- **`176-D2`** — `COPYRIGHT` ranked above `COPYING.md` in the spelling list produced this pass's only
  accusation. `COPYRIGHT` is an **attribution** file, not a grant file (`165-R12`'s class).
- **`176-D3`** — a refusal detector keyed to *"may not use"* fires on Apache-2.0's own compliance
  sentence; **35 flagged, a small fraction real**. Every refusal claim published this pass was
  hand-read.
- **`176-D4`** — a bare project NAME used as a key matched `dub-anything`'s *VoiceStudio* to the wrong
  repository. `173-R7`, reproduced one pass after reading it.
- **`176-D5`** — the title-line family screen cannot see the **92** sub-band rows whose title is a bare
  heading, which is where the standards layer lives.
