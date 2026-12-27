#!/usr/bin/env bash
# pass 180 -- 175-R4 / Pattern 511: score the mandated regional research for novelty BEFORE
# publishing it.
#   179-D1  grep -F ALWAYS, never -E, and never a shell-interpolated pattern.
#   180-D1  NEVER `--` before the pattern: it ends option parsing, so a FOLLOWING `--include=*.md`
#           becomes a file operand and the filter is silently OFF. Measured: 222 files -> 1,670,
#           `media` 3,164 -> 5,409 and `LICENSE` 2,867 -> 35,915. Put every option BEFORE the
#           pattern and use `-e` to protect a leading dash.
#   180-D2  `awk -F: '{s+=$2}'` is wrong on this corpus: 3 of 222 .md paths contain a colon
#           (compose/code/p13?-*/corpus/...:...). Split on the LAST colon instead.
#   168-R1  controls are PRINTED, including the one that is not positive.
cd "$(dirname "$0")/../../.." || exit 1
score() {
  n=$(grep -rFc --include='*.md' -e "$1" . 2>/dev/null | sed 's/.*://' | awk '{s+=$1} END{print s+0}')
  printf '  %-46s %6s\n' "$1" "$n"
}
echo "=== CONTROLS (168-R1) ==="
score "media"; score "LICENSE"; score "qqzz-control-absent-180"
echo
echo "=== GLOBAL probes ==="
for t in "OpenHands" "Nous Research" "LangGraph" "CrewAI" "Pydantic AI" "LlamaIndex" "Dify" "n8n" \
         "MoneyPrinterTurbo" "MediaCrawler" "awesome-ai-media-cn" "Open Mercato" "Epesi" "Dolibarr" \
         "Flectra" "Odoo" "Akamai" "PwC" "Reuters Institute" "Nieman" "Cloudflare" "Trendshift" "OSS Insight"; do score "$t"; done
echo
echo "=== NORTH AMERICA ==="
for t in "Veritone" "Taboola" "33.6" "40.60" "SAG-AFTRA" "WGA" "Forrester" "Chambers" "voice clone"; do score "$t"; done
echo
echo "=== EMEA ==="
for t in "569" "DIGITALEUROPE" "AVMSD" "imec" "SMIT" "DoubleVerify" "520 million" "Eurostat" \
         "Council of Europe" "digital sovereignty" "Key Trends 2026"; do score "$t"; done
echo
echo "=== APAC ==="
for t in "Latham" "AI Basic Act" "22 January 2026" "20 February 2026" "Vietnam" "Grok" \
         "Media Partners Asia" "179 billion" "200 billion" "APOS" "ASEAN" "microdrama"; do score "$t"; done
echo
echo "=== LATAM ==="
for t in "Listín Diario" "El Comercio" "FLIP" "ADEPA" "SiPreBA" "Heinrich" "CTRL+J" \
         "Aspen Digital" "Uruguay" "Digital Child and Adolescent" "IAPA" \
         "International Fund for Public Interest Media" "AI Trends in LAC" "Latam-GPT"; do score "$t"; done
