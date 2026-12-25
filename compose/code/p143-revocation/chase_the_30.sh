#!/bin/sh
# Pass 143 — shelf debt 3: the 30 rows pass 142 reported with NO LICENCE FILE.
# Prediction 143-P7: >=1 in 5 (>=6 of 30) state a licence in a SECOND channel.
# Channels probed, in order, on BOTH default-branch names:
#   (a) further licence-file spellings pass 142 did not try (incl. BRITISH `LICENCE`)
#   (b) package.json  "license"
#   (c) pyproject.toml / setup.py
#   (d) README (first licence-shaped line)
# Existence is NOT assumed: a repo that fails `ls-remote` is reported as GONE.
OUT="$(dirname "$0")/chase30.tsv"
printf 'repo\tchannel\tevidence\n' > "$OUT"
while read -r R; do
  [ -z "$R" ] && continue
  if ! timeout 25 git ls-remote "https://github.com/$R" HEAD >/dev/null 2>&1; then
    printf '%s\tGONE\tls-remote failed\n' "$R" >> "$OUT"; continue
  fi
  FOUND=""
  for B in main master; do
    [ -n "$FOUND" ] && break
    # (a) licence-file spellings beyond pass 142's set
    for F in LICENCE LICENCE.txt LICENCE.md licence licence.txt license.txt \
             LICENSE-MIT LICENSE.rst COPYING COPYING.txt COPYRIGHT; do
      C=$(curl -s -o /tmp/c30 -w '%{http_code}' \
          "https://raw.githubusercontent.com/$R/$B/$F" 2>/dev/null)
      if [ "$C" = "200" ] && [ -s /tmp/c30 ]; then
        FOUND="licence-file:$F:$(wc -c < /tmp/c30)B"; break
      fi
    done
    [ -n "$FOUND" ] && break
    # (b) package.json
    C=$(curl -s -o /tmp/c30 -w '%{http_code}' \
        "https://raw.githubusercontent.com/$R/$B/package.json" 2>/dev/null)
    if [ "$C" = "200" ]; then
      L=$(jq -r '.license // empty' /tmp/c30 2>/dev/null)
      [ -n "$L" ] && { FOUND="package.json:$L"; break; }
    fi
    # (c) python metadata
    for F in pyproject.toml setup.py; do
      C=$(curl -s -o /tmp/c30 -w '%{http_code}' \
          "https://raw.githubusercontent.com/$R/$B/$F" 2>/dev/null)
      if [ "$C" = "200" ]; then
        L=$(grep -iE '^\s*license' /tmp/c30 | head -1 | tr -s '[:space:]' ' ')
        [ -n "$L" ] && { FOUND="$F:$L"; break; }
      fi
    done
    [ -n "$FOUND" ] && break
    # (d) README
    for F in README.md readme.md README.rst README.txt; do
      C=$(curl -s -o /tmp/c30 -w '%{http_code}' \
          "https://raw.githubusercontent.com/$R/$B/$F" 2>/dev/null)
      if [ "$C" = "200" ]; then
        L=$(grep -iE 'licen[cs]e' /tmp/c30 | grep -iE 'MIT|Apache|BSD|GPL|MPL|CC0|CC-BY|ISC|Unlicense|proprietary|all rights reserved' | head -1 | tr -s '[:space:]' ' ' | cut -c1-90)
        [ -n "$L" ] && { FOUND="README:$F:$L"; break; }
      fi
    done
  done
  printf '%s\t%s\t%s\n' "$R" "${FOUND%%:*}" "${FOUND#*:}" >> "$OUT"
  [ -z "$FOUND" ] && sed -i "\$s/\t\t/\tNONE\tno licence in any second channel/" "$OUT"
done < "$1"
rm -f /tmp/c30
