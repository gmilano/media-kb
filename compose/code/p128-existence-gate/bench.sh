#!/usr/bin/env bash
# Adversarial bench for verify_repos.sh.
#
# 3050-R5 (inherited from the fleet's healthcare pass): a planted defect that is
# a SILENT NO-OP makes the bench return the right verdict for the wrong reason.
# Every mutation below therefore ASSERTS that it actually changed the file, and
# the bench FAILS if a mutation did not bite.
set -uo pipefail
cd "$(dirname "$0")"
GATE=verify_repos.sh
PASS=0; FAIL=0
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT

ok   () { echo "  GREEN  $1"; PASS=$((PASS+1)); }
bad  () { echo "  RED    $1"; FAIL=$((FAIL+1)); }

# A list whose first entry is a repo that certainly exists.
cat > "$tmp/list.txt" <<EOF
git/git
torvalds/linux
EOF

# ---- control 1: the real gate on a real list must exit 0 -----------------
if bash "$GATE" "$tmp/list.txt" >/dev/null 2>&1; then
  ok "C1 unmutated gate accepts a list of real repositories (exit 0)"
else
  bad "C1 unmutated gate rejected real repositories"
fi

# ---- control 2: an absent repo must be reported, exit 2 ------------------
cat > "$tmp/withabsent.txt" <<EOF
git/git
gmilano/definitely-not-a-real-repo-128-xyz
EOF
bash "$GATE" "$tmp/withabsent.txt" >/dev/null 2>&1
[ $? -eq 2 ] && ok "C2 a genuinely absent repo exits 2 (finding, not silence)" \
             || bad "C2 absent repo did not exit 2"

# ---- mutation helper: assert the edit CHANGED THE FILE (3050-R5) ---------
mutate () {  # $1=label  $2=sed-expr  $3=expected-exit
  local label="$1" expr="$2" want="$3"
  cp "$GATE" "$tmp/m.sh"
  sed -i "$expr" "$tmp/m.sh"
  if cmp -s "$GATE" "$tmp/m.sh"; then
    bad "$label -- MUTATION WAS A SILENT NO-OP, bench proves nothing (3050-R5)"
    return
  fi
  bash "$tmp/m.sh" "$tmp/list.txt" >/dev/null 2>&1
  local got=$?
  [ "$got" -eq "$want" ] && ok "$label (exit $got as required)" \
                         || bad "$label -- expected exit $want, got $got"
}

# M1: break the negative control so the channel answers EXISTS unconditionally.
#     The gate must refuse to publish (exit 3), not sail through.
mutate "M1 channel always answers EXISTS -> gate must refuse (3)" \
       's|git ls-remote --exit-code --heads "https://github.com/\$1" >/dev/null 2>&1|true|' 3

# M2: break the channel so everything answers ABSENT (the proxy-403 shape).
#     The positive control must catch it: exit 3, NOT exit 2.
#     This is the exact defect that `curl -sI` exhibits in this environment.
mutate "M2 channel always answers ABSENT (proxy-403 shape) -> refuse (3), not 2" \
       's|git ls-remote --exit-code --heads "https://github.com/\$1" >/dev/null 2>&1|false|' 3

# M3: remove the negative-control gate entirely -> an always-EXISTS channel
#     would then be published as a clean pass. Mutate BOTH: delete the gate and
#     break the channel; a gate still sound would exit 3, a gutted one exits 0.
cp "$GATE" "$tmp/m3.sh"
perl -0pi -e 's/if \[ "\$\(probe "\$CONTROL_ABSENT"\)" != "ABSENT" \]; then.*?\nfi\n//s' "$tmp/m3.sh"
if cmp -s "$GATE" "$tmp/m3.sh"; then
  bad "M3 -- MUTATION WAS A SILENT NO-OP (3050-R5)"
else
  sed -i 's|git ls-remote --exit-code --heads "https://github.com/$1" >/dev/null 2>&1|true|' "$tmp/m3.sh"
  bash "$tmp/m3.sh" "$tmp/list.txt" >/dev/null 2>&1
  [ $? -eq 0 ] && ok "M3 removing the negative control DOES let a broken channel pass (gate is load-bearing)" \
               || bad "M3 negative control was not load-bearing -- gate 1 is decorative"
fi

# ---- negative control that must NOT fire: empty input ---------------------
: > "$tmp/empty.txt"
bash "$GATE" "$tmp/empty.txt" >/dev/null 2>&1
[ $? -eq 3 ] && ok "C3 empty input is an instrument error (3), not a clean pass" \
             || bad "C3 empty input did not exit 3"

echo
echo "BENCH: $PASS GREEN / $FAIL RED"
[ "$FAIL" -eq 0 ] || exit 1
