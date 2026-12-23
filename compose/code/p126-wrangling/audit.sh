#!/usr/bin/env bash
# Pass 126 pre-commit audit. Run from the repo root. Every control prints PASS or FAIL.
cd "$(dirname "$0")/../../.." || exit 2
C="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
pass=0; fail=0
ok(){ echo "  PASS  $1"; pass=$((pass+1)); }
no(){ echo "  FAIL  $1"; fail=$((fail+1)); }
chk(){ [ "$1" = "$2" ] && ok "$3 ($1)" || no "$3 (got $1, want $2)"; }

echo "--- frontmatter ---"
n=0; for f in $C; do head -1 "$f" | grep -qx -- '---' && n=$((n+1)); done; chk $n 8 "C1 frontmatter opens every file"
n=0; for f in $C; do sed -n '2,4p' "$f" | grep -qx 'industry: media' && n=$((n+1)); done; chk $n 8 "C2 industry: media"
n=0; for f in $C; do sed -n '2,4p' "$f" | grep -qxE 'region: (North America|EMEA|APAC|LATAM|Global)' && n=$((n+1)); done; chk $n 8 "C3 region in CLOSED vocabulary"
n=0; for f in $C; do sed -n '2,5p' "$f" | grep -qx 'updated: 2026-12-23' && n=$((n+1)); done; chk $n 8 "C4 updated: 2026-12-23"
n=0; for f in $C; do [ -n "$(tail -c1 "$f")" ] || n=$((n+1)); done; chk $n 8 "C5 trailing newline"

echo "--- growth (no file may shrink) ---"
n=0; for f in $C; do a=$(git show HEAD:"$f" | wc -c); b=$(wc -c < "$f"); [ "$b" -gt "$a" ] && n=$((n+1)); done
chk $n 8 "C6 every content file GREW vs HEAD"

echo "--- market.md regional structure ---"
chk "$(grep -c '^#### Pass 126 ' intel/market.md)" 4 "C7 exactly four '#### Pass 126' blocks"
for r in "North America" "EMEA" "APAC" "LATAM"; do
  chk "$(grep -c "^#### Pass 126 .* in ${r}:" intel/market.md)" 1 "C8 one Pass-126 block named for ${r}"
done
chk "$(grep -c '^### Global players — pass 126 addendum' intel/market.md)" 1 "C9 one Global players addendum"
# each block must sit INSIDE its region subsection, i.e. after that '### <region>' and before the next '### '
python3 - <<'PY' && ok "C10 each Pass-126 block sits inside its own region subsection" || no "C10 regional block placement"
import sys
# A region subsection spans from its own '### <region>' to the NEXT CANONICAL region heading
# (or the Global-players run). It is NOT bounded by the next '### ' of any kind: these sections
# legitimately contain hundreds of inner '### Pass NN ...' headings from earlier passes.
# Measured before changing this gate: the earlier model mis-bounded North America at the first
# inner heading and flagged a correctly-placed block. Data was clean; the gate was wrong.
CANON=('### North America','### EMEA','### APAC','### LATAM')
L=open('intel/market.md',encoding='utf-8').read().split('\n')
# Each canonical heading RECURS in this file (32 occurrences: earlier passes appended their own
# '## Opportunities by region - pass NN' sections, each with its own four '### <region>' headings).
# The canonical block is the FIRST occurrence of each, under the '## Opportunities by region' at the
# top. Measured before changing this gate: keying on the LAST occurrence put all four regions at
# lines 24996+ and flagged four correctly-placed blocks. Data clean; gate read the wrong anchors.
bounds=[i for i,l in enumerate(L) if l.strip() in CANON or l.startswith('### Global players')]
reg={}
for i,l in enumerate(L):
    if l.strip() in CANON and l.strip()[4:] not in reg:
        nxt=[b for b in bounds if b>i]
        reg[l.strip()[4:]]=(i, nxt[0] if nxt else len(L))
if len(reg)!=4: sys.exit(1)
seen=0
for i,l in enumerate(L):
    if l.startswith('#### Pass 126 '):
        who=[r for r,(a,b) in reg.items() if a<i<b]
        if len(who)!=1 or f" in {who[0]}:" not in l: sys.exit(1)
        seen+=1
if seen!=4: sys.exit(1)
# NEGATIVE CONTROL: a block placed in the wrong region must still be caught
probe=list(L); probe.insert(reg['LATAM'][0]+1, '#### Pass 126 (2026-12-23) — x in EMEA: y')
reg2={}
b2=[i for i,l in enumerate(probe) if l.strip() in CANON or l.startswith('### Global players')]
for i,l in enumerate(probe):
    if l.strip() in CANON and l.strip()[4:] not in reg2:
        nxt=[b for b in b2 if b>i]; reg2[l.strip()[4:]]=(i, nxt[0] if nxt else len(probe))
caught=False
for i,l in enumerate(probe):
    if l.startswith('#### Pass 126 '):
        who=[r for r,(a,b) in reg2.items() if a<i<b]
        if len(who)!=1 or f" in {who[0]}:" not in l: caught=True
if not caught: sys.exit(1)   # the gate can no longer fail => it is worse than no gate
sys.exit(0)
PY

