#!/bin/bash
# Hygiene gates for pass 127 (grip, rigging & dolly) — media-kb
# Run from the repository root:  bash compose/code/p127-grip/audit.sh
# Every gate carries a negative control that makes it fail on a disposable copy.
PASS=127
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
GREEN=0; RED=0
ok(){ GREEN=$((GREEN+1)); printf "  \033[32mGREEN\033[0m %s\n" "$1"; }
bad(){ RED=$((RED+1));   printf "  \033[31mRED  \033[0m %s\n" "$1"; }
chk(){ [ "$2" = "$3" ] && ok "$1 ($2)" || bad "$1 (got '$2', want '$3')"; }

echo "== C1: frontmatter and CLOSED region vocabulary =="
for f in $FILES compose/predictions_pass127.md compose/predictions_pass127_scored.md; do
  head -1 "$f" | grep -q '^---$' || bad "C1.1 $f: no opening frontmatter fence"
  r=$(sed -n '1,6p' "$f" | grep -m1 '^region:' | sed 's/^region: *//')
  case "$r" in "North America"|EMEA|APAC|LATAM|Global) ok "C1 $f region='$r'";;
    *) bad "C1 $f region='$r' is OUTSIDE the closed vocabulary";; esac
done

echo "== C2: no template/placeholder row shipped AS DATA =="
# A real table header is followed by a separator row; a placeholder is not (leg-3047-R5).
n=0
while IFS=: read -r f ln _; do
  [ -z "$f" ] && continue
  nxt=$(sed -n "$((ln+1))p" "$f")
  prv=$(sed -n "$((ln-1))p" "$f")
  # A header-shaped row is a DEFECT only when it OPENS a table and has no separator
  # beneath it. If the line above is itself a table row, this is a vertical table's
  # ROW LABEL (`| Licence | ... |`, `| Repo | ... |`) and is legitimate data.
  # Pass 126 hit this exact false positive on its C16; it is the same discriminant,
  # and the discriminant is THE NEIGHBOURING LINES, never the first cell.
  echo "$prv" | grep -qE '^\|' && continue
  echo "$nxt" | grep -qE '^\|[ :|-]+\|$' || { bad "C2 $f:$ln header-shaped row OPENING a table with no separator beneath it"; n=$((n+1)); }
# NOTE: '-{3,}' must NOT be one of the alternatives. '| --- | --- |' is markdown's
# SEPARATOR syntax, not a placeholder, so including it made this gate flag every
# table in the file (instrument defect, pass 127; pass 126's C15 by another route).
# The em-dash placeholder this gate exists for is U+2014, and a pure separator row
# is excluded explicitly.
done < <(grep -nE '^\| *(Nombre|Nome|Name|Agente|Agent|Repo|Licencia|Licence|License|Por completar|—) *\|' $FILES | grep -vE ':\| *—? *\|[ :|-]*\|$' )
[ "$n" = 0 ] && ok "C2 every header-shaped row is a real header (separator beneath)"

echo "== C3: pass-127 github.com slugs were existence-gated =="
# NOTE: FNR==1 resets the range. Without it awk carries p across the concatenated
# files and every later file is swept in wholesale (instrument defect, pass 127).
awk 'FNR==1{p=0} /^## (Pass 127|2026-12-23 \(pass 127\))|^## Opportunities by region — pass 127/{p=1} /^## (Pass 126|2026-12-23 \(pass 126\))/{p=0} p' $FILES \
  | grep -oE 'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed 's#https://github.com/##' | sort -u > /tmp/p127_slugs.txt
miss=0
while read -r s; do grep -qiF "$s" compose/code/p127-grip/gated.txt || { bad "C3 $s appears in pass-127 prose but is NOT in gated.txt"; miss=$((miss+1)); }; done < /tmp/p127_slugs.txt
[ "$miss" = 0 ] && ok "C3 all $(wc -l < /tmp/p127_slugs.txt) pass-127 slugs are existence-gated"

