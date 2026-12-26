#!/usr/bin/env bash
# p151 instrument: do the v1-CLEAN policies of m3m3tic actually FIRE on real input?
# Tests 151-P3. Mandatory negative control: an input that should produce NO deny.
# Run from its published location.
set -u
OPA="${OPA:-/tmp/p151/bin/opa}"
POL="${POL:-/tmp/p151/m3m3tic/policies}"
HERE="$(cd "$(dirname "$0")" && pwd)"
POS="$HERE/input/globant_shaped.json"
NEG="$HERE/input/negative_control.json"

CLEAN_FILES="ae/media-license.rego br/cdc-disclosure.rego in/ccpa-endorsement-2022.rego
jp/stealth-marketing-2023.rego kr/ai-basic-act-2026.rego kr/fair-labeling-disclosure.rego
mlm/income-claims-international.rego mx/profeco-nom051.rego ng/arcon-prevetting.rego
sa/mawthooq.rego sg/pdpa-ai-governance.rego tr/ecommerce-platform.rego"

run_arm () {
  label="$1"
  infile="$2"
  total=0
  fired=0
  list=""
  echo "### ARM: $label  (input: $(basename "$infile"))"
  for f in $CLEAN_FILES; do
    pkg=$(grep -m1 '^package' "$POL/$f" | awk '{print $2}')
    out=$("$OPA" eval -f json -d "$POL/$f" -i "$infile" "data.$pkg.deny" 2>&1)
    if ! printf '%s' "$out" | jq -e . >/dev/null 2>&1; then
      echo "  ERROR  $f :: $(printf '%s' "$out" | head -1 | cut -c1-110)"
      continue
    fi
    n=$(printf '%s' "$out" | jq '[.result[]?.expressions[]?.value[]?] | length')
    total=$((total + n))
    if [ "$n" -gt 0 ]; then
      fired=$((fired + 1))
      list="$list $f"
      printf '  FIRE   %-38s denies=%s\n' "$f" "$n"
      printf '%s' "$out" | jq -r '[.result[]?.expressions[]?.value[]?] | .[] | "           - [\(.severity // "?")] \(.rule // "?"): \(.message | .[0:160])"'
    else
      printf '  quiet  %-38s denies=0\n' "$f"
    fi
  done
  echo "  --> policies_fired=$fired  total_denies=$total"
  echo "  --> fired:$list"
  echo
}

run_arm "POSITIVE (Globant-shaped, unlabelled AI promo, 12 geos)" "$POS"
run_arm "NEGATIVE CONTROL (human editorial, DE/FR/NL, not an ad)" "$NEG"
