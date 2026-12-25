#!/usr/bin/env bash
# v5. v3 and v4 are published beside this file UNCHANGED. v4's two further defects
# were found in this pass's own CITED corpus, not in a control, and the first of them
# is the SAME defect as `141-R1` in a licence family v4 never thought to check:
#
#   V4-D1  🔴 EVERY GPL-3.0 FILE WAS MISREAD AS AGPL-3.0. GPL-3.0 section 13
#          ("Use with the GNU Affero General Public License") NAMES the Affero GPL,
#          exactly as MPL-2.0 s3.3 names the GPL. v4 tested for AFFERO FIRST, so
#          `aloth/origin-lens` -- first line "GNU GENERAL PUBLIC LICENSE Version 3",
#          35,149 B -- came back AGPL-3.0. The byte counts settle it and disagree:
#          GPL-3.0 = 35,149 B, AGPL-3.0 = 34,523 B. 🥇 **A MENTION IS NOT A GRANT is
#          not a fact about MPL. It is a fact about every copyleft licence that
#          contains a compatibility clause, and this KB fixed it one family at a time.**
#   V4-D2  🔴 MIT-0 WAS REPORTED AS MIT. `MIT No Attribution` (946 B) contains MIT's
#          granting verb and DROPS the "above copyright notice ... shall be included"
#          clause -- the one obligation MIT imposes. Reporting it as MIT tells a client
#          they must attribute when they need not, which is the safe direction, but it
#          also hides that AWS published this guidance with attribution WAIVED.
#
# v4. v3 is published beside this file UNCHANGED, because its three defects are the
# finding and two of them impeach pass 141's published number.
#
#   V3-D1  AGPL leaked through the `141-R1` repair. MPL-2.0 s3.3 names the GPL *and*
#          the LGPL *and* the AGPL as Secondary Licenses. v3 re-tested only the plain
#          GPL after stripping, so OpenCATS came back AGPL-3.0 -- a worse answer than
#          the GPL it was fixing.
#   V3-D2  🔴 EVERY AGPL FILE WAS MISREAD AS COMPOSITE. The AGPL's own text contains
#          the string "GNU GENERAL PUBLIC LICENSE" (it is the second line of its own
#          title). v3 therefore scored fam=agpl,gpl -> n=2 -> COMPOSITE for every
#          single-licence AGPL repository on Earth. This INFLATES the composite rate
#          that 142-P5 exists to measure.
#   V3-D3  🔴 THE PROBE MANUFACTURED TWO ABSENCES. `contentauth/c2pa-rs` -- the
#          REFERENCE IMPLEMENTATION of the standard this KB tells clients to speak --
#          came back NOT_FOUND because the Rust convention splits a dual licence into
#          `LICENSE-MIT` and `LICENSE-APACHE`, neither of which v3 probed. A probe
#          that stops at the first filename cannot see a split at all, which is the
#          exact thing this instrument is for.
#
# v4 therefore probes a NAME SET and keeps EVERY file that answers.
set -u
OUT=${1:-split_report_v4.tsv}
SCOPE=${2:-scope.txt}
printf 'repo\tfiles_found\tpaths\tbytes\tprimary\tdeclared_multi\tfamilies\tcomponents\tverdict\n' > "$OUT"
TMP=$(mktemp -d /tmp/p142v4XXXX)

NAMES="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md license.md license LICENSE-MIT LICENSE-APACHE LICENSE-APACHE-2.0 LICENSE.MIT LICENSE.Apachev2 LICENSE-BSD COPYING COPYING.md COPYRIGHT NOTICE.license"

