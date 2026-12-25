#!/usr/bin/env bash
# p139: licence bytes via CLONE, never the contents API.
# 134-R4: `gh api repos/{o}/{r}/contents/LICENSE` returns 403 (session-scoped) and
# manufactured 12 false ABSENTs in one pass. Clone is the channel that works.
# Spelling: we do NOT guess N spellings (healthcare's 48-L3: `raw` is case-sensitive and a
# short probe MANUFACTURES absences). We list the whole tree and match case-insensitively.
out="$1"; mkdir -p "$out"
while read -r r; do
  [ -z "$r" ] && continue
  d="$out/$(echo "$r" | tr '/' '_')"
  rm -rf "$d"
  if ! git clone -q --depth 1 --filter=blob:none --no-checkout "https://github.com/$r" "$d" 2>/dev/null; then
    printf '%-46s CLONE_FAILED\n' "$r"; continue
  fi
  names=$(git -C "$d" ls-tree -r --name-only HEAD 2>/dev/null \
          | grep -iE '^(licen[cs]e|copying|unlicense)' || true)
  if [ -z "$names" ]; then
    printf '%-46s NO_LICENCE_FILE_IN_TREE\n' "$r"
  else
    while read -r n; do
      [ -z "$n" ] && continue
      b=$(git -C "$d" cat-file -s "HEAD:$n" 2>/dev/null || echo "?")
      git -C "$d" cat-file -p "HEAD:$n" > "$d/.lic" 2>/dev/null
      printf '%-46s %-18s %8s B\n' "$r" "$n" "$b"
    done <<< "$names"
  fi
  sleep 1
done < "$(dirname "$0")/census_repos.txt"
