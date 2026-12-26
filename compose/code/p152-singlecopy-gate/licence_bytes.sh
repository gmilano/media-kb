#!/usr/bin/env bash
# p152 licence-by-bytes. 22 spellings, EVERY spelling collected and never the first
# (Pattern 414). Grant verb matched whitespace-normalised (healthcare 3052-R4).
# Whole-file rider screen (145-R2) with a COPYLEFT EXCLUSION (151-R7) and -- new this pass --
# "additional conditions" in the rider vocabulary (152 DEFECT 2: the screen matched
# "additional restriction"/"commons clause" and missed a real rider that says CONDITIONS).
set -u
cd "$(dirname "$0")"
SPELLINGS="LICENSE LICENSE.txt LICENSE.md LICENCE LICENCE.txt LICENCE.md COPYING COPYING.txt
LICENSE-MIT LICENSE-APACHE LICENSE-BSD license license.txt license.md licence
LICENSE.rst COPYRIGHT NOTICE LICENSE_1_0.txt UNLICENSE LICENSE-2.0.txt"
RIDER='commons clause|additional restriction|additional condition|additional term|further restriction|non-commercial|noncommercial|may not use .* to operate|must be obtained from'
COPYLEFT='GNU GENERAL PUBLIC LICENSE|GNU AFFERO|GNU LESSER|Mozilla Public License|Eclipse Public License'
mkdir -p licences
for repo in "$@"; do
  slug=$(echo "$repo" | tr '/' '_')
  best=""; bestsz=0; found=""
  for sp in $SPELLINGS; do
    code=$(curl -sL -o "licences/${slug}__${sp}" -w '%{http_code}' --max-time 25 \
      "https://raw.githubusercontent.com/$repo/HEAD/$sp" 2>/dev/null)
    sz=$(stat -c%s "licences/${slug}__${sp}" 2>/dev/null || echo 0)
    if [ "$code" = "200" ] && [ "$sz" -gt 200 ]; then
      found="$found $sp($sz)"
      if [ "$sz" -gt "$bestsz" ]; then best="licences/${slug}__${sp}"; bestsz=$sz; fi
    else rm -f "licences/${slug}__${sp}"; fi
  done
  if [ -z "$best" ]; then
    printf '%-42s %s\n' "$repo" "NO LICENCE FILE in 22 spellings"; continue
  fi
  norm=$(tr -s '[:space:]' ' ' < "$best")
  verb="none"
  echo "$norm" | grep -qi "to deal in the Software without restriction" && verb="MIT-grant"
  echo "$norm" | grep -qi "Licensed under the Apache License, Version 2.0" && verb="Apache-grant"
  echo "$norm" | grep -qi "Redistribution and use in source and binary forms" && verb="BSD-grant"
  echo "$norm" | grep -qi "GNU GENERAL PUBLIC LICENSE\|GNU AFFERO" && verb="GPL-family"
  # DEFECT 3 (pass 152): adding "additional condition|additional term" to the rider
  # vocabulary made the screen fire on EVERY canonical Apache-2.0 file, because section 4
  # of the canonical text itself says "additional or different license terms and
  # conditions" -- the same shape as 151-R7 one licence over. The discriminant is NOT the
  # byte count (148-R3) but whether the file OPENS with the canonical masthead: a rider is
  # a PREAMBLE that modifies the licence, so a canonical file cannot carry one.
  head200=$(echo "$norm" | cut -c1-200)
  canonical_apache=no
  echo "$head200" | grep -qi "Apache License Version 2.0, January 2004" && canonical_apache=yes
  if echo "$norm" | grep -Eqi "$COPYLEFT"; then rider="n/a (copyleft, clause 7 excluded)"
  elif [ "$canonical_apache" = "yes" ]; then rider="none (canonical Apache-2.0 masthead; s.4 wording excluded)"
  elif echo "$norm" | grep -Eoi "$RIDER" | head -1 | grep -q .; then
       rider="RIDER: $(echo "$norm" | grep -Eoi "$RIDER" | sort -u | tr '\n' ';')"
  else rider="none"; fi
  printf '%-42s grant=%-13s rider=%s\n' "$repo" "$verb" "$rider"
  printf '%-42s   spellings found:%s\n' "" "$found"
done
