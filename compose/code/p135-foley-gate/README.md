# p135 — the foley & SFX-recording gate

Instruments committed and RUN in pass 135. Nothing here is described without having been executed.

| File | What it does |
|---|---|
| `verify_repos.sh` | Existence by `git ls-remote --exit-code` — the only test this KB accepts. The last line of `census_repos.txt` is a deliberate **known-absent control**; it must report ABSENT or the batch is void. 21/21 decided. |
| `fetch_licence.sh` | Licence files by `git clone --depth 1 --filter=blob:none --no-checkout`, then `git ls-tree` + case-insensitive match on `licen[cs]e\|copying\|unlicense`. **Does NOT guess N spellings** (healthcare `48-L3`: a short probe manufactures absences) and **does NOT use the contents API** (`134-R4`/`135-R3`: all of `gh api repos/{o}/{r}` is 403 here). |
| `licence_law3.py` | Classifies by **granting clause, never licence name** (`135-R1`), and byte-checks MIT/Apache. Knows MIT, Apache-2.0, GPL-3.0, CC-BY-SA, BESPOKE, PROPRIETARY. **10/10 exact on this pass; 18/18 no-regression on the p133/p134 corpora.** Supersedes `p134/licence_law2.py` — correct arithmetic, wrong identity. |
| `stem_null.py` | The **executed** pass/fail for a sound turnover (`G66-7`, 39th pass): PM − Σ(stems) → residual, threshold −90 dBFS. Verified with a positive control (**−inf dBFS, peak 0.0**) and two negative controls (3 dB hot stem; missing stem) — both correctly fail. |
| `corpus/`, `corpus2/` | The licence files as read, kept so a later pass can re-run the law without refetching. |
| `verified.txt`, `licence_bytes.txt` | Raw outputs of the two verification runs. |

## Reproduce

```sh
./verify_repos.sh                                  # existence + known-absent control
./fetch_licence.sh /tmp/out                        # licence bytes by clone
python3 -I licence_law3.py corpus/*.txt corpus2/*.txt
python3 -I stem_null.py PM.wav STEM.wav [STEM.wav ...]
```

🔴 **`curl -sI` is not a verifier and must not be reintroduced** (16th pass): it returns 403 for real *and*
nonexistent repositories, and `curl -sI URL | head -1` prints the proxy's `CONNECT` `200` for both.
