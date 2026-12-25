#!/usr/bin/env bash
# licence_bytes — pass 132, inherited from p131-continuity-gate and CORRECTED twice.
#
# Pass 131 published: licence_bytes = template_base + bytelen(copyright line)
#                     + [leading blank] + bytelen(terminator),  MIT 1,037 / Apache-2.0 11,311.
# Correction 1 (THE TERM): "bytelen(copyright line)" is ambiguous about whether the
#   line includes its own LF. Measured without it, every clean MIT file is +1.
#   The formula is restated with the newline as an EXPLICIT term:
#       MIT        = 1,037 + bytelen(copyright line, no LF) + 1
#       Apache-2.0 = 11,311 + bytelen(copyright line, no LF) + 1
# Correction 2 (THE FETCH): curl without -f writes the 404 BODY ("404: Not Found",
#   14 B) and `test -s` accepts it as a licence. ALWAYS gate on %{http_code}.
# Correction 3 (THE MATCH): Apache-2.0's own body text contains a line beginning
#   "copyright notice that is included in or attached to the work", so a
#   /^[[:space:]]*Copyright/i grep matches BODY PROSE, not the holder. Require a
#   year or "(c)" after the word.
# Whitespace is normalised BEFORE matching the MIT grant verb: the GitHub template
#   breaks "to deal / in the Software" at column 76 (healthcare 3052-R4).
set -u
printf '%-44s %-11s %7s %5s %9s %6s %4s  %s\n' REPO/FILE LICENCE BYTES CPLEN PREDICTED DELTA VERB "COPYRIGHT LINE"
for repo in "$@"; do
  found=0
  for br in main master; do
    [ "$found" = 1 ] && break
    for p in LICENSE LICENSE.txt LICENSE.md LICENSE-MIT COPYING licence; do
      u="https://raw.githubusercontent.com/$repo/$br/$p"
      code=$(curl -s --max-time 20 -o /tmp/lic.$$ -w '%{http_code}' "$u")
      [ "$code" = "200" ] || continue
      n=$(wc -c < /tmp/lic.$$ | tr -d ' ')
      cp=$(grep -m1 -E '^[[:space:]]*[Cc]opyright[[:space:]]+(\(c\)|\(C\)|©|[0-9])' /tmp/lic.$$ || true)
      cpn=$(printf '%s' "$cp" | wc -c | tr -d ' ')
      kind="?"; base=0
      grep -qi 'Apache License' /tmp/lic.$$ && { kind="Apache-2.0"; base=11311; }
      grep -qi 'Permission is hereby granted, free of charge' /tmp/lic.$$ && { kind="MIT"; base=1037; }
      verb="n/a"
      [ "$kind" = "MIT" ] && { verb="no"; tr -s '[:space:]' ' ' < /tmp/lic.$$ \
        | grep -q 'to deal in the Software without restriction' && verb="YES"; }
      if [ "$base" -gt 0 ] && [ "$cpn" -gt 0 ]; then
        pred=$(( base + cpn + 1 )); d=$(( n - pred ))
        printf '%-44s %-11s %7s %5s %9s %6s %4s  %s\n' "$repo/$p" "$kind" "$n" "$cpn" "$pred" "$d" "$verb" "$(printf '%s' "$cp" | cut -c1-48)"
      else
        printf '%-44s %-11s %7s %5s %9s %6s %4s  %s\n' "$repo/$p" "$kind" "$n" "$cpn" "-" "-" "$verb" "🔴 no holder line / not a template"
      fi
      rm -f /tmp/lic.$$; found=1; break
    done
  done
  [ "$found" = 0 ] && printf '%-44s %-11s %7s\n' "$repo" "NO-FILE" "-"
done
