#!/usr/bin/env bash
# pass 173, nomination 3 — THE BRANCH CENSUS.
# 172-R2: this KB's licence sweeps guessed `master|main|develop`. pimcore/pimcore's trunk is
# `2026.x`, so every path 404'd and a 24,927 B licence was reported absent. One repository is not
# a class. This resolves HEAD for EVERY distinct catalogued slug, by the one call that cannot guess.
# 168-R1: controls are PRINTED, never asserted.
out="$1"
: > "$out"
probe() {
  s="$1"
  r=$(timeout 25 git ls-remote --symref "https://github.com/$s" HEAD 2>/dev/null \
      | awk '/^ref:/{print $2; exit}')
  if [ -z "$r" ]; then printf '%s\tNORESOLVE\n' "$s"; else printf '%s\t%s\n' "$s" "${r#refs/heads/}"; fi
}
export -f probe
xargs -a "$2" -P 6 -I{} bash -c 'probe "$@"' _ {} >> "$out"
