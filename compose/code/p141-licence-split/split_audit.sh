#!/usr/bin/env bash
# Pass 141, debt 2 — is a published licence row a SINGLE licence, or a COMPOSITE
# file that bundles third-party grants?  Scope is declared, not implied.
set -u
OUT=split_report.tsv
: > "$OUT"
printf 'repo\tbytes\tprimary\tapache_hdrs\tmit_hdrs\tbsd\tgpl\tcc\tcomponents\tverdict\n' >> "$OUT"
while read -r repo; do
  [ -z "$repo" ] && continue
  f=$(mktemp /tmp/p141/licXXXX)
  code=""
  for br in main master; do
    for name in LICENSE LICENSE.txt LICENSE.md COPYING; do
      code=$(curl -s -o "$f" -w '%{http_code}' --max-time 25 \
             "https://raw.githubusercontent.com/$repo/$br/$name" 2>/dev/null)
      [ "$code" = "200" ] && [ -s "$f" ] && break 2
    done
  done
  if [ "$code" != "200" ] || [ ! -s "$f" ]; then
    printf '%s\tNA\tNOT_FETCHED\t-\t-\t-\t-\t-\t-\tUNREAD\n' "$repo" >> "$OUT"; rm -f "$f"; sleep 1; continue
  fi
  b=$(wc -c < "$f")
  norm=$(tr -s '[:space:]' ' ' < "$f")
  ap=$(grep -c 'Licensed under the Apache License' "$f" || true)
  mi=$(grep -c '^ *MIT License *$' "$f" || true)
  bs=$(grep -ci 'BSD 3-Clause\|Redistribution and use in source and binary' "$f" || true)
  gp=$(grep -c 'GNU GENERAL PUBLIC LICENSE\|GNU AFFERO GENERAL PUBLIC' "$f" || true)
  cc=$(grep -ci 'creative commons' "$f" || true)
  # a numbered component list is the signature of a bundled NOTICE-style file
  comp=$(grep -cE '^ *[0-9]+\. \[' "$f" || true)
  if   [ "$gp" -gt 0 ]; then prim=GPL/AGPL
  elif grep -q 'Apache License' "$f"; then prim=Apache-2.0
  elif echo "$norm" | grep -q 'to deal in the Software without restriction'; then prim=MIT
  else prim=UNKNOWN; fi
  families=0
  [ "$ap" -gt 0 ] && families=$((families+1))
  [ "$mi" -gt 0 ] && families=$((families+1))
  [ "$bs" -gt 0 ] && families=$((families+1))
  [ "$gp" -gt 0 ] && families=$((families+1))
  [ "$cc" -gt 0 ] && families=$((families+1))
  if [ "$families" -gt 1 ] || [ "$comp" -gt 0 ]; then v=COMPOSITE; else v=single; fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$repo" "$b" "$prim" "$ap" "$mi" "$bs" "$gp" "$cc" "$comp" "$v" >> "$OUT"
  rm -f "$f"; sleep 1
done < scope.txt
awk -F"\t" "{printf \"%-42s %-8s %-12s ap=%-3s mit=%-3s bsd=%-3s gpl=%-3s cc=%-3s comp=%-3s %s\\n\", \$1,\$2,\$3,\$4,\$5,\$6,\$7,\$8,\$9,\$10}" "$OUT"
echo
echo "COMPOSITE rows: $(grep -c COMPOSITE "$OUT" || true) of $(( $(wc -l < "$OUT") - 1 )) read"
