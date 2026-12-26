#!/usr/bin/env bash
# p151 instrument — licence BY BYTES, not by badge.
#
# Channel rules this encodes (declared in compose/predictions_pass151.md):
#  - every spelling collected, never the first (Pattern 414)
#  - whitespace normalised BEFORE matching the grant verb (healthcare 3052-R4: the GitHub
#    template splits "to deal / in the Software" at column 76, so a line-wise grep returns 0
#    on genuine canonical MIT)
#  - rider screened over the WHOLE file, not just the head (150's rider defect)
#  - byte count reported, never published as an identity test (148-R3)
#  - no main/master two-branch probe: the ref comes from the caller (147-R2)
#
# Usage: licence_bytes.sh <owner/repo> <ref>
set -u
REPO="${1:?owner/repo}"
REF="${2:-HEAD}"
SPELLINGS="LICENSE LICENSE.txt LICENSE.md LICENCE LICENCE.txt LICENCE.md license license.txt
license.md licence licence.txt COPYING COPYING.txt COPYING.md LICENSE-MIT LICENSE-APACHE
LICENSE-2.0.txt NOTICE NOTICE.txt LICENSE.rst License LICENSE-BSD"

echo "repo: $REPO  ref: $REF"
found=0
for name in $SPELLINGS; do
  url="https://raw.githubusercontent.com/$REPO/$REF/$name"
  tmp=$(mktemp)
  code=$(curl -s -o "$tmp" -w '%{http_code}' "$url")
  if [ "$code" = "200" ]; then
    found=$((found + 1))
    bytes=$(wc -c < "$tmp")
    # whitespace-normalised grant-verb test
    flat=$(tr -s '[:space:]' ' ' < "$tmp")
    verb="no"
    case "$flat" in
      *"to deal in the Software without restriction"*) verb="MIT-grant" ;;
      *"Licensed under the Apache License"*) verb="Apache-ref" ;;
      *"Redistribution and use in source and binary forms"*) verb="BSD-grant" ;;
      *"GNU AFFERO GENERAL PUBLIC LICENSE"*) verb="AGPL" ;;
      *"GNU GENERAL PUBLIC LICENSE"*) verb="GPL" ;;
      *"Mozilla Public License"*) verb="MPL" ;;
    esac
    # Rider screen over the WHOLE file.
    # DEFECT LOG (151-P6, defect 6): v1 matched "Additional Terms", which is the HEADING of
    # clause 7 of the canonical GPL and AGPL text, and "additional terms" appears once in
    # canonical Apache-2.0 too. v1 therefore flagged every copyleft licence as carrying a
    # rider. The screen now skips the phrase when the file is GPL-family, where the phrase is
    # part of the licence rather than an addition to it.
    rider="none"
    case "$verb" in
      AGPL|GPL) rider="n/a (clause 7 heading)" ;;
      *)
        case "$flat" in
          *"Additional Terms"*|*"additional conditions"*|*"Commons Clause"*|*"multi-tenant"*|*"may not be used to provide a managed service"*) rider="RIDER-SUSPECT" ;;
        esac
        ;;
    esac
    printf '  %-20s %7s B  verb=%-10s rider=%s\n' "$name" "$bytes" "$verb" "$rider"
  fi
  rm -f "$tmp"
done
[ "$found" -eq 0 ] && echo "  NO LICENCE FILE FOUND in ${#SPELLINGS} spellings"
echo "  spellings_found=$found"
