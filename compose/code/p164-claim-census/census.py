import re,json,sys
from collections import defaultdict
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
FORDER={f:i for i,f in enumerate(FILES)}
repo_re=re.compile(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:[)>\]\s/#,]|$)')
sep_re=re.compile(r'^\|[\s:|-]+\|?\s*$')
# licence vocabulary -> class
PERM={'mit','apache-2.0','apache 2.0','apache2.0','bsd-3-clause','bsd-2-clause','bsd','isc',
      'zlib','unlicense','cc0-1.0','cc0','0bsd','bsl-1.0','boost','postgresql','x11'}
NONPERM={'gpl-3.0','gpl-2.0','gpl','agpl-3.0','agpl','lgpl-3.0','lgpl-2.1','lgpl','mpl-2.0','mpl',
         'busl-1.1','busl','sspl-1.0','sspl','elastic-2.0','elastic','epl-2.0','epl','osl-3.0',
         'commons clause','polyform','fair source','source-available','proprietary','cc-by-nc',
         'cc-by-sa','cc-by-nc-sa','gfdl','openldap','json license','eupl-1.2','eupl','cecill',
         'ms-pl','artistic-2.0','odbl','rpl-1.5','noassertion'}
tokre=re.compile(r'\b(MIT|Apache[- ]?2\.0|Apache2\.0|BSD-3-Clause|BSD-2-Clause|BSD|ISC|Zlib|'
                 r'Unlicense|CC0-1\.0|CC0|0BSD|BSL-1\.0|Boost|X11|'
                 r'A?GPL-3\.0|A?GPL-2\.0|LGPL-3\.0|LGPL-2\.1|LGPL|AGPL|GPL|MPL-2\.0|MPL|'
                 r'BUSL-1\.1|BUSL|SSPL-1\.0|SSPL|Elastic-2\.0|Elastic|EPL-2\.0|EPL|OSL-3\.0|'
                 r'Commons Clause|PolyForm|Fair Source|source-available|proprietary|'
                 r'CC-BY-NC-SA|CC-BY-NC|CC-BY-SA|GFDL|OpenLDAP|JSON License|EUPL-1\.2|EUPL|'
                 r'CeCILL|MS-PL|Artistic-2\.0|ODbL|RPL-1\.5|NOASSERTION)\b',re.I)
def klass(t):
    n=t.lower().replace('apache 2.0','apache-2.0').replace('apache2.0','apache-2.0')
    if n in PERM: return 'PERM'
    if n in NONPERM: return 'NONPERM'
    return None
# NEGATION LIST — mandatory per nomination 1. A row carrying any of these QUALIFIES its own claim.
NEG=[r'published elsewhere as',r'grant verb ABSENT',r'grant verb absent',r'-ish',r'are wrong',
     r'\bwrong\b',r'carve-?out',r'not MIT',r'not Apache',r'commonly misreported',r'misreported',
     r'corrected',r'correction',r'🔴',r'\bclaim\b',r'\bbadge\b',r'\bverdict\b',r'\bREAD\b',
     r'published claim',r'was\s+MIT',r'no longer',r'relicen',r'moved to',r'\bstale\b',
     r'\bdefect\b',r'\bactually\b',r'\breally\b',r'despite',r'but the',r'however',
     r'\(not ',r'reported as',r'listed as',r'\bper bytes\b',r'by bytes',r'\bbytes\b',
     r'\bONLY\b',r'\bAND\b.*\bAND\b',r'dual',r'Enterprise Edition',r'core is',r'\bEE\b']
negre=re.compile('|'.join(NEG))
rows=[]; infence=False
for f in FILES:
    infence=False
    for ln,line in enumerate(open(f,encoding='utf-8'),1):
        s=line.rstrip('\n')
        st=s.strip()
        if st.startswith('```') or st.startswith('~~~'): infence=not infence; continue
        if infence or not st.startswith('|') or sep_re.match(st): continue
        cells=[c.strip() for c in st.strip('|').split('|')]
        ms=repo_re.findall(st)
        if not ms: continue
        # EVERY licence-naming cell (163-R6), not the first
        lcells=[]
        for ci,c in enumerate(cells):
            for t in tokre.findall(c):
                k=klass(t)
                if k: lcells.append((ci,t,k))
        if not lcells: continue
        slugs={f"{o}/{r}".rstrip('.').lower() for o,r in ms}
        rows.append({'file':f,'line':ln,'slugs':sorted(slugs),'lcells':lcells,
                     'ncells':len(cells),'neg':bool(negre.search(st)),'raw':st})
print(f"rows with >=1 repo AND >=1 licence token: {len(rows)}")
by=defaultdict(list)
for r in rows:
    for sl in r['slugs']: by[sl].append(r)
multi={k:v for k,v in by.items() if len(v)>1}
print(f"slugs with >=2 such rows: {len(multi)}")
def ordk(r): return (FORDER[r['file']],r['line'])
naive=[]; strict=[]
for sl,rs in multi.items():
    rs=sorted(rs,key=ordk)
    perm_rows=[r for r in rs if any(k=='PERM' for _,_,k in r['lcells'])]
    np_rows  =[r for r in rs if any(k=='NONPERM' for _,_,k in r['lcells'])]
    if not perm_rows or not np_rows: continue
    # NAIVE: any perm row before any nonperm row == conflict (no negation list, no self-correction)
    nv=[(p,n) for p in perm_rows for n in np_rows if ordk(p)<ordk(n)]
    if nv: naive.append((sl,nv[0][0],nv[0][1],len(rs)))
    # STRICT: the permissive row must be UNQUALIFIED -> no negation marker, and not self-correcting
    #         (self-correcting = the row itself carries BOTH classes, i.e. a correction row)
    for p in perm_rows:
        selfcorr=len({k for _,_,k in p['lcells']})>1
        if p['neg'] or selfcorr: continue
        later=[n for n in np_rows if ordk(p)<ordk(n)]
        if later:
            strict.append({'slug':sl,'live_file':p['file'],'live_line':p['line'],
                           'live_row':p['raw'][:300],
                           'contra_file':later[0]['file'],'contra_line':later[0]['line'],
                           'contra_row':later[0]['raw'][:300],
                           'perm_tokens':sorted({t for _,t,k in p['lcells'] if k=='PERM'}),
                           'np_tokens':sorted({t for _,t,k in later[0]['lcells'] if k=='NONPERM'}),
                           'nrows':len(rs)})
            break
print(f"NAIVE conflicts (no negation list): {len(naive)}")
print(f"STRICT defects (negation list + self-correction exclusion): {len(strict)}")
json.dump({'naive':[(s,p['file'],p['line'],n['file'],n['line'],c) for s,p,n,c in naive],
           'strict':strict},open('compose/code/p164-claim-census/findings.json','w'),indent=1)
print("\n=== STRICT, ordered by slug ===")
for d in sorted(strict,key=lambda d:d['slug']):
    print(f"\n* {d['slug']}  ({d['nrows']} rows)  {'/'.join(d['perm_tokens'])} -> {'/'.join(d['np_tokens'])}")
    print(f"  LIVE    {d['live_file']}:{d['live_line']}  {d['live_row'][:200]}")
    print(f"  CONTRA  {d['contra_file']}:{d['contra_line']}  {d['contra_row'][:200]}")
