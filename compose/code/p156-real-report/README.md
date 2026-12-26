# p156-real-report — the enforcement replay

Nomination 2 for pass 156 asked for the generator to be run **against a real platform's published
Article 28 report**, to pay `G66-7` at last. The reports turned out to be real, published, **and
already enforced against** — and also **unreachable from this environment**. This directory is what
that produced.

## Files

| file | what it is |
|---|---|
| `enforcement.json` | the 2026-07-24 enforcement action, as measured. **SOURCE GRADE: SECONDARY** — see below |
| `adapter.py` | published-document shape → the keyed shape `p155-article28/validate.py` reads, + the deadline rule with **both** branches of 民法 143(2) |
| `enforcement_replay.py` | replays the regulator's grounds through pass 155's validator — **11/11 cases**, with controls and the matched 区分 pair |
| `deadline_external.py` | pass 155's deadline function against the deadline **総務省 actually applied**, plus 10 hand-written cases |
| `verify_repos.sh` | existence + licence by bytes for every repository this pass cites, in **11 spellings** |
| `published_shape.json`, `adapted_report.json` | generated; **structure real, numbers invented** |

## Run

```sh
python3 -I deadline_external.py      # exit 0; shows pass 155 wrong in 3 proviso cases
python3 -I adapter.py v2026          # writes published_shape.json + adapted_report.json
python3 -I ../p155-article28/validate.py adapted_report.json --revision v2026   # exit 0
python3 -I enforcement_replay.py     # exit 0; 11/11 cases produce the expected check
./verify_repos.sh owner/repo ...
```

## The finding

The grounds of the 勧告 are **公表すべき事項の全部又は一部が欠けていた** — required matters
**missing**. Replayed, that fires **C1/C2/C3**. `156-P2` predicted **C4**, the 区分 partition check,
"because partitioned counts are the expensive part". **The cheapest check in the validator is the one
that was enforced against five of the largest platforms on Earth.** Pattern 451 reverses the build
order accordingly.

## Source grade — read before citing anything here

* The primary press release (`www.soumu.go.jp/menu_news/s-news/01ryutsu02_02000483.html`) is
  **unreachable**: resolver **NXDOMAIN**, agent proxy **`connect_rejected`/403**, `WebFetch`
  **ENOTFOUND**. All three are facets of one network allow-list and **none is the origin refusing**
  (`155-R9`, refined).
* It is **mirrored nowhere on GitHub**: `"01ryutsu02_02000483"`, `"公表義務の違反に係る勧告"`,
  `"総情適第24号"` and `"情報流通プラットフォーム対処法第28条"` each returned **0** (`156-G5`).
* Therefore every field in `enforcement.json` comes from **WebSearch summaries of news and law-firm
  write-ups**. Per `147-R5` nothing here is presented as a verbatim quotation of the press release,
  and the **3-vs-5 contradiction is carried unresolved** as `156-G1`.
* By contrast the **statutory** text used here is primary and cited with repository, path and bytes:
  著作権法 13 from `lexifina/japan-law` `act/1970/048/art-013.md` (1,048 B, CC0-1.0); the designation
  roster from `incore-database/incore-database.github.io` `data/policies/3116.md` (9,735 B,
  unlicensed, a scrape of the ministry page).

## Instrument defects, recorded in the files that had them

* **`156-D1`** — a hand-computed deadline literal in `deadline_external.py` was itself off by one
  (the corresponding day, not the day before). Caught **only** because two independent implementations
  agreed against it. *A hand literal is not automatically the oracle.*
* **`156-D2`** — `enforcement_replay.py` expected the renumbered document to fail at the **validator**;
  it is refused at the **adapter**, which is the safer boundary. The code was better than predicted.
* **`156-D3`** — a third expectation omitted `C2` where promoting 5号 also leaves 自己評価 absent.
* **`156-D4`** — census totals **inferred** from one query's offset instead of measured; wrong by 6
  and 3. Corrected in `repos/trending.md` with measured values.

**Three of the four are in the ORACLE, not in the code under test.** When the instrument is a
predicate over someone else's checker, the expectation is the fragile part.