echo "--- append-only / ordering ---"
for f in agents/trending.md repos/trending.md; do
  a=$(grep -n '2026-12-23 (pass 126)' "$f" | head -1 | cut -d: -f1)
  b=$(grep -n '2026-12-19 — pass 125' "$f" | head -1 | cut -d: -f1)
  [ -n "$a" ] && [ -n "$b" ] && [ "$a" -lt "$b" ] && ok "C11 $f prepends 126 above 125" || no "C11 $f ordering"
  git show HEAD:"$f" | tail -40 | diff -q - <(tail -40 "$f") >/dev/null && ok "C12 $f history tail unchanged" || no "C12 $f history tail MUTATED"
done
for n in 404 405 406 407 408 409; do chk "$(grep -c "^### Trend $n — " intel/trends.md)" 1 "C13 Trend $n present once"; done
for n in 193 194 195 196 197 198; do chk "$(grep -c "Noise series #$n:" intel/trends.md)" 1 "C14 Noise #$n present once"; done

echo "--- placeholders and orphan rows ---"
# Judged on lines this pass ADDED. Measured before changing: a whole-file scan flags 25 lines,
# and all of them are legitimate -- real table HEADERS (`| Name | Repo | Licence | ... |`, each with
# its separator) plus two QUOTATIONS describing the historical placeholder defect. 0 added by pass 126.
added=$(git diff HEAD -- $C | grep '^+' | grep -v '^+++')
n=$(printf '%s\n' "$added" | grep -c -iE 'Por completar|\[Por definir\]|\| *(Nombre|Name) *\| *Repo *\| *(Licencia|Licence|License) *\|$')
chk "$n" 0 "C15 no placeholder/template row ADDED by this pass"
# NEGATIVE CONTROL: the same predicate must catch a planted placeholder row
printf '%s\n' "+| Nombre | Repo | Licencia |" | grep -qiE '\| *(Nombre|Name) *\| *Repo *\| *(Licencia|Licence|License) *\|$' \
  && ok "C15b placeholder predicate still catches a planted '| Nombre | Repo | Licencia |' row" \
  || no "C15b placeholder predicate has stopped working"
# orphan gate WITH a negative control: must catch a planted orphan and must NOT fire on a legit 2-col table
python3 - <<'PY' && ok "C16 orphan-row gate active (catches planted orphan, ignores legit key/value table)" || no "C16 orphan-row gate"
import re,sys
HDR=re.compile(r'^\|\s*(Nombre|Name|Agent|Repo|Repositorio|Licencia|License)\s*\|')
SEP=re.compile(r'^\|[\s:|-]+\|\s*$')
def orphans(txt):
    # An orphan is a HEADER-shaped row that OPENS a table and has no separator under it.
    # Measured before changing this gate: the previous predicate flagged 4 lines, 0 of them added
    # by this pass and 0 of them defects -- they were data rows and vertical-table ROW LABELS whose
    # first cell is the word Model/Agent/Repo (e.g. `| Repo | WeAreAVP/fixity | OpenFixity |`
    # under a legitimate `| | Predecessor | Successor |` header WITH its separator). Requiring
    # table-START context removes exactly that class and keeps real orphans.
    out=[];L=txt.split('\n')
    for i,l in enumerate(L):
        if not HDR.match(l): continue
        prev=L[i-1].strip() if i>0 else ''
        if prev.startswith('|'): continue          # mid-table row, not a header
        nxt=L[i+1] if i+1<len(L) else ''
        if SEP.match(nxt.strip()): continue        # legitimate header with its separator
        out.append(i)
    return out
# negative control A: a planted orphan MUST be caught
if not orphans("| Nombre | Repo | Licencia |\nsome prose\n"): sys.exit(1)
# negative control B: a legitimate header WITH separator must NOT be caught
if orphans("| Agent | Repo | License |\n|---|---|---|\n| x | y | z |\n"): sys.exit(1)
# negative control C: a vertical-table ROW LABEL must NOT be caught
if orphans("| | Predecessor | Successor |\n|---|---|---|\n| Repo | a | b |\n"): sys.exit(1)
# negative control D: an orphan after a blank line MUST still be caught
if not orphans("prose\n\n| Name | Repo | License |\nmore prose\n"): sys.exit(1)
# the real files
bad=[]
for f in "agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md".split():
    t=open(f,encoding='utf-8').read()
    for i in orphans(t): bad.append((f,i+1))
if bad: print("   orphan rows:",bad[:10]); sys.exit(1)
sys.exit(0)
PY

echo "--- envelope ---"
cmp -s compose/predictions_pass126.md /tmp/claude-0/-home-user-globant-kb/ab9e8595-b94b-5d33-b2c5-aa4566b254cc/scratchpad/envelope126.sealed \
  && ok "C17 envelope byte-identical to the copy sealed OUTSIDE the repo" || no "C17 envelope mutated"

echo "--- instrument ---"
( source compose/code/p126-wrangling/census.sh >/dev/null 2>&1 ) && ok "C18 census.sh imports with no side effects (3043-R6)" || no "C18 import side effects"
source compose/code/p126-wrangling/census.sh >/dev/null 2>&1
census_selftest >/tmp/p126_selftest.txt 2>&1 && ok "C19 census selftest green ($(grep -o '[0-9]* passed' /tmp/p126_selftest.txt))" || no "C19 census selftest"

echo
echo "AUDIT: $pass passed, $fail failed"
[ "$fail" -eq 0 ]
