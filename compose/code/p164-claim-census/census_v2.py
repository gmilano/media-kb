import re,json
from collections import defaultdict
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
FORDER={f:i for i,f in enumerate(FILES)}
repo_re=re.compile(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:[)>\]\s/#,]|$)')
sep_re=re.compile(r'^\|[\s:|-]+\|?\s*$')
PERM={'mit','apache-2.0','bsd-3-clause','bsd-2-clause','bsd','isc','zlib','unlicense',
      'cc0-1.0','cc0','0bsd','bsl-1.0','boost','x11','ncsa'}
NONPERM={'gpl-3.0','gpl-2.0','gpl','agpl-3.0','agpl','lgpl-3.0','lgpl-2.1','lgpl','mpl-2.0','mpl',
         'busl-1.1','busl','sspl-1.0','sspl','elastic-2.0','elastic','epl-2.0','epl','osl-3.0',
         'commons clause','polyform','fair source','source-available','proprietary','cc-by-nc',
         'cc-by-sa','cc-by-nc-sa','gfdl','openldap','json license','eupl-1.2','eupl','cecill',
         'ms-pl','artistic-2.0','odbl','rpl-1.5'}
# 163-R7's lesson generalised: NOASSERTION / UNKNOWN is a BADGE VALUE, not a licence claim.
BADGE={'noassertion','unknown','?','n/a','—'}
tokre=re.compile(r'(?<![A-Za-z0-9-])(MIT|Apache[- ]?2\.0|BSD-3-Clause|BSD-2-Clause|BSD|ISC|Zlib|'
                 r'Unlicense|CC0-1\.0|CC0|0BSD|BSL-1\.0|Boost|X11|NCSA|'
                 r'AGPL-3\.0|GPL-3\.0|GPL-2\.0|LGPL-3\.0|LGPL-2\.1|LGPL|AGPL|GPL|MPL-2\.0|MPL|'
                 r'BUSL-1\.1|BUSL|SSPL-1\.0|SSPL|Elastic-2\.0|EPL-2\.0|EPL|OSL-3\.0|'
                 r'Commons Clause|PolyForm|Fair Source|source-available|[Pp]roprietary|'
                 r'CC-BY-NC-SA|CC-BY-NC|CC-BY-SA|GFDL|OpenLDAP|JSON License|EUPL-1\.2|EUPL|'
                 r'CeCILL|MS-PL|Artistic-2\.0|ODbL|RPL-1\.5|NOASSERTION)(?![A-Za-z0-9-])')
def klass(t):
    n=t.lower().replace('apache 2.0','apache-2.0')
    if n in PERM: return 'PERM'
    if n in NONPERM: return 'NONPERM'
    if n in BADGE: return 'BADGE'
    return None
# --- THE FIX: a LICENCE CELL is licence-DOMINANT, not a cell that merely mentions a licence. ---
# Strip markdown, byte counts, hashes, star/fork counts, dates, and the licence tokens themselves.
# What remains is "residue". A licence cell has little residue; a PROSE cell has a lot.
strip_re=re.compile(r'\[[^\]]*\]\([^)]*\)|https?://\S+|`[^`]*`|\*\*|[*_~⚠️✅🔴🥇📌]|'
                    r'\d[\d,.]*\s*(?:B|bytes|★|\*|f|stars?|forks?)|\(\s*\)|\b\d{4}-\d{2}-\d{2}\b|'
                    r'\bAPI\b|\bSPDX\b|\bsays?\b|\bread\b|\bfile\b|\bLICEN[SC]E(?:\.\w+)?\b|'
                    r'\bnorm\.?\b|\bverified\b|\bOR\b|\bAND\b|\bor\b|\band\b|\+|/|,|;|\.|:|-|\d')
def residue(cell,toks):
    s=cell
    for t in toks: s=s.replace(t,' ')
    s=strip_re.sub(' ',s)
    return re.sub(r'\s+','',s)
rows=[]
for f in FILES:
    infence=False
    for ln,line in enumerate(open(f,encoding='utf-8'),1):
        st=line.strip()
        if st.startswith('```') or st.startswith('~~~'): infence=not infence; continue
        if infence or not st.startswith('|') or sep_re.match(st): continue
        cells=[c.strip() for c in st.strip('|').split('|')]
        ms=repo_re.findall(st)
        if not ms: continue
        lic=[]
        for ci,c in enumerate(cells):
            toks=tokre.findall(c)
            if not toks: continue
            res=residue(c,toks)
            dominant = len(res)<=12          # measured threshold, reported below
            for t in toks:
                k=klass(t)
                if k: lic.append({'ci':ci,'tok':t,'k':k,'dom':dominant,'res':len(res)})
        if not lic: continue
        rows.append({'file':f,'line':ln,'slugs':sorted({f"{o}/{r}".rstrip('.').lower() for o,r in ms}),
                     'lic':lic,'raw':st})
print(f"rows with repo + >=1 licence token: {len(rows)}")
ncell=sum(len(r['lic']) for r in rows); ndom=sum(1 for r in rows for l in r['lic'] if l['dom'])
print(f"licence tokens total: {ncell}; in a DOMINANT cell: {ndom} ({100*ndom/ncell:.1f}%); "
      f"in PROSE: {ncell-ndom} ({100*(ncell-ndom)/ncell:.1f}%)")
by=defaultdict(list)
for r in rows:
    for s in r['slugs']: by[s].append(r)
def ordk(r): return (FORDER[r['file']],r['line'])
NEG=[r'published elsewhere as',r'grant verb ABSENT',r'-ish',r'are wrong',r'\bwrong\b',r'carve-?out',
     r'not MIT',r'not Apache',r'misreported',r'corrected',r'correction',r'🔴',r'\bbadge\b',
     r'\bverdict\b',r'published claim',r'no longer',r'relicen',r'moved to',r'\bstale\b',
     r'\bdefect\b',r'\bDRIFT\b',r'\(not ',r'Enterprise Edition',r'\bdual\b',r'⚠️']
negre=re.compile('|'.join(NEG))
strict=[]
for sl,rs in by.items():
    if len(rs)<2: continue
    rs=sorted(rs,key=ordk)
    for p in rs:
        # the LIVE row: a DOMINANT permissive cell, no non-permissive dominant cell in the same row,
        # and no negation marker anywhere in the row
        dom=[l for l in p['lic'] if l['dom']]
        if not dom: continue
        ks={l['k'] for l in dom}
        if ks!={'PERM'}: continue
        if negre.search(p['raw']): continue
        later=[n for n in rs if ordk(n)>ordk(p)
               and any(l['dom'] and l['k']=='NONPERM' for l in n['lic'])]
        if later:
            strict.append({'slug':sl,'nrows':len(rs),
                'perm':sorted({l['tok'] for l in dom}),
                'np':sorted({l['tok'] for l in later[0]['lic'] if l['dom'] and l['k']=='NONPERM'}),
                'live':f"{p['file']}:{p['line']}",'live_row':p['raw'][:260],
                'contra':f"{later[0]['file']}:{later[0]['line']}",'contra_row':later[0]['raw'][:260]})
            break
print(f"\nSTRICT v2 candidates: {len(strict)}")
json.dump(strict,open('compose/code/p164-claim-census/findings_v2.json','w'),indent=1)
for d in sorted(strict,key=lambda d:d['slug']):
    print(f"\n* {d['slug']} ({d['nrows']}r) {'/'.join(d['perm'])} -> {'/'.join(d['np'])}")
    print(f"  LIVE   {d['live']}  {d['live_row'][:180]}")
    print(f"  CONTRA {d['contra']}  {d['contra_row'][:180]}")
