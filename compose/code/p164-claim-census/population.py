import re,json,os,glob
# Table rows across all content files. A row = a line starting with | that is NOT a separator
# and NOT inside a fenced code block (163-R9 lesson: the sweep must know about fences).
FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
repo_re = re.compile(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:[)>\]\s/#,]|$)')
sep_re  = re.compile(r'^\|[\s:|-]+\|?\s*$')
rows=0; rows_with_repo=0; fence=0; perfile={}
repo_rows={}
for f in FILES:
    n=0; nr=0; infence=False
    for ln,line in enumerate(open(f,encoding='utf-8'),1):
        s=line.strip()
        if s.startswith('```') or s.startswith('~~~'):
            infence = not infence; fence+=1; continue
        if infence: continue
        if not s.startswith('|'): continue
        if sep_re.match(s): continue
        n+=1
        cells=[c.strip() for c in s.strip('|').split('|')]
        ms=repo_re.findall(s)
        if ms:
            nr+=1
            for o,r in ms:
                key=f"{o}/{r}".rstrip('.')
                repo_rows.setdefault(key.lower(),[]).append({"file":f,"line":ln,"cells":cells,"slug":key})
    perfile[f]=(n,nr); rows+=n; rows_with_repo+=nr
print("TOTAL table rows (fence-aware):",rows)
print("rows carrying a github.com repo:",rows_with_repo)
print("distinct repo slugs (lowercased):",len(repo_rows))
multi={k:v for k,v in repo_rows.items() if len(v)>1}
print("slugs appearing in >1 row:",len(multi))
for f,(n,nr) in perfile.items(): print(f"  {f:28s} rows={n:5d} with-repo={nr:5d}")
json.dump(repo_rows,open("compose/code/p164-claim-census/repo_rows.json","w"),ensure_ascii=False)
