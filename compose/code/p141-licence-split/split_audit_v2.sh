#!/usr/bin/env bash
# v2 — fixes the three defects v1 showed on this pass's own corpus:
#   D1: v1 probed 4 filenames but did not RECORD which one answered, so it could
#       not show that `LICENSE` 404s for OpenCATS and only `LICENSE.md` exists.
#   D2: v1 classified a file whose FIRST LINE says "available under two
#       licenses" as `single`, because it only counted licence-family headers.
#   D3: v1's `primary` returned UNKNOWN for BSD and for bespoke corporate texts.
# Rule added: read the DECLARATION before counting headers.
set -u
OUT=split_report_v2.tsv
printf 'repo\tpath\tbytes\tprimary\tdeclared_multi\tfamilies\tcomponents\tverdict\n' > "$OUT"
while read -r repo; do
  [ -z "$repo" ] && continue
  f=$(mktemp /tmp/p141/licXXXX); got=""; path=""
  for br in main master; do
    for name in LICENSE LICENSE.md LICENSE.txt COPYING COPYING.md; do
      c=$(curl -s -o "$f" -w '%{http_code}' --max-time 25 \
          "https://raw.githubusercontent.com/$repo/$br/$name" 2>/dev/null)
      if [ "$c" = "200" ] && [ -s "$f" ] && ! head -c 20 "$f" | grep -q '^404'; then
        got=1; path="$br/$name"; break 2
      fi
    done
  done
  if [ -z "$got" ]; then
    printf '%s\t-\tNA\tNOT_FOUND\t-\t-\t-\tUNREAD\n' "$repo" >> "$OUT"; rm -f "$f"; sleep 1; continue
  fi
  b=$(wc -c < "$f"); norm=$(tr -s '[:space:]' ' ' < "$f")
  # D2 fix: the declaration, read first
  dm=no
  echo "$norm" | grep -qiE 'available under (two|three|dual|multiple) licen|dual[- ]licen|is available under the following licen' && dm=YES
  # families present
  fam=""
  grep -qi 'Apache License' "$f" && fam="${fam}apache,"
  echo "$norm" | grep -q 'to deal in the Software without restriction' && fam="${fam}mit,"
  grep -qi 'Mozilla Public License' "$f" && fam="${fam}mpl,"
  grep -qi 'CATS Public License' "$f" && fam="${fam}cats,"
  grep -qi 'GNU AFFERO GENERAL PUBLIC' "$f" && fam="${fam}agpl,"
  grep -qi 'GNU GENERAL PUBLIC LICENSE' "$f" && fam="${fam}gpl,"
  grep -qi 'Redistribution and use in source and binary' "$f" && fam="${fam}bsd,"
  grep -qi 'creative commons' "$f" && fam="${fam}cc,"
  [ -z "$fam" ] && fam="none,"
  n=$(echo "$fam" | tr ',' '\n' | grep -c .)
  comp=$(grep -cE '^ *[0-9]+\. \[' "$f" || true)
  # D3 fix: primary by precedence, bespoke recognised rather than UNKNOWN
  case "$fam" in
    *agpl*) prim=AGPL-3.0 ;; *gpl*) prim=GPL ;;
    *mpl*)  prim=MPL-2.0  ;; *bsd*) prim=BSD ;;
    *apache*) prim=Apache-2.0 ;; *mit*) prim=MIT ;;
    none,*) prim=BESPOKE ;; *) prim=OTHER ;;
  esac
  if [ "$dm" = YES ] || [ "$n" -gt 1 ] || [ "$comp" -gt 0 ]; then v=COMPOSITE; else v=single; fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$repo" "$path" "$b" "$prim" "$dm" "${fam%,}" "$comp" "$v" >> "$OUT"
  rm -f "$f"; sleep 1
done < scope.txt
awk -F'\t' '{printf "%-42s %-16s %-7s %-12s multi=%-4s fam=%-22s comp=%-3s %s\n",$1,$2,$3,$4,$5,$6,$7,$8}' "$OUT"
echo; echo "COMPOSITE: $(grep -c COMPOSITE "$OUT" || true) of $(( $(wc -l < "$OUT") - 1 )) read"
