# pass 175 — the PATH-BOUND-GRANT plane

Four nominations from pass 174, all four taken. **Nomination 1 was paid BEFORE the seal commit,
because it asked to be**, and the result is in `compose/predictions_pass175.md`.

## What is here

| file | what it is |
|---|---|
| `all145.tsv`, `already20.txt`, `screen125.tsv` | the Apache tail reproduced off the committed oracle: **145** rows outside the published 11,000–12,200 B band, **20** read by pass 174, **125** remaining — **2 above the band, 123 below** |
| `fetch_one.sh`, `fetch_log125.tsv`, `bodies/` | the 125 fetched. **125 of 125 fetched byte counts match the oracle's recorded count** (179 of 179 across both passes). Trunks resolved: `main` 82, `master` 35, `develop` 3, and `python-main`, `mainline`, `latest`, `devel`, `backup` one each — **5 repositories the three-guess reader would have missed** (`173-R3`) |
| `composite125.py`, `composite125.json` | pass 174's composite detector over the 125: **1 composite of 125** |
| `scope2.py` | 🥇 **`175-D1`** — the same windows re-classified with URLs excluded, over the union of both passes' bodies. **11 published as path-bound → 3 genuine, 8 URL-only.** Both controls printed |
| `appendix.py` | `175-P3`/`175-P4`/`175-D3`: what the byte DEFICIT is. 29-row cluster at 10,172–10,174 B, **29 of 29** complete, **0** with the appendix, **11,357 − 10,174 = 1,183 B** |
| `incomplete.txt` | the 5 sub-band files with **no operative grant** — 4 are the Apache **file-header boilerplate** |
| `needstext.tsv`, `needstext_in.tsv` | the **285** withheld `NEEDS-TEXT` repositories, reproduced from `169-R3`'s own predicate |
| `probe_family.sh`, `fam_log.tsv`, `retry429.tsv`, `retry429_out.tsv`, `ctrl.tsv` | nomination 3: **1,995 probes = 285 × 7 family-named extensions. 0 hits.** 88 `429`s re-probed serially → **88 of 88 → 404** (`175-D4`). Positive control `veraPDF` `LICENSE.GPL`/`LICENSE.MPL` → **200/200**, discriminating control `LICENSE.NOPE` → **404** |
| `fetch_primary.sh`, `nt_log.tsv`, `nt_bodies/`, `preamble.py` | 🥇🥇🥇 the 285 **READ** — 285 of 285, zero failures. **262 grant below the preamble; 23 do not** |
| `nogrant_audit.txt`, `nogrant_bodies.txt` | the 23, classified by reading every one, and cross-checked against this KB's own rows: **23 of 23 are published**, and the KB is right on **9 of the 11** that grant nothing |
| `gapdist.py` | **`make coverage`** — nomination 4, zero network calls, dated by `## ` section and never by `git blame` (`172-R1`). **17.4 % → 29.9 % → 65.6 %, ratio 3.78×, containment control 0** |
| `saturation.py` | **`make sat`** — `175-R4`: 27 factual tokens from this pass's eight web searches against the eight content files **before** this pass wrote. **24 already held (88.9 %)**. ⚠️ Run it BEFORE writing; afterwards it returns 27/27 by construction |
| `cand175.txt`, `verify175.sh`, `lic175/` | the 14 candidate repositories, verified by **reading the licence file**: 9 new rows, 2 third-party disagreements, 3 with no licence file |

## The four results, in one line each

1. **Nomination 2 lands on nothing it predicted, and the mechanism is a population boundary.** It
   projected **~62** path-bound sub-grants over the remaining 125 and set its bar at **≥ 50**; the
   answer is **1**. The 10-of-20 rate was measured on byte **EXCESS** and applied to a population that
   is **98.4 % byte DEFICIT** — and the rate itself held exactly where bytes allowed it (**50.0 %**
   above the band, **0.0 %** below). **`175-P1` HIT on both clauses.**
2. **Nomination 2's own headline needed correcting first.** `174-R4`'s *"10 of 20 bind a NAMED PATH"*
   is **3 of 145** once the Apache licence's own URL stops counting as a path (`175-D1`) — **and that
   makes `174-P2`, published as REFUTED at 50 %, a HIT at 15 %.**
3. **Nomination 3 is 0 of 285, with four controls, and the question it should have asked is answered
   instead.** `174-R5` is a `veraPDF` singleton. The **262 of 285** withheld repositories grant
   plainly below the preamble; of the 23 that do not, **10 refuse outright** and **all 23 are published
   catalogue rows**. 🥇 **A withheld row is not a safe row, it is an unchecked row.**
4. **Nomination 4 CONFIRMED at 3.78×, monotonic.** `ACCUSATIONS: 0` is a statement about the catalogue
   as it stood at **pass 170**, and `make coverage` now prints that qualification alongside it.

## The instrument broke six ways (`175-P7`, a NINETEENTH consecutive pass)

`175-D1` a URL in the grant's own boilerplate read as a path — **it cost the previous pass its
headline**; `175-D2` `xargs -I{}` aborted by an apostrophe at **145 of 285** while printing `DONE`
with a plausible count; `175-D3` `END OF TERMS AND CONDITIONS` read as a completeness test when it is
a separator (**10 reported, 5 real**); `175-D4` **88 of 1,995** probes `429` and counted as `404` —
the sweep rate-limiting **itself**; `175-D5` a licence-family table with no **SIL OFL 1.1** entry (two
false negatives) and a `LICENSE.txt` that is a **Hugging Face model card**; `175-D6` a secondary-source
disagreement about India's 3-hour scope, recorded unresolved. **Two of the six would each have
published a clean-looking zero.**

## Quality

`curl` was used only against `raw.githubusercontent.com` (`171-R1`). **`gh api repos/⟨slug⟩/contents`
is 403 with a per-repository SCOPE message, probed and printed before the seal** — so nomination 3's
spelling list is irreducibly a guess, and that is stated rather than worked around. **No primary legal
text was read; all four regions are cited from secondary commentary and publication dates
(`Trend 757`). EUR-Lex: a 40th consecutive pass.** Nothing was reported outward (`152-R0`, 24th pass).
