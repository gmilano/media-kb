# REPO-scoped repair (pass 164). Pass 163 repaired ROWS; a row is not the unit, the REPO is.
import re,sys
EDITS={
 # file, line (1-based), old licence-cell text -> new text. Verified by bytes 2026-12-26.
 ("agents/top.md",365):   ("| MIT |","| 🔴 **GPL-3.0-or-later** (`pyproject.toml`; `LICENSE` 35,149 B) — *this cell said `MIT`; `LICENSE-MIT` 1,410 B opens \"**was** released under the MIT License\"* |"),
 ("agents/top.md",392):   ("| MIT |","| 🔴 **GPL-3.0-or-later** (read 2026-12-26) — *said `MIT`* |"),
 ("agents/top.md",3416):  ("| **MIT** |","| 🔴 **GPL-3.0-or-later** (read 2026-12-26) — *said `MIT`* |"),
 ("agents/top.md",5400):  ("| MIT |","| 🔴 **GPL-3.0-or-later** (read 2026-12-26) — *said `MIT`* |"),
 ("agents/trending.md",9704):  ("| **MIT** |","| 🔴 **GPL-3.0-or-later** (read 2026-12-26) — *said `MIT`* |"),
 ("agents/trending.md",11986): ("| MIT |","| 🔴 **GPL-3.0-or-later** (read 2026-12-26) — *said `MIT`* |"),
 ("agents/trending.md",12019): ("| MIT |","| 🔴 **GPL-3.0-or-later** (read 2026-12-26) — *said `MIT`* |"),
 ("agents/trending.md",8786):  ("| **MIT** (`LICENSE`, 1,083 B) |","| 🔴 **AGPL-3.0** (`LICENSE`, **34,523 B**, read 2026-12-26; badge `AGPL-3.0`) — *this cell said `MIT` (1,083 B); pass 163 repaired `agents/top.md:4884` and left THIS row live* |"),
 ("agents/top.md",10252): ("| MIT (1,020 B norm.) |","| 🔴 **GPL-3.0** (`LICENSE`, **34,674 B**, read 2026-12-26) — *said `MIT`; and this KB's own correction row said **AGPL-3.0**, which is also wrong (`164-R3`)* |"),
 ("repos/trending.md",9074): ("| MIT |","| 🔴 **`MIT AND OpenLDAP AND BUSL-1.1`** (SPDX, `LICENSE` 468 B, read 2026-12-26) — *said `MIT`; pass 163 repaired other rows and left THIS one live* |"),
}
done=[]
for (f,ln),(old,new) in sorted(EDITS.items()):
    lines=open(f,encoding='utf-8').read().split('\n')
    s=lines[ln-1]
    if old not in s:
        print(f"  SKIP  {f}:{ln}  pattern not found: {old!r}"); continue
    lines[ln-1]=s.replace(old,new,1)
    open(f,'w',encoding='utf-8').write('\n'.join(lines))
    done.append(f"{f}:{ln}")
    print(f"  OK    {f}:{ln}")
# the kprompter correction row: AGPL-3.0 -> GPL-3.0 (the row's own BADGE cell was right)
f,ln="agents/top.md",13792
lines=open(f,encoding='utf-8').read().split('\n')
if "**AGPL-3.0** 34,674 B" in lines[ln-1]:
    lines[ln-1]=lines[ln-1].replace("**AGPL-3.0** 34,674 B",
      "**GPL-3.0** 34,674 B 🔴 *(this cell read `AGPL-3.0` until pass 164; the badge cell was right — `164-R3`)*",1)
    open(f,'w',encoding='utf-8').write('\n'.join(lines)); print(f"  OK    {f}:{ln} (AGPL->GPL)"); done.append(f"{f}:{ln}")
else: print(f"  SKIP  {f}:{ln}")
print(f"\nrepaired {len(done)} live rows across 4 repositories")
