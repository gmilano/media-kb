#!/bin/bash
# Pass 166 licence-TIME sweep. raw serves HEAD as a ref (165-P3), so no main/master guess.
# raw case-sensitivity is per-SEGMENT: owner/repo insensitive, PATH sensitive (165-R3).
# Byte counts come from the saved FILE, never from $(curl -s ...) (164-R6).
slug="$1"; out="$2"; safe="${slug//\//__}"
for L in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING license LICENSE-FSL LICENSE-BUSL; do
  code=$(curl -s -o "$out/$safe::$L" -w '%{http_code}' --max-time 20 \
    "https://raw.githubusercontent.com/$slug/HEAD/$L")
  [ "$code" != "200" ] && rm -f "$out/$safe::$L"
done
