#!/usr/bin/env bash
# pass 173, nomination 4 — the 746-owner platform sweep, PAID on owner-ACCOUNT age.
# AXIS STATED IN THE SEAL BEFORE MEASURING (172-D2's lesson): pass 172 measured REPO age on the 319
# localisation owners. `platform_owner_rows.json` holds owner -> row count and NO slugs, so repo age
# is not derivable for this population without re-deriving the corpus. Owner-account age is a
# DIFFERENT axis and is named as such wherever the result is published.
out="$1"
: > "$out"
one() {
  o="$1"
  c=$(timeout 25 gh api "users/$o" --jq '.created_at' 2>/dev/null)
  if [ -z "$c" ]; then printf '%s\tNOACCOUNT\n' "$o"; else printf '%s\t%s\n' "$o" "$c"; fi
}
export -f one
xargs -a "$2" -P 4 -I{} bash -c 'one "$@"' _ {} >> "$out"
