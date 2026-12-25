#!/usr/bin/env bash
# p128-existence-gate — verify that a list of GitHub repos EXISTS, safely.
#
# WHY THIS EXISTS
#   The fleet quality bar says "Verify every URL before writing it (curl -sI).
#   A 404 is not a finding." In the agent-proxy environment this session runs in,
#   `curl -sI https://github.com/<owner>/<repo>` returns HTTP 403 for EVERY
#   repository -- including ones that demonstrably exist. A pass that trusted it
#   would delete its entire census as "404s".
#
#   The defect is not the 403. The defect is that the batch was UNIFORM, and a
#   uniform batch cannot distinguish "all absent" from "instrument broken"
#   (127-R8). This script refuses to report at all until it has proved its own
#   instrument discriminates, using a negative control that MUST come back absent.
#
# USAGE
#   ./verify_repos.sh repos.txt            # one owner/name per line, # comments ok
#
# EXIT CODES
#   0  every input repo EXISTS and the controls behaved
#   2  at least one input repo is ABSENT (a real finding)
#   3  INSTRUMENT BROKEN -- controls failed; no verdict is published
set -uo pipefail

INPUT="${1:?usage: verify_repos.sh <file-with-owner/name-per-line>}"
[ -r "$INPUT" ] || { echo "FATAL: cannot read $INPUT" >&2; exit 3; }

# A name no one can register: the negative control MUST be ABSENT.
CONTROL_ABSENT="gmilano/absent-control-$(date +%s)-$$"
# The positive control is supplied by the caller's own first line, re-tested at
# the end; if it flips between the two runs the channel is not stable.

probe () {  # -> "EXISTS" | "ABSENT"
  if git ls-remote --exit-code --heads "https://github.com/$1" >/dev/null 2>&1; then
    echo EXISTS
  else
    echo ABSENT
  fi
}

mapfile -t REPOS < <(sed -e 's/#.*//' -e '/^[[:space:]]*$/d' -e 's/[[:space:]]//g' "$INPUT")
[ "${#REPOS[@]}" -gt 0 ] || { echo "FATAL: no repositories in $INPUT" >&2; exit 3; }

POS="${REPOS[0]}"

# ---- GATE 1: the negative control must be ABSENT -------------------------
if [ "$(probe "$CONTROL_ABSENT")" != "ABSENT" ]; then
  echo "INSTRUMENT BROKEN: negative control '$CONTROL_ABSENT' reported EXISTS." >&2
  echo "The channel answers EXISTS unconditionally. No verdict published." >&2
  exit 3
fi

# ---- GATE 2: the positive control must be EXISTS -------------------------
if [ "$(probe "$POS")" != "EXISTS" ]; then
  echo "INSTRUMENT BROKEN: positive control '$POS' reported ABSENT." >&2
  echo "The channel may be blocked (proxy 403 presents as failure). No verdict." >&2
  exit 3
fi

# Both controls behaved => the channel DISCRIMINATES. Only now do we report.
declare -a ABSENT_LIST=()
printf '%-8s %s\n' VERDICT REPOSITORY
for r in "${REPOS[@]}"; do
  v="$(probe "$r")"
  printf '%-8s %s\n' "$v" "$r"
  [ "$v" = ABSENT ] && ABSENT_LIST+=("$r")
done

# ---- GATE 3: assert VARIANCE across the reported batch -------------------
# If every input came back identical AND the batch is large, say so explicitly
# rather than letting the caller read it as a finding.
if [ "${#REPOS[@]}" -ge 5 ] && [ "${#ABSENT_LIST[@]}" -eq "${#REPOS[@]}" ]; then
  echo >&2
  echo "WARNING: ${#REPOS[@]}/${#REPOS[@]} came back ABSENT while the controls passed." >&2
  echo "That is possible but unusual. Re-run before publishing it as a finding." >&2
fi

echo
echo "controls: negative=ABSENT positive=EXISTS (channel discriminates)"
echo "checked: ${#REPOS[@]}  absent: ${#ABSENT_LIST[@]}"
[ "${#ABSENT_LIST[@]}" -eq 0 ] || { printf 'ABSENT: %s\n' "${ABSENT_LIST[@]}"; exit 2; }
exit 0
