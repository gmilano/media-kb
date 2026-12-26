# p165 — the manifest sweep and the repo-scoped repair gate

Two instruments, one conclusion each. Both were wrong before they were right, and the
corrections are the finding.

## 1. `census.py` → `parse_manifests.py` → `classify2.py` → `adjudicate.py`

The nomination asked whether the **manifest** (`pyproject.toml`, `package.json`,
`Cargo.toml`, `composer.json`) reveals licence defects the licence-file readers miss. It
was made mandatory on the strength of one repo, `ahujasid/mcp-for-blender`, whose
`pyproject.toml` says `GPL-3.0-or-later` where this KB said MIT.

Swept over all **4,121** distinct slugs: 1,984 manifests in 1,834 repos, then every
licence-file spelling for the 1,218 repos that declare a licence — 1,209 files in 1,132
repos, **73 of them carrying two or more licence files**.

**Result: 53 manifest-vs-file disagreements, and the manifest is the WRONG side in 48 of
them.** Adjudicated against what this KB actually publishes: **zero genuine KB defects.**
The manifest is a decorative field — `{"license":"MIT"}` is a scaffold default that
nobody updates when the project relicenses, while the LICENSE file is the operative
grant. `mcp-for-blender` is right about its manifest *and* ships a `LICENSE-MIT` that
says in words that the MIT grant covers versions "up to and including" a past release.
It is the exception that the nomination mistook for the rule. **`165-R2`.**

## 2. `repo_gate.py` + `pre-commit`

The 164-R2 rule — *the repair unit is the REPO, not the ROW* — made executable. Fails a
commit when one row carries a bare permissive licence for a repo that another row says
is copyleft or source-available.

First run: **7 defects, of which 5 were my own instrument.** Each false positive has a
distinct mechanism, and each is now enforced in code:

| mechanism | repo that exposed it | rule |
|---|---|---|
| a second project named in **prose**, owning its own licence | `acoustid/acoustid-server` (fed by `chromaprint`, LGPL-2.1), `blender/cycles` ("the Blender app", GPL-2.0+) | `165-R6` |
| the qualification lives in a **different column** than the licence | `PostHog/posthog` — licence cell `MIT Expat`, *next cell* `ee/` | `165-R7` |
| a case-sensitive family pattern | `cta-wave/device-observation-framework` — `COMMONS CLAUSE` vs `Commons Clause`, same licence, both written by this KB | `165-R8` |
| a licence claim taken from a **prose cell** | `catalalang/catala` — accused off a sentence about film tax credits | `161-R5`, reproduced in my own gate |
| a gate reading a **cached census** | the repair itself — gate reported pre-repair state after a correct repair | `165-R9` |

After those five: **2 defects, both genuine, both verified by bytes** —
`gfargo/lights-pi` and `inovector/mixpost`, each **AGPL-3.0, `LICENSE`/`LICENSE.md`
34,523 B**, title line *GNU AFFERO GENERAL PUBLIC LICENSE Version 3*, containing
`remote network interaction` (`164-R3`'s correct discriminant), badge `AGPL-3.0` on the
independent `search/repositories` arm. **Both repaired in place**; the gate then exits 0.

Both repos were already named by pass 163 *and* pass 164. **They have now been "found"
five consecutive passes while a live bare-permissive row survived every repair** — which
is why this is a gate and not another audit.

## Reproduce

```
python3 -I compose/code/p165-manifest-gate/repo_gate.py .    # exit 1 on any defect
ln -sf ../../compose/code/p165-manifest-gate/pre-commit .git/hooks/pre-commit
```
