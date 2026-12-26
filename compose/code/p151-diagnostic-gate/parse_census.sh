#!/usr/bin/env bash
# p151 instrument: which of m3m3tic's policies parse under OPA 1.x (v1 syntax)?
# Re-measures 150-R3. Run from its published location.
OPA="${OPA:-/tmp/p151/bin/opa}"
POL="${POL:-/tmp/p151/m3m3tic/policies}"
echo "opa: $("$OPA" version | head -1)"
clean=0; broken=0
for f in $(find "$POL" -name '*.rego' | sort); do
  if out=$("$OPA" check "$f" 2>&1); then
    echo "CLEAN   ${f#$POL/}"; clean=$((clean+1))
  else
    first=$(printf '%s' "$out" | head -1 | cut -c1-120)
    echo "BROKEN  ${f#$POL/}  :: $first"; broken=$((broken+1))
  fi
done
echo "---"
echo "clean=$clean broken=$broken total=$((clean+broken))"
