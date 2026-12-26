#!/usr/bin/env bash
# Negative controls. Each mutation MUST make validate.py exit 1. A validator that passes
# everything measures nothing (the recurring defect class in this KB's own instruments).
set -u
cd "$(dirname "$0")"
pass=0; fail=0
check(){ # name, expect_exit, file, revision
  python3 -I validate.py "$3" --revision "$4" --quiet; got=$?
  if [ "$got" = "$2" ]; then echo "  ok      $1 (exit $got)"; pass=$((pass+1));
  else echo "  BROKEN  $1 (exit $got, wanted $2)"; fail=$((fail+1)); fi
}

mut(){ python3 -I -c "
import json,sys
r=json.load(open('report_v2027.json'))
exec(sys.argv[1])
json.dump(r,open(sys.argv[2],'w'),ensure_ascii=False)
" "$1" "$2"; }

echo "N0 baseline (must PASS)"
check "unmutated v2027"                 0 report_v2027.json v2027

echo "N1 drop a whole item"
mut "r['items']=[i for i in r['items'] if i['key']!='takedown_status']; r['statutory_item_count']=7" /tmp/n1.json
check "missing takedown_status"         1 /tmp/n1.json v2027

echo "N2 blank a required leaf"
mut "[i for i in r['items'] if i['key']=='self_assessment'][0]['data']['eval_art22p1_request_method']=''" /tmp/n2.json
check "empty leaf"                      1 /tmp/n2.json v2027

echo "N3 remove a required leaf key"
mut "del [i for i in r['items'] if i['key']=='art25_notifications'][0]['data']['art25p1i1_notified_count']" /tmp/n3.json
check "missing leaf"                    1 /tmp/n3.json v2027

echo "N4 flatten a 区分 leaf to a bare scalar (sub-item 9, AI takedown volume)"
mut "[i for i in r['items'] if i['key']=='takedown_status'][0]['data']['ai_assisted_takedown_count']=201295" /tmp/n4.json
check "bare scalar on partitioned leaf" 1 /tmp/n4.json v2027

echo "N4b flatten an UNpartitioned leaf (sub-item 12, AI appeal count) — must still PASS"
mut "[i for i in r['items'] if i['key']=='takedown_status'][0]['data']['takedown_appeals_against_ai_count']=6033" /tmp/n4b.json
check "bare scalar on unpartitioned leaf" 0 /tmp/n4b.json v2027

echo "N5 drop the machine-readability requirement"
mut "r['publication_requirements']=[r['publication_requirements'][0]]" /tmp/n5.json
check "missing 電子情報処理組織 requirement" 1 /tmp/n5.json v2027

echo "N6 drop the deadline"
mut "r['publication_deadline_computed']=None" /tmp/n6.json
check "missing deadline"                1 /tmp/n6.json v2027

echo "N7 THE RENUMBERING TEST — a v2026-shaped report validated as v2027"
check "v2026 report under v2027 rules"  1 report_v2026.json v2027
echo "N7b  ...and the reverse"
check "v2027 report under v2026 rules"  1 report_v2027.json v2026

echo
echo "negative controls: $pass ok, $fail broken"
[ "$fail" = 0 ] || exit 1
