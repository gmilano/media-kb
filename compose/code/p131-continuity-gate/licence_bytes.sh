#!/usr/bin/env bash
# p131 — read a repo's licence file BY BYTES and extract the copyright holder,
# so the fleet's MIT formula can be tested rather than asserted.
#   MIT = 1057 + bytelen(holder) + 10*[title is "The MIT License (MIT)"] - 1*[no trailing newline]
# Method constraints inherited from p129/p130 and NOT to be relaxed:
#   * never  bytes=$(curl ...)   -- command substitution strips trailing newlines
#   * never  -o without -f       -- a 404 body becomes a plausible tiny "licence"
#   * many spellings: raw.githubusercontent.com is CASE-SENSITIVE (healthcare 48-L3)
set -uo pipefail
OUT=$(mktemp -d)
NAMES=(LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt license license.md license.txt licence COPYING COPYING.txt LICENSE-MIT LICENSE_MIT License License.md License.txt MIT-LICENSE MIT-LICENSE.txt LICENSE.rst docs/LICENSE)
printf '%-44s %-22s %8s %-8s %s\n' REPO FILE BYTES NEWLINE HOLDER-LINE
while read -r repo; do
  case "$repo" in ''|\#*) continue;; esac
  found=0
  for br in main master; do
    for n in "${NAMES[@]}"; do
      f="$OUT/$(echo "${repo}_${br}_${n}" | tr '/.' '__')"
      if curl -sfL --max-time 25 -o "$f" "https://raw.githubusercontent.com/$repo/$br/$n"; then
        b=$(wc -c < "$f")
        nl=$(tail -c 1 "$f" | od -An -c | tr -d ' \n'); [ "$nl" = '\n' ] && nlv=yes || nlv=NO
        holder=$(grep -m1 -i "copyright" "$f" | sed -e 's/\r$//')
        printf '%-44s %-22s %8s %-8s %s\n' "$repo" "$br:$n" "$b" "$nlv" "${holder:0:70}"
        found=1; break
      fi
    done
    [ "$found" = 1 ] && break
  done
  [ "$found" = 0 ] && printf '%-44s %-22s %8s %-8s %s\n' "$repo" "— none in 22 spellings × 2 branches" "-" "-" "NO LICENCE FILE"
done < "${1:?usage: licence_bytes.sh <repo-list>}"
echo "(files kept in $OUT)"
