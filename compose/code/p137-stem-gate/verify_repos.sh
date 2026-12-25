#!/bin/bash
ok=0; bad=0
while read -r r; do
  [ -z "$r" ] && continue
  if git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1; then
    echo "  PRESENT  $r"; ok=$((ok+1))
  else
    echo "  ABSENT   $r"; bad=$((bad+1))
  fi
done
echo "--- present=$ok absent=$bad ---"