families_of() {  # $1 = normalised text, $2 = path to the FIRST file (for its title line)
  local norm="$1" fam=""
  printf '%s' "$norm" | grep -qi 'Apache License' && fam="${fam}apache,"
  printf '%s' "$norm" | grep -q  'to deal in the Software without restriction' && fam="${fam}mit,"
  printf '%s' "$norm" | grep -qi 'Mozilla Public License' && fam="${fam}mpl,"
  printf '%s' "$norm" | grep -qi 'CATS Public License' && fam="${fam}cats,"
  printf '%s' "$norm" | grep -qi 'Redistribution and use in source and binary' && fam="${fam}bsd,"
  printf '%s' "$norm" | grep -qi 'Permission to use, copy, modify, and/or distribute' && fam="${fam}isc,"
  printf '%s' "$norm" | grep -qi 'creative commons' && fam="${fam}cc,"
  printf '%s' "$norm" | grep -qi 'DO WHAT THE FUCK YOU WANT' && fam="${fam}wtfpl,"
  printf '%s' "$norm" | grep -qiE 'The Unlicense|unlicense\.org' && fam="${fam}unlicense,"
  # ---- V3-D2 + V4-D1 FIX: decide the copyleft family from the TITLE LINE, not from
  # anywhere in the body. GPL-3.0 s13 names the AGPL and AGPL-3.0 s13 names the GPL;
  # both also contain the other's title inside a compatibility clause. The first
  # non-blank line is the grant; a later mention is a cross-reference.
  title=$(grep -m1 -E '[A-Za-z]' "$2" 2>/dev/null | tr -s ' ')
  if printf '%s' "$title" | grep -qi 'AFFERO GENERAL PUBLIC LICENSE'; then
    fam="${fam}agpl,"
  elif printf '%s' "$title" | grep -qi 'LESSER GENERAL PUBLIC LICENSE'; then
    fam="${fam}lgpl,"
  elif printf '%s' "$title" | grep -qi 'GNU GENERAL PUBLIC LICENSE'; then
    fam="${fam}gpl,"
  elif printf '%s' "$norm" | grep -qi 'GNU AFFERO GENERAL PUBLIC'; then
    fam="${fam}agpl,"          # no GPL-family title line: fall back to the body
  elif printf '%s' "$norm" | grep -qi 'GNU LESSER GENERAL PUBLIC'; then
    fam="${fam}lgpl,"
  elif printf '%s' "$norm" | grep -qi 'GNU GENERAL PUBLIC LICENSE'; then
    fam="${fam}gpl,"
  fi
  # ---- V4-D2 FIX: MIT-0 keeps MIT's verb and DROPS MIT's one obligation.
  if printf '%s' "$norm" | grep -q 'to deal in the Software without restriction'; then
    if ! printf '%s' "$norm" | grep -qi 'above copyright notice'; then
      fam=$(printf '%s' "$fam" | sed 's/mit,/mit0,/')
    fi
  fi
  [ -z "$fam" ] && fam="none,"
  printf '%s' "$fam"
}

