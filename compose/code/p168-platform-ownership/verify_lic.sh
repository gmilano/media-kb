#!/bin/bash
# Pass 168 — licence verification by FILE, obeying every rule this KB has bought.
#   167-R5  whitespace-NORMALISE before matching the MIT grant verb: the GitHub
#           template breaks "to deal in the Software" across column 76, so a
#           per-LINE grep returns 1 of 3 on canonical MIT. (= healthcare 3052-R4)
#   167-R4  a genuine MIT file need not carry a "MIT License" title line (2 of 18).
#   167-R7  a REUSE LICENSES/ directory is a SHELF, not a grant. Never read it.
#   167-R6  Apache-2.0 has NO canonical byte count (11,298-11,925 B) -> bytes triage only.
#   164-R3  "Affero" mentions are NOT an AGPL discriminant; the remote-network-
#           interaction clause is.
#   165-R3  raw is case-SENSITIVE on the PATH, not on the slug.
#   164-R11 never curl -sI through this proxy; use -o/-w '%{http_code}'.
set -u
out="${2:-lic_verify.tsv}"
: > "$out"
printf 'slug\tfile\tbytes\tfirst_line\tgrant_verb\taffero_clause\tverdict\n' >> "$out"
while read -r slug; do
  [ -z "$slug" ] && continue
  found=0
  for f in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING LICENSE-MIT LICENSE-APACHE license COPYING.txt; do
    for br in main master; do
      code=$(curl -s -o /tmp/lic.$$ -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$f")
      [ "$code" != "200" ] && continue
      b=$(wc -c < /tmp/lic.$$)
      first=$(grep -m1 -v '^[[:space:]]*$' /tmp/lic.$$ | cut -c1-70)
      # whitespace-normalised grant-verb test (167-R5)
      if tr -s '[:space:]' ' ' < /tmp/lic.$$ | grep -qi 'to deal in the Software without restriction'; then gv=MIT-verb; else gv=-; fi
      # AGPL discriminant: the clause, not the word (164-R3)
      if tr -s '[:space:]' ' ' < /tmp/lic.$$ | grep -qi 'Remote Network Interaction'; then ag=AGPL-clause; else ag=-; fi
      v="?"
      [ "$gv" = "MIT-verb" ] && v="MIT"
      [ "$ag" = "AGPL-clause" ] && v="AGPL-3.0"
      if [ "$v" = "?" ]; then
        t=$(tr -s '[:space:]' ' ' < /tmp/lic.$$)
        case "$t" in
          *"Apache License"*"Version 2.0"*) v="Apache-2.0";;
          *"GNU GENERAL PUBLIC LICENSE"*"Version 3"*) v="GPL-3.0";;
          *"GNU GENERAL PUBLIC LICENSE"*"Version 2"*) v="GPL-2.0";;
          *"GNU LESSER GENERAL PUBLIC LICENSE"*) v="LGPL";;
          *"Mozilla Public License"*) v="MPL-2.0";;
          *"BSD"*) v="BSD";;
          *"CC0"*) v="CC0-1.0";;
        esac
      fi
      printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$f@$br" "$b" "$first" "$gv" "$ag" "$v" >> "$out"
      found=1; rm -f /tmp/lic.$$; break
    done
    [ "$found" = 1 ] && break
  done
  [ "$found" = 0 ] && printf '%s\t-\t-\t-\t-\t-\tNO-FILE-FOUND\n' "$slug" >> "$out"
done < "$1"
cat "$out"
