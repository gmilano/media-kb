#!/bin/sh
# verify_repos.sh — existence + licence by BYTES, for every repository pass 156 cites.
#
# Channel notes, measured and carried:
#   148-R4  `gh api repos/{owner}/{repo}` is REFUSED outside this session's attached set, so
#           stars/push dates are not available here. Existence is proved with `git ls-remote`,
#           which per 147-R3 proves REACHABILITY, not that the owner/name is current.
#   155-D4  a licence probe that omits `LICENCE.txt` reported the European Commission's own
#           repository as unlicensed. ELEVEN spellings are tried, both spellings of the word.
#   155-R7  the AMERICAN spelling alone is not a licence probe.
#   154-R5  a repository's licence FILE is not its identity when it has two.
SPELLINGS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt COPYING COPYING.txt LICENSE-MIT license licence"
for r in "$@"; do
  if git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1; then
    exists="REACHABLE"
  else
    exists="UNREACHABLE"; printf '%-46s %s\n' "$r" "$exists"; continue
  fi
  found=""
  for br in main master; do
    for f in $SPELLINGS; do
      code=$(curl -s -o /tmp/.lic -w "%{http_code}" --max-time 20 \
             "https://raw.githubusercontent.com/$r/$br/$f")
      if [ "$code" = "200" ]; then
        b=$(wc -c </tmp/.lic | tr -d ' ')
        # normalise whitespace BEFORE matching: 155-D? / the GitHub template wraps
        # "to deal\nin the Software" at column 76, so a line-wise grep false-negatives MIT.
        kind=$(tr -s '[:space:]' ' ' </tmp/.lic | \
          awk '{ if (index($0,"to deal in the Software without restriction")) print "MIT-verb";
                 else if (index($0,"Apache License")) print "Apache";
                 else if (index($0,"CC0 1.0")||index($0,"CC0-1.0")) print "CC0";
                 else if (index($0,"Creative Commons Attribution")) print "CC-BY";
                 else if (index($0,"GNU GENERAL PUBLIC LICENSE")||index($0,"GNU General Public License")) print "GPL";
                 else if (index($0,"BSD")) print "BSD";
                 else print "OTHER" }')
        found="$found $f=${b}B/$kind(@$br)"
      fi
    done
    [ -n "$found" ] && break
  done
  [ -z "$found" ] && found=" NO-LICENCE-FILE-IN-11-SPELLINGS"
  printf '%-46s %s %s\n' "$r" "$exists" "$found"
done
