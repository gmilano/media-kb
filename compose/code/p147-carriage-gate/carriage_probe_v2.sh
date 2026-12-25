#!/usr/bin/env bash
# p147 carriage-layer provenance probe, REVISION 2.
# v1 defect (caught by this pass's own control): a case-insensitive substring grep over a
# repository containing lockfiles and minified bundles manufactures provenance hits out of
# base64 and npm integrity hashes ('...VJc2pAMw...' matched 'c2pa'; '...CAiGCJwI...' matched 'aigc').
# v2 restricts to SOURCE paths and excludes build artefacts. Path is the discriminant (3052-R2).
OUT="$1"; shift
: > "$OUT"; : > "${OUT}.paths"
EXCL=( --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=3rdparty --exclude-dir=vendor
       --exclude-dir=_next --exclude-dir=third_party --exclude-dir=dist --exclude-dir=build
       --exclude='*.map' --exclude='*.min.js' --exclude='*.min.css' --exclude='package-lock.json'
       --exclude='yarn.lock' --exclude='*.svg' --exclude='*.png' --exclude='*.jpg' )
INCL=( --include='*.c' --include='*.h' --include='*.cc' --include='*.cpp' --include='*.hpp'
       --include='*.go' --include='*.rs' --include='*.py' --include='*.js' --include='*.ts'
       --include='*.tsx' --include='*.java' --include='*.m3u8' --include='*.mpd' --include='*.xml'
       --include='*.md' --include='*.json' --include='*.yaml' --include='*.yml' )
for repo in "$@"; do
  d=/tmp/p147probe/$(echo "$repo" | tr '/' '_')
  rm -rf "$d"
  if ! timeout 900 git clone -q --depth 1 "https://github.com/$repo" "$d" 2>/dev/null; then
    echo "$repo|CLONE-FAILED" >> "$OUT"; continue
  fi
  src=$(grep -rl "${EXCL[@]}" "${INCL[@]}" -e '' "$d" 2>/dev/null | wc -l | tr -d ' ')
  C2PA=$(grep -rl "${EXCL[@]}" "${INCL[@]}" -e 'C2PA' -e 'c2pa' "$d" 2>/dev/null | wc -l | tr -d ' ')
  JUMBF=$(grep -rl "${EXCL[@]}" "${INCL[@]}" -e 'jumbf' -e 'JUMBF' "$d" 2>/dev/null | wc -l | tr -d ' ')
  CC=$(grep -ril "${EXCL[@]}" "${INCL[@]}" -e 'content credential' -e 'contentcredentials' "$d" 2>/dev/null | wc -l | tr -d ' ')
  SYN=$(grep -ril "${EXCL[@]}" "${INCL[@]}" -e 'synthid' "$d" 2>/dev/null | wc -l | tr -d ' ')
  AIGC=$(grep -rl "${EXCL[@]}" "${INCL[@]}" -e 'AIGC' "$d" 2>/dev/null | wc -l | tr -d ' ')
  PROV=$(grep -ril "${EXCL[@]}" "${INCL[@]}" -e 'provenance' "$d" 2>/dev/null | wc -l | tr -d ' ')
  echo "$repo|src=$src|C2PA=$C2PA|jumbf=$JUMBF|contentcred=$CC|synthid=$SYN|AIGC=$AIGC|provenance=$PROV" >> "$OUT"
  grep -rl "${EXCL[@]}" "${INCL[@]}" -e 'C2PA' -e 'c2pa' -e 'jumbf' -e 'JUMBF' -e 'AIGC' "$d" 2>/dev/null \
    | sed "s|$d/||" | head -25 | sed "s|^|$repo  |" >> "${OUT}.paths"
  rm -rf "$d"
done
