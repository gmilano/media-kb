#!/usr/bin/env bash
# pass 174 -- 174-D1: probe22.sh assumed that a grant in a SUBDIRECTORY is still BASENAMED
# `LICENSE`. redpanda-data/redpanda's grant is `licenses/bsl.md` -- the directory AND the basename
# both vary, and the basename is the LICENCE FAMILY in lower case. This probe crosses both axes.
# raw.githubusercontent.com is CASE-SENSITIVE, so both cases are spelled out.
set -u
DIRS="licenses LICENSES legal docs doc license Licenses"
BASES="bsl.md BSL.md bsl-1.1.md apache-2.0.txt Apache-2.0.txt apache2.txt mit.txt MIT.txt mit.md
MIT.md gpl-3.0.txt GPL-3.0.txt gpl-2.0.txt GPL-2.0.txt agpl-3.0.txt AGPL-3.0.txt lgpl-3.0.txt
mpl-2.0.txt MPL-2.0.txt bsd-3-clause.txt BSD-3-Clause.txt cc0-1.0.txt CC0-1.0.txt
GPL-3.0-or-later.txt gpl.txt lgpl.txt COPYING COPYING.LESSER LICENSE LICENSE.md LICENSE.txt"
while read -r slug; do
  [ -z "${slug:-}" ] && continue
  head=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
  hit=""
  for d in $DIRS; do for b in $BASES; do
    for br in $head main master; do
      [ -z "$br" ] && continue
      body=$(curl -s -w '\n%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$d/$b" 2>/dev/null)
      [ "$(printf '%s' "$body" | tail -1)" = "200" ] || continue
      txt=$(printf '%s' "$body" | sed '$d' | tr -s '[:space:]' ' ')
      n=$(printf '%s' "$body" | sed '$d' | wc -c)
      fam=UNRECOGNISED
      case "$txt" in
        *"Business Source License"*) fam=BUSL-1.1;;
        *"to deal in the Software without restriction"*) fam=MIT;;
        *"Apache License"*) fam=Apache-2.0;;
        *"GNU AFFERO"*) fam=AGPL-3.0;;
        *"GNU LESSER"*) fam=LGPL;;
        *"GNU GENERAL PUBLIC LICENSE"*) fam=GPL;;
        *"Redistribution and use in source and binary"*) fam=BSD;;
        *"Mozilla Public License"*) fam=MPL-2.0;;
        *"CC0 1.0 Universal"*) fam=CC0-1.0;;
      esac
      echo -e "FOUND\t$slug\t$br\t$d/$b\t$fam\t$n"; hit=1; break 3
    done
  done; done
  [ -n "$hit" ] || echo -e "NONE\t$slug\t-\t-\tSTILL-NO-GRANT\t-"
done < the19.txt
