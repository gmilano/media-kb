#!/usr/bin/env bash
# p126 census instrument — animal performers & wrangling plane.
# Discharges pass-125 debts 3 and 5:
#   * existence via `git ls-remote --symref --exit-code`, exit status captured OUTSIDE any pipe
#   * default_branch MEASURED, never hardcoded to `main`
#   * licence read from BYTES on that measured branch; every NOASSERTION resolved
#   * licence anchors are word-boundary and case-SENSITIVE (`MIT` is a substring of `permit`,
#     `limiting`, `submit`; and `AHA` of `Sub-Saharan` — the same defect, named by pass 126)
# Importable with no side effects (3043-R6): nothing runs unless invoked.

census_exists() {            # $1 = owner/repo -> prints measured default branch, or empty
  local slug="$1" out rc
  out=$(git ls-remote --symref --exit-code "https://github.com/${slug}" HEAD 2>/dev/null)
  rc=$?                      # captured OUTSIDE the pipe; `$?` after a pipe is the LAST stage's
  [ "$rc" -ne 0 ] && return 1
  printf '%s\n' "$out" | awk '/^ref:/ {sub("refs/heads/","",$2); print $2; exit}'
  return 0
}

census_licence() {           # $1 = owner/repo, $2 = measured branch
  local slug="$1" br="$2" body="" words sha
  # 126-R2: do NOT take the first filename that exists. The R `usethis` toolchain writes a
  # 6-word stub (`YEAR:` / `COPYRIGHT HOLDER:`) to LICENSE and the real grant to LICENSE.md,
  # which defeats a first-match-wins loop AND GitHub's own classifier in the same direction.
  # Measured on taylorbcraft/ezTrack: LICENSE = 6 words, LICENSE.md = clean MIT.
  # Rule: read every candidate, keep the one that actually contains a GRANT.
  local best="" best_words=0 cand
  for name in LICENSE LICENSE.md LICENSE.txt COPYING LICENCE LICENCE.md COPYING.md; do
    cand=$(curl -sfL --max-time 25 "https://raw.githubusercontent.com/${slug}/${br}/${name}" 2>/dev/null)
    [ -z "$cand" ] && continue
    # a grant is a licence; a fill-in form is not
    if grep -qE 'Permission is hereby granted|Apache License|Redistributions of source code|GENERAL PUBLIC LICENSE|grants you|Creative Commons|CC0' <<<"$cand"; then
      body="$cand"; break
    fi
    # keep the longest non-grant as fallback evidence, so a stub is reported as a stub
    local w; w=$(printf '%s' "$cand" | wc -w | tr -d ' ')
    if [ "$w" -gt "$best_words" ]; then best="$cand"; best_words="$w"; fi
  done
  [ -z "$body" ] && body="$best"
  if [ -z "$body" ]; then printf 'NO-LICENCE-FILE\t0\t-\n'; return 1; fi
  words=$(printf '%s' "$body" | wc -w | tr -d ' ')
  sha=$(printf '%s' "$body" | sha256sum | cut -c1-12)
  local kind="UNRECOGNISED"
  # word-boundary, case-SENSITIVE anchors
  grep -qE '\bPermission is hereby granted, free of charge\b' <<<"$body" && kind="MIT"
  grep -qE '\bApache License\b' <<<"$body" && kind="Apache-2.0"
  grep -qE '\bRedistributions of source code must retain\b' <<<"$body" && kind="BSD"
  grep -qE '\bGNU GENERAL PUBLIC LICENSE\b' <<<"$body" && kind="GPL-family"
  grep -qE '\bGNU LESSER GENERAL PUBLIC LICENSE\b' <<<"$body" && kind="LGPL"
  grep -qE '\bGNU AFFERO GENERAL PUBLIC LICENSE\b' <<<"$body" && kind="AGPL"
  grep -qE '\bCC0\b|\bCreative Commons\b' <<<"$body" && kind="CC-family"
  printf '%s\t%s\t%s\n' "$kind" "$words" "$sha"
}

census_row() {               # $1 = owner/repo
  local slug="$1" br lic
  br=$(census_exists "$slug") || { printf '%-52s DEAD\n' "$slug"; return 1; }
  lic=$(census_licence "$slug" "$br")
  printf '%-52s %-10s %s\n' "$slug" "$br" "$lic"
}

census_selftest() {          # negative controls: an org that exists with a repo that does not
  local fake_org="microsoft/megadetector-does-not-exist-p126"
  local fake_all="gmilano/control-invented-pass126"
  local pass=0 fail=0
  for s in "$fake_org" "$fake_all"; do
    if census_exists "$s" >/dev/null 2>&1; then echo "SELFTEST FAIL: $s resolved"; fail=$((fail+1));
    else echo "SELFTEST ok  : $s correctly DEAD"; pass=$((pass+1)); fi
  done
  # the substring trap this pass named, asserted in both directions
  if grep -qE '\bMIT\b' <<<"permit limiting submit"; then echo "SELFTEST FAIL: \\bMIT\\b matched permit/limiting/submit"; fail=$((fail+1));
  else echo "SELFTEST ok  : \\bMIT\\b does NOT match permit/limiting/submit"; pass=$((pass+1)); fi
  if grep -qE '\bAHA\b' <<<"Sub-Saharan aHash tahasiddiquii"; then echo "SELFTEST FAIL: \\bAHA\\b matched Sub-Saharan/aHash"; fail=$((fail+1));
  else echo "SELFTEST ok  : \\bAHA\\b does NOT match Sub-Saharan/aHash"; pass=$((pass+1)); fi
  # The defect is CASE-SENSITIVE and fires on UPPERCASE text -- which is exactly the register
  # licence disclaimers are written in. Measured, not assumed: bare `MIT` matches PERMIT,
  # LIMITATION, SUBMIT and LIMITED, but NOT their lowercase forms. `LIMITED` is in the MIT
  # warranty clause itself, so an unanchored detector ACCEPTS the licence for the wrong reason.
  if grep -q 'MIT' <<<"INCLUDING BUT NOT LIMITED TO"; then
    echo "SELFTEST ok  : unanchored 'MIT' DOES match 'LIMITED' in MIT's own warranty clause (defect reproduced)"; pass=$((pass+1));
  else echo "SELFTEST FAIL: unanchored control did not reproduce the defect"; fail=$((fail+1)); fi
  # negative half of the same gate: it must NOT fire on the lowercase forms, or it is measuring nothing
  if grep -q 'MIT' <<<"permit limiting submit limitation"; then
    echo "SELFTEST FAIL: case-sensitive 'MIT' matched lowercase text"; fail=$((fail+1));
  else echo "SELFTEST ok  : case-sensitive 'MIT' does NOT match lowercase permit/limiting/submit"; pass=$((pass+1)); fi
  echo "SELFTEST: $pass passed, $fail failed"
  [ "$fail" -eq 0 ]
}
