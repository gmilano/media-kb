#!/usr/bin/env bash
# pass 171 — AS-OF plane. Live licence read, by FILE, with NOTICE as EVIDENCE only (165-R12/170-D1).
# Classifier reads the TITLE and the GRANT TEXT, never a byte span (170-R2).
set -u
repo="$1"; tmp=$(mktemp -d)
classify () {
  local f="$1" folded
  folded=$(tr -s '[:space:]' ' ' < "$f")
  case "$folded" in
    *"GNU AFFERO GENERAL PUBLIC LICENSE"*) echo "AGPL-3.0"; return;;
    *"GNU LESSER GENERAL PUBLIC LICENSE"*) echo "LGPL"; return;;
    *"GNU GENERAL PUBLIC LICENSE"*)
        case "$folded" in *"Version 3"*) echo "GPL-3.0";; *"Version 2"*) echo "GPL-2.0";; *) echo "GPL-?";; esac; return;;
    *"This is free and unencumbered software released into the public domain"*) echo "Unlicense"; return;;
    *"CC0 1.0 Universal"*) echo "CC0-1.0"; return;;
    *"Creative Commons Attribution"*)
        case "$folded" in *NonCommercial*ShareAlike*) echo "CC-BY-NC-SA";; *NonCommercial*) echo "CC-BY-NC";;
                           *NoDeriv*) echo "CC-BY-ND";; *ShareAlike*) echo "CC-BY-SA";; *) echo "CC-BY";; esac; return;;
    *"Mozilla Public License"*) echo "MPL-2.0"; return;;
    *"Eclipse Public License"*) echo "EPL"; return;;
    *"Educational Community License"*) echo "ECL-2.0"; return;;
    *"Apache License"*) case "$folded" in *"Version 2.0"*) echo "Apache-2.0";; *) echo "Apache-?";; esac; return;;
    *"to deal in the Software without restriction"*) echo "MIT"; return;;
    *"Permission to use, copy, modify, and/or distribute this software"*) echo "ISC"; return;;
    *"Redistribution and use in source and binary forms"*)
        case "$folded" in *"Neither the name"*) echo "BSD-3-Clause";; *) echo "BSD-2-Clause";; esac; return;;
    *) echo "UNREAD"; return;;
  esac
}
for br in main master develop; do
 for n in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt COPYING COPYING.txt \
          LICENSE-MIT LICENSE-APACHE LICENSE-CODE license LICENSE.rst License License.md NOTICE; do
  code=$(curl -s -o "$tmp/f" -w '%{http_code}' --max-time 20 "https://raw.githubusercontent.com/$repo/$br/$n")
  if [ "$code" = "200" ]; then
    b=$(stat -c%s "$tmp/f"); k=$(classify "$tmp/f")
    t=$(head -3 "$tmp/f" | tr -s '[:space:]' ' ' | cut -c1-58)
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$repo" "$br/$n" "$b" "$k" "$t" "$([ "$n" = NOTICE ] && echo EVIDENCE-ONLY || echo GRANT)"
  fi
 done
 # one branch is enough once anything was found there
 if curl -s -o /dev/null -w '%{http_code}' --max-time 20 "https://raw.githubusercontent.com/$repo/$br/README.md" | grep -q 200; then break; fi
done
rm -rf "$tmp"
