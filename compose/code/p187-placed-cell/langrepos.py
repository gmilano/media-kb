#!/usr/bin/env python3
"""pass 187 -- `187-P2` step 2: do the 376 located organisations HOLD anything, and is any of it
media and permissively licensed?

`Trend 901`/`168-R5`: a `type:org` hit is NOT proof of an indexable repository, and an `org:` 422 is
a statement about indexable repositories, never about existence -- so every ERR is PRINTED and
counted separately from a genuine zero (`171-R3`: a sweep's zero is not a statement about the class).
`178-D4`: write the JSON INCREMENTALLY -- a hang must not lose the run.
`175-R3`/`164-R7`: `NOASSERTION` is not a claim the licence is unknown; the badge is a hint and the
FILE is the evidence (read in step 3).
"""
import json, os, re, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(HERE, "langindex2.json")))
new = [r for r in src["rows"] if r["new_to_catalogue"]]
OUT = os.path.join(HERE, "langrepos.json")
done = {}
if os.path.exists(OUT):
    done = json.load(open(OUT))

def gh(path, params, tries=5):
    for i in range(tries):
        cmd = ["gh", "api", "-X", "GET", path]
        for k, v in params.items():
            cmd += ["-f", f"{k}={v}"]
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0:
            try: return json.loads(p.stdout), None
            except Exception as e: return None, f"PARSE {e}"
        err = (p.stderr or p.stdout).strip().replace("\n", " ")[:160]
        if "rate limit" in err.lower() or "429" in err:
            time.sleep(12 * (i + 1)); continue
        return None, err
    return None, "RATE-LIMITED after retries"

for n, r in enumerate(new, 1):
    lg = r["login"]
    if lg in done:
        continue
    d, err = gh("search/repositories", {"q": f"org:{lg}", "per_page": "100", "sort": "stars"})
    if err:
        done[lg] = {"login": lg, "places": r["places"], "terms": r["terms"], "err": err, "repos": []}
    else:
        done[lg] = {"login": lg, "places": r["places"], "terms": r["terms"], "err": None,
                    "total": d.get("total_count"),
                    "repos": [{"slug": it["full_name"], "badge": (it.get("license") or {}).get("spdx_id"),
                               "stars": it.get("stargazers_count"), "push": (it.get("pushed_at") or "")[:10],
                               "desc": it.get("description"), "branch": it.get("default_branch"),
                               "topics": it.get("topics") or [], "lang": it.get("language")}
                              for it in d.get("items", [])]}
    if n % 10 == 0 or n == len(new):
        json.dump(done, open(OUT, "w"), indent=1, sort_keys=True, default=str)   # 178-D4
        print(f"  {n}/{len(new)} orgs probed, {sum(len(v['repos']) for v in done.values())} repos, "
              f"{sum(1 for v in done.values() if v['err'])} ERR", flush=True)
    time.sleep(2.2)
json.dump(done, open(OUT, "w"), indent=1, sort_keys=True, default=str)
print(f"DONE: {len(done)} orgs, {sum(len(v['repos']) for v in done.values())} repos, "
      f"{sum(1 for v in done.values() if v['err'])} ERR (Trend 901: an ERR is not a zero)")
