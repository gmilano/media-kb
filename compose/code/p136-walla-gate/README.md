# p136 — the walla gate

Instruments for pass 136 (walla, loop group & crowd voice).

- `census_repos.txt` — 17 repos. **The last line is a deliberate KNOWN-ABSENT control** (`133-R2`/`134-R4`):
  without it, a broken probe and an empty plane look identical. It correctly reported ABSENT.
- `verify_repos.sh` — existence via `git ls-remote --exit-code`. **The only existence test this KB accepts.**
  `curl -sI` is NOT a verifier (17th pass): it returns 403 for real AND nonexistent repos.
- `fetch_licence.sh` — licence bytes via CLONE, never the contents API (`gh api repos/{o}/{r}` = 403,
  `135-R3`). Lists the whole tree and matches case-insensitively; a short spelling probe MANUFACTURES
  absences (healthcare `48-L3`: `raw` is case-sensitive).
- `licence_law3.py` — **unchanged from p135, deliberately.** Matches grant CLAUSES, not licence names.
  Re-verified this pass: **21/21 no-regression on the p135 corpus.**
- `corpus/` — the 15 licence files read this pass, as fetched.
- `licence_bytes.txt` — raw output of the licence fetch.

## What this pass measured about the instruments

🔴 **`136-R2`: the byte arithmetic measures TYPOGRAPHY, not TERMS.** `myshell-ai/OpenVoice` reads 1,057 B
against a predicted 1,076 and is **MIT verbatim by grant clause**. The −19 decomposes exactly:

    -15   reflowed to 6 lines where the GitHub template uses 21 (newlines)
    + 8   4 typographic curly quotes at 3 UTF-8 bytes each where ASCII spends 1
    ----
    -19   and not one byte of it is a change in terms

Reproduce:

    python3 -I licence_law3.py corpus/myshell-ai_OpenVoice.txt
    python3 -I -c "d=open('corpus/myshell-ai_OpenVoice.txt','rb').read(); \
      print(len(d), d.count(b'\n'), sum(1 for b in d if b>127))"
    # -> 1057 6 12

**Use the arithmetic as a modification DETECTOR and then read the file.** Of four deltas this pass, one was a
third-party attribution rider (EmotiVoice, +3,000 B), one was terms removed (VoxCPM, −34 B), one was bundled
third-party licences (rhubarb-lip-sync, +26,772 B) and one was typography alone (OpenVoice).

## The channel note that cost this pass its biggest near-miss

🥇 **`search/repositories` indexes metadata only and CANNOT see a craft that lives in file content.**
`walla sound` = 3 repos on Earth; `search/code` on `"loop group" walla` = 481 results, top two being
Apache-2.0 practitioner craft documents in a repo returned **0 times in the top 30** for every craft noun.
**Run `search/code` before publishing any craft-tier zero.** Read results by PATH, not by count.
