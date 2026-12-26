#!/usr/bin/env bash
# pass 174, nomination 3 — the 22 that returned no grant at 12 FLAT spellings on either branch.
# Hypothesis: the grant is in a SUBDIRECTORY (Bento4's is Documents/LICENSE.txt) or declared in a
# PACKAGING MANIFEST (170-R9, three reproductions). 167-R7: a REUSE LICENSES/ shelf is NOT a grant
# and is counted separately. 171-R1: curl only against raw.
set -u
SUBDIRS="docs/LICENSE docs/LICENSE.md docs/LICENSE.txt docs/license.md Documents/LICENSE.txt
legal/LICENSE legal/LICENSE.md licenses/LICENSE licenses/LICENSE.txt license/LICENSE
.github/LICENSE doc/LICENSE doc/COPYING src/LICENSE"
SHELF="LICENSES/MIT.txt LICENSES/Apache-2.0.txt LICENSES/GPL-3.0-or-later.txt LICENSES/CC0-1.0.txt
LICENSES/BSD-3-Clause.txt LICENSES/MIT.md"
MANIFESTS="package.json pyproject.toml setup.py setup.cfg Cargo.toml composer.json pom.xml
build.gradle *.gemspec LICENSE.header DESCRIPTION"
while IFS=$'\t' read -r slug trunk; do
  [ -z "${slug:-}" ] && continue
  head=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
  brs="$head $trunk main master"
  found=""
  for sp in $SUBDIRS; do
    for br in $brs; do
      [ -z "$br" ] && continue
      body=$(curl -s -w '\n%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$sp" 2>/dev/null)
      code=$(printf '%s' "$body" | tail -1)
      if [ "$code" = "200" ]; then
        txt=$(printf '%s' "$body" | sed '$d' | tr -s '[:space:]' ' ')
        n=$(printf '%s' "$body" | sed '$d' | wc -c)
        fam="UNRECOGNISED"
        case "$txt" in
          *"to deal in the Software without restriction"*) fam=MIT;;
          *"Apache License"*) fam=Apache-2.0;;
          *"GNU AFFERO"*) fam=AGPL-3.0;;
          *"GNU GENERAL PUBLIC LICENSE"*) fam=GPL;;
          *"GNU LESSER"*) fam=LGPL;;
          *"Redistribution and use in source and binary"*) fam=BSD;;
          *"Mozilla Public License"*) fam=MPL-2.0;;
          *"CC0 1.0 Universal"*) fam=CC0-1.0;;
          *"Permission to use, copy, modify, and/or distribute"*) fam=ISC;;
        esac
        echo -e "SUBDIR\t$slug\t$br\t$sp\t$fam\t$n"; found=1; break 2
      fi
    done
  done
  [ -n "$found" ] && continue
  for sp in $SHELF; do
    for br in $brs; do
      [ -z "$br" ] && continue
      code=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$sp" 2>/dev/null)
      if [ "$code" = "200" ]; then echo -e "SHELF\t$slug\t$br\t$sp\tREUSE-SHELF-NOT-A-GRANT\t-"; found=1; break 2; fi
    done
  done
  [ -n "$found" ] && continue
  for sp in $MANIFESTS; do
    for br in $brs; do
      [ -z "$br" ] && continue
      body=$(curl -s -w '\n%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$sp" 2>/dev/null)
      code=$(printf '%s' "$body" | tail -1)
      if [ "$code" = "200" ]; then
        decl=$(printf '%s' "$body" | sed '$d' | grep -iEo '"license"[[:space:]]*:[[:space:]]*"[^"]+"|license[[:space:]]*=[[:space:]]*"?[^",}]+|License ::[^"]*' | head -1)
        if [ -n "$decl" ]; then
          echo -e "MANIFEST\t$slug\t$br\t$sp\t$(printf '%s' "$decl" | tr -d '\n' | cut -c1-80)\t-"; found=1; break 2
        fi
      fi
    done
  done
  [ -n "$found" ] || echo -e "NONE\t$slug\t-\t-\tSTILL-NO-GRANT\t-"
done < the22.tsv
