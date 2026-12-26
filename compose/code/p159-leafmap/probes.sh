#!/bin/sh
# p159 channel probes. Every one is a CONTROLLED pair: a real target and an invented one.
echo "=== 159-P10: curl -sI as a verifier (real vs invented) ==="
for u in https://github.com/afkzonagroup/rationale https://github.com/afkzonagroup/this-repo-does-not-exist-p159; do
  printf '  %-72s -> ' "$u"; curl -sI --max-time 20 "$u" 2>&1 | head -1 | tr -d '\r'; echo
done
echo
echo "=== control: git ls-remote on the same pair ==="
for u in https://github.com/afkzonagroup/rationale https://github.com/afkzonagroup/this-repo-does-not-exist-p159; do
  printf '  %-72s -> ' "$u"
  if git ls-remote "$u" HEAD >/dev/null 2>&1; then echo "SHA (exists)"; else echo "refused (absent)"; fi
done
echo
echo "=== 159-P11: gh api repos/.../contents outside the attached set ==="
printf '  contents krmayn/dsa-transparency-data:README.md -> '
gh api repos/krmayn/dsa-transparency-data/contents/README.md >/dev/null 2>&1 && echo SERVED || echo REFUSED
printf '  contents afkzonagroup/rationale:README.md        -> '
gh api repos/afkzonagroup/rationale/contents/README.md >/dev/null 2>&1 && echo SERVED || echo REFUSED
printf '  control, git clone of the same repo             -> '
git ls-remote https://github.com/krmayn/dsa-transparency-data HEAD >/dev/null 2>&1 && echo "ls-remote OK" || echo "ls-remote FAILED"