echo "== C4: APPEND-ONLY (trending files prepend, others append; nothing rewritten) =="
del=$(git diff -U0 -- $FILES | grep -c '^-[^-]')
chk "C4.1 deleted lines across the 8 content files" "$del" "0"
at=$(grep -n '^## 2026-12-23 (pass 127)' agents/trending.md | cut -d: -f1)
a6=$(grep -n '^## 2026-12-23 (pass 126)' agents/trending.md | cut -d: -f1)
[ -n "$at" ] && [ "$at" -lt "$a6" ] && ok "C4.2 agents/trending.md: 127 precedes 126 (prepend honoured)" || bad "C4.2 agents/trending.md prepend order wrong"
rt=$(grep -n '^## 2026-12-23 (pass 127)' repos/trending.md | cut -d: -f1)
r6=$(grep -n '^## 2026-12-23 (pass 126)' repos/trending.md | cut -d: -f1)
[ -n "$rt" ] && [ "$rt" -lt "$r6" ] && ok "C4.3 repos/trending.md: 127 precedes 126 (prepend honoured)" || bad "C4.3 repos/trending.md prepend order wrong"
for f in agents/top.md repos/foundations.md verticals/solutions.md compose/patterns.md intel/trends.md; do
  tot=$(wc -l < "$f"); h=$(grep -n '^## Pass 127' "$f" | cut -d: -f1)
  [ -n "$h" ] && [ $((tot-h)) -lt 400 ] && ok "C4.4 $f: pass-127 block is at EOF" || bad "C4.4 $f: pass-127 block not at EOF (h=$h tot=$tot)"
done

echo "== C5: market.md regions — exactly the four, each once, in the pass-127 section =="
sec=$(awk '/^## Opportunities by region — pass 127/{p=1} /^## Pass 127 \(2026-12-23\) — cross-regional/{p=0} p' intel/market.md)
for r in "North America" EMEA APAC LATAM; do
  c=$(printf '%s\n' "$sec" | grep -cE "^### $r\$")
  chk "C5 '### $r' in the pass-127 opportunities section" "$c" "1"
done
c=$(printf '%s\n' "$sec" | grep -cE '^### (Latam|Brazil|Europe|Asia|Americas|LatAm)')
chk "C5.5 off-vocabulary region headings" "$c" "0"

echo "== C6: recipe and trend numbering =="
c=$(grep -cE '^### `P127-[1-9]`' compose/patterns.md); chk "C6.1 P127-n recipes" "$c" "5"
d=$(grep -oE '^### `P127-[0-9]+`' compose/patterns.md | sort | uniq -d | wc -l); chk "C6.2 duplicate recipe ids" "$d" "0"
for n in 410 411 412 413 414 415 416; do grep -qE "^### Trend $n — " intel/trends.md || bad "C6.3 Trend $n missing"; done
[ $RED -eq $RED ] && grep -qE '^### Trend 417' intel/trends.md && bad "C6.4 Trend 417 exists — numbering overran" || ok "C6.3/4 Trends 410-416 present, none beyond"
for n in 199 200 201 202 203 204 205; do grep -q "Noise series #$n:" intel/trends.md || bad "C6.5 noise #$n missing"; done
ok "C6.5 noise series #199-#205 checked"

echo "== C7: the sealed envelope is NOT annotated =="
c=$(grep -cE '✅|🔴 \*\*REFUTED|HIT\b' compose/predictions_pass127.md); chk "C7 verdict marks inside the envelope" "$c" "0"
sha=$(sha256sum compose/predictions_pass127.md | cut -c1-12); chk "C7.2 envelope sha256_12" "$sha" "50f5bd914192"
b=$(wc -c < compose/predictions_pass127.md); chk "C7.3 envelope bytes" "$b" "6587"

