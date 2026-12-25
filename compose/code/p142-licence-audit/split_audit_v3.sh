#!/usr/bin/env bash
# v3 of this KB's licence instrument. Two jobs:
#   1. 142-P5 — widen the audit from pass 141's 12 rows to >=100 and re-measure the
#      composite rate. `141-G1` recorded the 12-row audit as 0.29% of 4,091 published
#      repos and found 2 composites; the open question is whether 2-in-12 generalises.
#   2. 142-P7 — repair `141-R1`: v2 reported OpenCATS's `primary` as GPL because
#      MPL-2.0 section 3.3 NAMES the GNU GPL as a Secondary License. A mention is not
#      a grant. v3 must tell them apart WITHOUT breaking a genuinely dual-licensed
#      control.
set -u
OUT=${1:-split_report_v3.tsv}
SCOPE=${2:-scope.txt}
printf 'repo\tpath\tbytes\tprimary\tdeclared_multi\tfamilies\tcomponents\tgpl_mention_only\tverdict\n' > "$OUT"
TMP=$(mktemp -d /tmp/p142licXXXX)
while read -r repo; do
  [ -z "$repo" ] && continue
  f="$TMP/lic"; got=""; path=""
  for br in main master; do
    for name in LICENSE LICENSE.md LICENSE.txt COPYING COPYING.md LICENCE license.md; do
      c=$(curl -s -o "$f" -w '%{http_code}' --max-time 20 \
          "https://raw.githubusercontent.com/$repo/$br/$name" 2>/dev/null)
      if [ "$c" = "200" ] && [ -s "$f" ]; then got=1; path="$br/$name"; break 2; fi
    done
  done
  if [ -z "$got" ]; then
    printf '%s\t-\tNA\tNOT_FOUND\t-\t-\t-\t-\tUNREAD\n' "$repo" >> "$OUT"; continue
  fi
  b=$(wc -c < "$f")
  # `141-R2`/`3052-R4`: squeeze whitespace BEFORE matching. The GitHub template
  # breaks MIT's granting verb across a line at column 76; a line-wise grep deletes
  # genuine MIT licences.
  norm=$(tr -s '[:space:]' ' ' < "$f")
  dm=no
  printf '%s' "$norm" | grep -qiE 'available under (two|three|dual|multiple) licen|dual[- ]licen|is available under the following licen' && dm=YES
  fam=""
  printf '%s' "$norm" | grep -qi 'Apache License' && fam="${fam}apache,"
  printf '%s' "$norm" | grep -q  'to deal in the Software without restriction' && fam="${fam}mit,"
  printf '%s' "$norm" | grep -qi 'Mozilla Public License' && fam="${fam}mpl,"
  printf '%s' "$norm" | grep -qi 'CATS Public License' && fam="${fam}cats,"
  printf '%s' "$norm" | grep -qi 'GNU AFFERO GENERAL PUBLIC' && fam="${fam}agpl,"
  printf '%s' "$norm" | grep -qi 'GNU GENERAL PUBLIC LICENSE' && fam="${fam}gpl,"
  printf '%s' "$norm" | grep -qi 'Redistribution and use in source and binary' && fam="${fam}bsd,"
  printf '%s' "$norm" | grep -qi 'creative commons' && fam="${fam}cc,"
  printf '%s' "$norm" | grep -qi 'Permission to use, copy, modify, and/or distribute' && fam="${fam}isc,"
  printf '%s' "$norm" | grep -qi 'DO WHAT THE FUCK YOU WANT' && fam="${fam}wtfpl,"
  printf '%s' "$norm" | grep -qi 'The Unlicense\|unlicense.org' && fam="${fam}unlicense,"
  [ -z "$fam" ] && fam="none,"
  n=$(printf '%s' "$fam" | tr ',' '\n' | grep -c .)
  comp=$(grep -cE '^ *[0-9]+\. \[' "$f" || true)

  # ---- 142-P7: the `141-R1` repair. MPL-2.0 s3.3 names the GPL in a SECONDARY
  # LICENSE clause. If the only GPL evidence sits in that clause, it is a MENTION.
  gpl_only=no
  case "$fam" in
    *mpl*)
      if printf '%s' "$norm" | grep -qi 'Secondary License'; then
        # strip MPL's own secondary-licence language, then ask again
        stripped=$(printf '%s' "$norm" | sed 's/[Ss]econdary [Ll]icense[s]*//g' \
                   | sed 's/GNU General Public License, Version 2\.0//g' \
                   | sed 's/GNU Lesser General Public License, Version 2\.1//g' \
                   | sed 's/GNU Affero General Public License, Version 3\.0//g')
        if ! printf '%s' "$stripped" | grep -qi 'GNU GENERAL PUBLIC LICENSE'; then
          gpl_only=YES
          fam=$(printf '%s' "$fam" | sed 's/gpl,//')
        fi
      fi ;;
  esac

  case "$fam" in
    *agpl*)   prim=AGPL-3.0 ;;
    *gpl*)    prim=GPL ;;
    *mpl*)    prim=MPL-2.0 ;;
    *cats*)   prim=CATS-PL ;;
    *bsd*)    prim=BSD ;;
    *apache*) prim=Apache-2.0 ;;
    *mit*)    prim=MIT ;;
    *isc*)    prim=ISC ;;
    *unlicense*) prim=Unlicense ;;
    *wtfpl*)  prim=WTFPL ;;
    *cc*)     prim=CC ;;
    none,*)   prim=BESPOKE ;;
    *)        prim=OTHER ;;
  esac
  if [ "$dm" = YES ] || [ "$n" -gt 1 ] || [ "$comp" -gt 0 ]; then v=COMPOSITE; else v=single; fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$repo" "$path" "$b" "$prim" "$dm" "${fam%,}" "$comp" "$gpl_only" "$v" >> "$OUT"
done < "$SCOPE"
rm -rf "$TMP"
R=$(( $(wc -l < "$OUT") - 1 ))
READ=$(awk -F'\t' 'NR>1 && $9!="UNREAD"' "$OUT" | wc -l)
COMP=$(awk -F'\t' 'NR>1 && $9=="COMPOSITE"' "$OUT" | wc -l)
echo "rows: $R | licence files READ: $READ | COMPOSITE: $COMP"
[ "$READ" -gt 0 ] && echo "composite rate over files READ: $(awk -v c="$COMP" -v r="$READ" 'BEGIN{printf "%.1f%%", 100*c/r}')"
