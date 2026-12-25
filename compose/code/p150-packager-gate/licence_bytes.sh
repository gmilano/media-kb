#!/usr/bin/env bash
# Licence by BYTES, never by badge. Inherits: every spelling collected and never the first
# (`Pattern 414`); whitespace normalised before matching the grant verb (healthcare `3052-R4`,
# which found grep-by-line gives 0/4 on genuine MIT because the GitHub template wraps the grant
# between `to deal` and `in the Software`); a rider above the permissive text is screened
# (`145-R2`); and NO byte count is published as an identity test (`148-R3`).
# `curl -sI` is not a verifier here (403 for everything): bytes are fetched with a GET.
set -u
for repo in "$@"; do
  echo "### $repo"
  found=0
  for br in main master; do
    for name in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt \
                license license.md license.txt licence licence.txt \
                LICENSE-MIT LICENSE-APACHE LICENSE-Apache LICENSE_MIT COPYING COPYING.txt \
                LICENSE.rst NOTICE MIT-LICENSE.txt MIT_LICENSE LICENSE-2.0.txt; do
      body=$(curl -s --max-time 20 "https://raw.githubusercontent.com/$repo/$br/$name")
      [ -z "$body" ] && continue
      printf '%s' "$body" | grep -qi '404: Not Found' && continue
      bytes=$(printf '%s' "$body" | wc -c)
      flat=$(printf '%s' "$body" | tr -s '[:space:]' ' ')
      verdict="UNCLASSIFIED"
      case "$flat" in
        *"to deal in the Software without restriction"*) verdict="MIT-grant-verb" ;;
        *"Apache License"*"Version 2.0"*)                verdict="Apache-2.0-text" ;;
        *"GNU AFFERO GENERAL PUBLIC LICENSE"*)           verdict="AGPL-text" ;;
        *"GNU LESSER GENERAL PUBLIC LICENSE"*)           verdict="LGPL-text" ;;
        *"GNU LIBRARY GENERAL PUBLIC LICENSE"*)          verdict="LGPL-text-v2" ;;
        *"GNU GENERAL PUBLIC LICENSE"*)                  verdict="GPL-text" ;;
        *"Redistribution and use in source and binary"*) verdict="BSD-text" ;;
      esac
      # Rider screen: permissive text preceded by extra conditions (145-R2).
      rider="none"
      head1=$(printf '%s' "$body" | tr -s '[:space:]' ' ')
      case "$head1" in
        *"Additional"*|*"additional condition"*|*"Commons Clause"*|*"not be used to provide"*|\
        *"multi-tenant"*|*"as a service"*) rider="POSSIBLE_RIDER" ;;
      esac
      echo "  $br/$name  bytes=$bytes  verdict=$verdict  rider=$rider"
      found=$((found+1))
    done
    [ "$found" -gt 0 ] && break
  done
  [ "$found" -eq 0 ] && echo "  NO LICENCE FILE FOUND in 22 spellings across main+master"
  echo
done
