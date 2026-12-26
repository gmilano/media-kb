#!/bin/bash
# Pass 167 — SECOND-LICENCE-FILE sweep (nomination 2 / 158-R3).
# The p166 fetcher probed 8 spellings and NONE of them was LICENSE-MIT — the filename of
# the very exemplar the nomination cites (measured before sealing, §1.4). This list carries
# the p166 eight UNCHANGED (so the two arms are comparable on the same slugs in the same run)
# plus the dual-grant spellings it could not see.
# raw serves HEAD as a ref (165-P3) — no main/master guess. PATH segment is case-SENSITIVE (165-R3).
# Byte count comes from the saved FILE, never from $(curl -s ...) (164-R6).
slug="$1"; out="$2"; safe="${slug//\//__}"
# arm A = the p166 eight
A="LICENSE LICENSE.md LICENSE.txt LICENCE COPYING license LICENSE-FSL LICENSE-BUSL"
# arm B = what arm A is blind to
B="LICENSE-MIT LICENSE-APACHE LICENSE-APACHE-2.0 COPYING.LESSER LICENSE-BSD LICENSE.MIT LICENSES/MIT.txt"
for L in $A $B; do
  f="$out/$safe::${L//\//_}"
  code=$(curl -s -o "$f" -w '%{http_code}' --max-time 20 \
    "https://raw.githubusercontent.com/$slug/HEAD/$L")
  if [ "$code" = "200" ]; then
     sz=$(stat -c%s "$f")
     # keep only a fingerprint: size + the first non-blank line (the TITLE, 165-R1)
     title=$(grep -m1 -v '^[[:space:]]*$' "$f" | tr -d '\r' | cut -c1-120)
     printf '%s\t%s\t%s\t%s\n' "$slug" "$L" "$sz" "$title" >> "$out/../multi_hits.tsv"
  fi
  rm -f "$f"
done
