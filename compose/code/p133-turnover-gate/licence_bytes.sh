#!/usr/bin/env bash
# Probe licence file across 22 spellings x branches, gated on HTTP code (132 debt 3).
# Reports BYTES and the MIT verb with whitespace folded (3052-R4: template wraps 'to deal' / 'in the Software').
repo="$1"
for br in main master; do
 for n in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt license license.md license.txt licence licence.txt LICENSE-MIT LICENSE-APACHE COPYING COPYING.txt NOTICE LICENSE.rst License License.md License.txt MIT-LICENSE; do
  code=$(curl -s -o /tmp/lb.$$ -w '%{http_code}' "https://raw.githubusercontent.com/$repo/$br/$n")
  if [ "$code" = "200" ]; then
    b=$(stat -c%s /tmp/lb.$$)
    v=$(tr -s '[:space:]' ' ' < /tmp/lb.$$ | grep -c 'to deal in the Software without restriction')
    a=$(tr -s '[:space:]' ' ' < /tmp/lb.$$ | grep -c 'Apache License')
    cp=$(grep -m1 -E '^(Copyright|\s*Copyright)' /tmp/lb.$$ | sed 's/^[[:space:]]*//')
    printf "  %-44s %-12s %7s B  MITverb=%s Apache=%s  cp=[%s] cplen=%s\n" "$repo" "$br/$n" "$b" "$v" "$a" "$cp" "$(printf '%s' "$cp" | wc -c)"
  fi
  rm -f /tmp/lb.$$
 done
done
