#!/bin/bash
# Pass 169, nomination 4 — the THIRD term of 167-R11.
#
#   committed  !=  installed  !=  fires
#
# Pass 167 committed the gate's input. Pass 168 proved the gate runs clean in a
# fresh clone — but had to `cp` the hook into .git/hooks BY HAND, because git
# never clones hooks. So in every pass of this KB the FIRST commit of the pass
# (the prediction seal) went in ungated.
#
# This installer exists to be run as the first command of a pass, before the
# seal commit. It reads scripts/HOOK_SOURCE so that the hook a pass installs is
# a committed, reviewable fact rather than a path typed into a shell.
set -u
root="$(git rev-parse --show-toplevel)" || exit 1
src_rel="$(tr -d '[:space:]' < "$root/scripts/HOOK_SOURCE")"
src="$root/$src_rel"

if [ ! -f "$src" ]; then
  echo "install-hooks: HOOK_SOURCE points at a file that does not exist: $src_rel" >&2
  exit 1
fi

mkdir -p "$root/.git/hooks"
cp "$src" "$root/.git/hooks/pre-commit"
chmod +x "$root/.git/hooks/pre-commit"

# Report all three terms separately, because conflating them is the defect.
echo "install-hooks: SOURCE    $src_rel ($(wc -c < "$src") B)"
echo "install-hooks: INSTALLED .git/hooks/pre-commit ($(wc -c < "$root/.git/hooks/pre-commit") B)"
if [ -x "$root/.git/hooks/pre-commit" ]; then
  echo "install-hooks: EXECUTABLE yes — it can fire; whether it FIRED is only"
  echo "install-hooks:            observable in the output of the next commit."
else
  echo "install-hooks: EXECUTABLE NO" >&2
  exit 1
fi
