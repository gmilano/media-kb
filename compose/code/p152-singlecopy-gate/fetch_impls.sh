#!/usr/bin/env bash
# p152: fetch the candidate Annex E implementations. Existence by git ls-remote (NOT an
# identity test, 145-R3/147-R3); content by raw.githubusercontent.com.
set -u
cd "$(dirname "$0")"
while IFS='|' read -r repo path out; do
  [ -z "$repo" ] && continue
  if git ls-remote --exit-code "https://github.com/$repo" >/dev/null 2>&1; then ex=EXISTS; else ex=MISSING; fi
  code=$(curl -sL -o "impl/$out" -w '%{http_code}' --max-time 60 \
     "https://raw.githubusercontent.com/$repo/HEAD/$path")
  sz=$(stat -c%s "impl/$out" 2>/dev/null || echo 0)
  printf '%-38s %-8s HTTP=%s BYTES=%s\n' "$repo" "$ex" "$code" "$sz"
done <<'LIST'
CherryHQ/cherry-studio-app|src/backend/services/file/metadata/xmpMetadata.ts|cherry_xmpMetadata.ts
MatrixA/aicheck|src/detector/xmp.rs|aicheck_xmp.rs
jeffstric/ZJT|utils/aigc_marking.py|zjt_aigc_marking.py
volcengine/ve-tos-java-sdk|src/main/java/com/volcengine/tos/model/bucket/AIGCMetadata.java|volc_AIGCMetadata.java
wangzhishou/OneBox|core/model/src/main/java/com/shifenmiao/model/ai/AIGCInfo.kt|onebox_AIGCInfo.kt
Gitruck/cli|src/lib/cover-embed.ts|gitruck_cover_embed.ts
wiltodelta/remove-ai-watermarks|src/remove_ai_watermarks/metadata.py|removeaiwm_metadata.py
LIST