while read -r repo; do
  [ -z "$repo" ] && continue
  paths=""; nfiles=0; allnorm=""; totb=0; comp=0
  for br in main master; do
    for name in $NAMES; do
      out="$TMP/f"
      c=$(curl -s -o "$out" -w '%{http_code}' --max-time 20 \
          "https://raw.githubusercontent.com/$repo/$br/$name" 2>/dev/null)
      if [ "$c" = "200" ] && [ -s "$out" ]; then
        h=$(md5sum < "$out" | cut -c1-8)
        case ",$paths," in *",$name:$h,"*) continue ;; esac
        # same content under another name on the other branch: count once
        case "$paths" in *":$h"*) continue ;; esac
        nfiles=$((nfiles+1))
        paths="$paths,$name:$h"
        totb=$((totb + $(wc -c < "$out")))
        [ "$nfiles" -eq 1 ] && cp "$out" "$TMP/first"
        allnorm="$allnorm $(tr -s '[:space:]' ' ' < "$out")"
        comp=$((comp + $(grep -cE '^ *[0-9]+\. \[' "$out" || true)))
      fi
    done
    [ "$nfiles" -gt 0 ] && break    # one branch is enough; don't double-count forks of self
  done

  if [ "$nfiles" -eq 0 ]; then
    printf '%s\t0\t-\tNA\tNOT_FOUND\t-\t-\t-\tUNREAD\n' "$repo" >> "$OUT"; continue
  fi

  dm=no
  printf '%s' "$allnorm" | grep -qiE 'available under (two|three|dual|multiple) licen|dual[- ]licen|is available under the following licen' && dm=YES
  # 🔴 v4-D1, caught by the OpenMontage control: `at your option` was in this
  # pattern and matched the GPL family's own VERSION-choice clause ("either
  # version 3 of the License, or (at your option) any later version"), marking
  # every single-licence AGPL repo as declared-multi. A choice of VERSION is not
  # a choice of LICENCE. Removed.
  fam=$(families_of "$allnorm" "$TMP/first")

  # ---- V3-D1 FIX: MPL s3.3 names GPL/LGPL/AGPL as Secondary Licenses. Strip the
  # whole secondary-licence sentence, then re-derive the copyleft family.
  if printf '%s' "$fam" | grep -q 'mpl' && printf '%s' "$allnorm" | grep -qi 'Secondary License'; then
    stripped=$(printf '%s' "$allnorm" \
      | sed 's/GNU General Public License, Version 2\.0//g;
             s/GNU Lesser General Public License, Version 2\.1//g;
             s/GNU Affero General Public License, Version 3\.0//g;
             s/[Ss]econdary [Ll]icense[s]*//g')
    if ! printf '%s' "$stripped" | grep -qiE 'GNU (AFFERO |LESSER )?GENERAL PUBLIC LICENSE'; then
      fam=$(printf '%s' "$fam" | sed 's/agpl,//; s/lgpl,//; s/gpl,//')
      fam="${fam}mplsecondary-mention-only,"
    fi
  fi

  n=$(printf '%s' "$fam" | tr ',' '\n' | grep -vc 'mention-only\|^$')
  case ",$fam," in
    *",agpl,"*)   prim=AGPL-3.0 ;;
    *",gpl,"*)    prim=GPL-3.0-or-2.0 ;;
    *",lgpl,"*)   prim=LGPL ;;
    *",cats,"*)   prim=CATS-PL ;;
    *",mpl,"*)    prim=MPL-2.0 ;;
    *",bsd,"*)    prim=BSD ;;
    *",apache,"*) prim=Apache-2.0 ;;
    *",mit0,"*)   prim=MIT-0 ;;
    *",mit,"*)    prim=MIT ;;
    *",isc,"*)    prim=ISC ;;
    *",unlicense,"*) prim=Unlicense ;;
    *",wtfpl,"*)  prim=WTFPL ;;
    *",cc,"*)     prim=CC ;;
    *",none,"*)   prim=BESPOKE ;;
    *)            prim=OTHER ;;
  esac
  if [ "$nfiles" -gt 1 ] || [ "$dm" = YES ] || [ "$n" -gt 1 ] || [ "$comp" -gt 0 ]
    then v=COMPOSITE; else v=single; fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$repo" "$nfiles" "${paths#,}" "$totb" "$prim" "$dm" "${fam%,}" "$comp" "$v" >> "$OUT"
done < "$SCOPE"
rm -rf "$TMP"
R=$(( $(wc -l < "$OUT") - 1 ))
READ=$(awk -F'\t' 'NR>1 && $9!="UNREAD"' "$OUT" | wc -l)
COMP=$(awk -F'\t' 'NR>1 && $9=="COMPOSITE"' "$OUT" | wc -l)
echo "rows: $R | licence files READ for: $READ repos | COMPOSITE: $COMP"
[ "$READ" -gt 0 ] && echo "composite rate over repos READ: $(awk -v c="$COMP" -v r="$READ" 'BEGIN{printf "%.1f%%", 100*c/r}')"
