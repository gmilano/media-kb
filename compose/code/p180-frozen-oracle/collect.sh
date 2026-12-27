#!/usr/bin/env bash
# pass 180: collect candidate slugs for the key-exchange / content-protection sub-layer.
# 157-R3: `gh api .../contents` is NOT a retrieval channel. 174-R3: `gh api repos/<slug>` is not a
# channel either. `search/repositories` only, then raw.githubusercontent for the body.
cd "$(dirname "$0")" || exit 1
: > candidates.tsv
for Q in "cpix in:name,description" "drm key exchange in:name,description" \
         "widevine packager in:name,description" "clearkey dash in:name,description" \
         "playready drm in:name,description" "cenc encryption media in:name,description" \
         "content protection broadcast in:name,description" \
         "dash packager in:name,description" "subtitle burn-in encoder in:name,description" \
         "scte35 in:name,description" "c2pa provenance in:name,description"; do
  gh api -X GET search/repositories -f q="$Q" -f sort=stars -f order=desc -f per_page=30 2>/dev/null \
  | python3 -I -c '
import json,sys
d=json.load(sys.stdin)
for r in d.get("items",[]):
    lic=(r.get("license") or {}).get("spdx_id") or "NONE"
    print("\t".join([r["full_name"], str(r.get("stargazers_count",0)), lic,
                     (r.get("pushed_at") or "")[:10],
                     (r.get("description") or "").replace("\t"," ")[:110]]))
' >> candidates.tsv
  sleep 2
done
sort -u -o candidates.tsv candidates.tsv
echo "candidate rows: $(wc -l < candidates.tsv)"
