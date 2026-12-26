#!/bin/bash
# Pass 165: fetch manifests at HEAD (165-P3 proved raw serves HEAD, so NO main/master guess).
# Byte counts come from the saved FILE, never from $(curl -s ...) which strips the
# trailing newline and reports every count 1 B short (164-R6).
slug="$1"; out="$2"
safe="${slug//\//__}"
for m in pyproject.toml package.json Cargo.toml composer.json; do
  code=$(curl -s -o "$out/$safe.$m" -w '%{http_code}' --max-time 25 \
    "https://raw.githubusercontent.com/$slug/HEAD/$m")
  if [ "$code" != "200" ]; then rm -f "$out/$safe.$m"; fi
done
