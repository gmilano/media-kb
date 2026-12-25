#!/usr/bin/env bash
# Existence by `git ls-remote` -- an EXISTENCE test, not an identity test (`145-R3`, `147-R3`):
# it proves something answers at that owner/name TODAY, not that it is the project you think.
# `curl -sI` is not usable here (403 for everything, 15th pass).
set -u
for r in "$@"; do
  if git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1; then
    echo "EXISTS   $r"
  else
    echo "ABSENT   $r"
  fi
done