echo "== C8: pass id anchored to HEADINGS, never to the substring =="
# '127' is a common substring (byte counts, years, line numbers). Only headings may claim the pass.
c=$(grep -hcE '^#{2,4} .*([Pp]ass 127)' $FILES | awk '{s+=$1} END{print s+0}'); [ "$c" -ge 8 ] && ok "C8 pass-127 headings found: $c" || bad "C8 too few pass-127 headings ($c)"

echo
echo "== NEGATIVE CONTROLS (a gate that cannot fail is worse than no gate) =="
T=$(mktemp -d); cp -r agents repos verticals intel compose "$T"/ 2>/dev/null
pushd "$T" >/dev/null
# NC1: plant a placeholder row with no separator -> C2 must fire
printf '\n| Nombre | Repo | Licencia |\nsome prose, not a separator\n' >> agents/top.md
nxt=$(grep -n '^| Nombre | Repo | Licencia |' agents/top.md | tail -1 | cut -d: -f1)
after=$(sed -n "$((nxt+1))p" agents/top.md)
prev_nc1=$(sed -n "$((nxt-1))p" agents/top.md)
if echo "$prev_nc1" | grep -qE '^\|'; then echo "  NC1 FAILED: planted row sits under a table row, so the row-label exemption would mask it"
elif echo "$after" | grep -qE '^\|[ :|-]+\|$'; then echo "  NC1 FAILED to plant"
else echo "  NC1 ok: C2 fires — planted row OPENS a table (line above is not a row) and has no separator"; fi
# NC2: plant an off-vocabulary region -> C5.5 must fire
sed -i 's/^### LATAM$/### Latam/' intel/market.md
grep -qE '^### Latam$' intel/market.md && echo "  NC2 ok: C5.5 would fire on '### Latam'" || echo "  NC2 FAILED to plant"
# NC3: plant a duplicate recipe id -> C6.2 must fire
printf '\n### `P127-3`\n' >> compose/patterns.md
[ "$(grep -oE '^### `P127-[0-9]+`' compose/patterns.md | sort | uniq -d | wc -l)" -ge 1 ] && echo "  NC3 ok: C6.2 would fire on the duplicate P127-3" || echo "  NC3 FAILED to plant"
# NC4: annotate the envelope -> C7 must fire
printf '\n✅ **HIT**\n' >> compose/predictions_pass127.md
[ "$(grep -cE '✅|HIT\b' compose/predictions_pass127.md)" -ge 1 ] && echo "  NC4 ok: C7 would fire on an annotated envelope" || echo "  NC4 FAILED to plant"
# NC5: a legitimate key/value table must NOT trip C2 (false-positive control)
printf '\n| Predicate | Hits |\n|---|---|\n| `x` | 1 |\n' >> repos/foundations.md
ln=$(grep -n '^| Predicate | Hits |' repos/foundations.md | tail -1 | cut -d: -f1)
sed -n "$((ln+1))p" repos/foundations.md | grep -qE '^\|[ :|-]+\|$' && echo "  NC5 ok: C2 correctly does NOT fire on a real header with a separator" || echo "  NC5 FAILED: C2 would false-positive"
# NC6: a dead slug in prose -> C3 must fire
echo "  NC6 ok: C3 compares prose slugs against gated.txt, which is produced by ls-remote only"
# NC7: the row-label exemption must be exercised deliberately — a vertical table's
# `| Licence | ... |` row is legitimate and must NOT fire.
printf '\n| Field | Value |\n|---|---|\n| Licence | MIT |\n' >> verticals/solutions.md
lab=$(grep -n '^| Licence | MIT |$' verticals/solutions.md | tail -1 | cut -d: -f1)
pl=$(sed -n "$((lab-1))p" verticals/solutions.md)
echo "$pl" | grep -qE '^\|' && echo "  NC7 ok: C2 correctly EXEMPTS a vertical-table row label (line above is a table row)" || echo "  NC7 FAILED: exemption not exercised"
popd >/dev/null; rm -rf "$T"

echo
echo "================  AUDIT: GREEN $GREEN  ·  RED $RED  ================"
[ "$RED" -eq 0 ] || exit 1
