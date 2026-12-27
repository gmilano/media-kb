#!/usr/bin/env python3
"""pass 183, `183-P3` -- JAPAN PROBED IN JAPANESE, with the frontier check FIRST (44-R1).

44-R1 in CJK: there is NO word boundary to bind a token with. `字幕` is a proper substring of
`字幕翻訳`, `字幕生成`, `自動字幕`; `放送` of `放送大学`, `放送局`, `同時放送`. A regex `\b` cannot help
because CJK has no `\b`. So the frontier check here is not "can I bind the token" -- it is
"WHAT DOES THE TOKEN ACTUALLY MATCH", read off the returned names and descriptions.
"""
import json, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
held = set()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        for s in SLUG.findall(line):
            held.add(s.rstrip(".").rstrip("/").lower())
PERMISSIVE = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","ISC","Unlicense","0BSD","Zlib","MIT-0","CC0-1.0"}
TOKENS = ["字幕", "放送", "生成AI", "報道", "字幕 生成", "放送 AI"]
out = {}
for t in TOKENS:
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={t} fork:false",
                        "-f","sort=stars","-f","order=desc","-f","per_page=40"],
                       capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        out[t] = {"status": (r.stderr or "")[:120].replace("\n"," "), "total": None, "items": []}
        continue
    d = json.loads(r.stdout)
    items = [{"slug": i["full_name"], "lic": (i.get("license") or {}).get("spdx_id") or "NOASSERTION",
              "stars": i["stargazers_count"], "push": (i.get("pushed_at") or "")[:10],
              "branch": i.get("default_branch") or "main",
              "desc": (i.get("description") or "").replace("\n"," ")[:120]} for i in d.get("items",[])]
    out[t] = {"status": "200", "total": d.get("total_count"), "items": items}
json.dump(out, open(os.path.join(HERE,"japan.json"),"w"), indent=1, ensure_ascii=False)

print("=== 183-P3  JAPAN IN JAPANESE — frontier check FIRST ===")
for t, v in out.items():
    if v["total"] is None:
        print(f"\n`{t}`  ERROR {v['status']}"); continue
    perm = [i for i in v["items"] if i["lic"] in PERMISSIVE]
    new  = [i for i in perm if i["slug"].lower() not in held]
    print(f"\n`{t}`  total={v['total']}  returned={len(v['items'])}  permissive={len(perm)}  NEW={len(new)}")
    for i in v["items"][:6]:
        print(f"    {i['stars']:>6}  {i['slug']:<40}{i['lic']:<14}{i['push']}  {i['desc'][:60]}")
    if new:
        print("  NEW+PERMISSIVE:")
        for i in new[:8]:
            print(f"    -> {i['stars']:>5}  {i['slug']:<40}{i['lic']:<14}{i['push']}  {i['desc'][:55]}")
