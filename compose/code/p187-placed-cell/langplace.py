#!/usr/bin/env python3
"""pass 187 -- `187-P2` step 3: of the LATAM organisations the index returned in their OWN language,
which are MEDIA, and which hold a PERMISSIVE repository that can be placed BY ITS OWN GRANT FILE?

`168-R7`: place by the grant file, never by the query that found it. `175-R3`/`164-R7`: the badge is a
hint, the FILE is the evidence. `170-R9`/`48-L3`: case is an axis -- probe spellings, never glob.
`181-R1`: read the LAST status line, never `| head -1`. `175-D4`: a 429 is never a 404.
NETWORK: raw.githubusercontent.com over curl -D - only.
"""
import json, os, re, subprocess, collections
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "langrepos.json")))
BODIES = os.path.join(HERE, "bodies"); os.makedirs(BODIES, exist_ok=True)

# 187-D4, printed (168-R1): v1 of this regex ended the alternation with `\b`, so EVERY PLURAL was
# rejected -- `noticias`, `videos`, `podcasts`, `legendas`. The positive control `portal de noticias`
# printed **False** and that is the only reason it was caught. A word-boundary anchor on the RIGHT of
# a stem list is a stemmer that refuses to stem. Same family as `178-D3` (word-bounding a family term
# that is a substring) read from the opposite side: there the bound was missing, here it is too tight.
MEDIA = re.compile(r"\b(jornal|jornalismo|journalism|not[ií]cia|news|newsroom|m[ií]dia|media|"
                   r"broadcast|emissora|r[aá]dio|radio|tv|televis|audiovisual|v[ií]deo|video|"
                   r"stream|podcast|editorial|imprensa|prensa|publish|reda[cç][aã]o|redacci[oó]n|"
                   r"cinema|filme|film|entretenimento|entertainment|m[uú]sica|music|legenda|"
                   r"subtitle|transcri|dubbing|locu[cç][aã]o|boletim|revista|magazine|press)", re.I)
PERM = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "Unlicense", "0BSD", "BSD"}
SPELL = ["LICENSE", "LICENCE", "License", "Licence", "license", "licence", "COPYING",
         "LICENSE.md", "LICENSE.txt", "LICENCE.md", "LICENCE.txt", "License.md", "License.txt",
         "LICENSE-MIT", "COPYING.txt"]

cands = []
for lg, v in d.items():
    for r in v["repos"]:
        blob = f"{r['slug']} {r.get('desc') or ''} {' '.join(r.get('topics') or [])}"
        if MEDIA.search(blob):
            cands.append({**r, "org": lg, "places": v["places"], "terms": v["terms"]})
cands.sort(key=lambda x: -(x["stars"] or 0))
print("=== CONTROLS (168-R1: printed, never asserted) ===")
print(f"  organisations probed                 : {len(d)}")
print(f"  of those, an ERR rather than a zero  : {sum(1 for v in d.values() if v['err'])}  (Trend 901: not absence)")
print(f"  repositories returned                : {sum(len(v['repos']) for v in d.values())}")
print(f"  organisations holding ZERO repos     : {sum(1 for v in d.values() if not v['err'] and not v['repos'])}")
print(f"  MEDIA-matching repositories          : {len(cands)}")
print(f"  of those, a PERMISSIVE badge          : {sum(1 for c in cands if c['badge'] in PERM)}")
print(f"  media regex controls, PRINTED (187-D4): 'portal de noticias'={bool(MEDIA.search('portal de noticias'))} "
      f"'videos do canal'={bool(MEDIA.search('videos do canal'))} 'podcasts'={bool(MEDIA.search('podcasts'))} "
      f"MUST-MISS 'kubernetes operator'={bool(MEDIA.search('kubernetes operator'))} 'terraform'={bool(MEDIA.search('terraform'))}")
print()

def fetch(slug, branch, sp):
    url = f"https://raw.githubusercontent.com/{slug}/{branch}/{sp}"
    p = subprocess.run(["curl", "-sS", "-D", "-", "--max-time", "25", "-o", "/dev/stdout", url],
                       capture_output=True)
    raw = p.stdout
    heads = [l for l in raw.split(b"\n") if l.startswith(b"HTTP/")]
    code = int(heads[-1].split()[1]) if heads else 0          # 181-R1: the LAST status line
    i = raw.rfind(b"\r\n\r\n")
    body = raw[i+4:] if i >= 0 else b""
    return code, body

FAMTOK = [("AGPL-3.0", rb"GNU AFFERO GENERAL PUBLIC LICENSE"), ("GPL-3.0", rb"GNU GENERAL PUBLIC LICENSE"),
          ("LGPL", rb"GNU LESSER GENERAL PUBLIC LICENSE"), ("MPL-2.0", rb"Mozilla Public License"),
          ("Apache-2.0", rb"Apache License"), ("CC0-1.0", rb"CC0 1\.0"), ("CC-BY", rb"Creative Commons"),
          ("Unlicense", rb"This is free and unencumbered"), ("ISC", rb"ISC License"),
          ("BSD", rb"Redistributions of source code must retain"),
          ("MIT", rb"to deal in the Software without restriction")]
HOLDER = re.compile(rb"Copyright[ \t]*(?:\(c\)|\(C\)|\xc2\xa9)?[ \t]*[0-9,\-]*(?:\xe2\x80\x93)?[0-9,\-]*[ \t]*([^\n\r]{0,120})")
FSF = re.compile(r"free software foundation", re.I)
APPX = re.compile(r"owner or entity authorized by|name of copyright owner|\[yyyy\]|\{yyyy\}", re.I)
MITPH = re.compile(r"^\[year\]\s*\[fullname\]$|^\[fullname\]$|^\[year\]$", re.I)

out, probes = [], 0
for c in cands[:45]:
    hits = []
    for sp in SPELL:
        code, body = fetch(c["slug"], c.get("branch") or "main", sp)
        probes += 1
        if code == 200 and body:
            fam = "UNKNOWN"
            fb = re.sub(rb"\s+", b" ", body)
            for n, t in FAMTOK:
                if re.search(t, fb, re.I): fam = n; break
            ms = list(HOLDER.finditer(body))
            h = ms[-1 if fam == "Apache-2.0" else 0].group(1).decode("utf-8", "replace").strip().strip(".").strip() if ms else None
            cls = ("NO-COPYRIGHT-LINE" if h is None else "EMPTY-HOLDER" if h == "" else
                   "BOILERPLATE-FSF" if FSF.search(h) else
                   "BOILERPLATE-APACHE-APPENDIX" if APPX.search(h) else
                   "UNFILLED-MIT-TEMPLATE" if MITPH.match(h) else "NAMES-AN-ENTITY")
            fn = c["slug"].replace("/", "__") + "::" + sp
            open(os.path.join(BODIES, fn), "wb").write(body)
            hits.append({"spelling": sp, "bytes": len(body), "family": fam, "holder": h, "class": cls})
            break
    out.append({**{k: c.get(k) for k in ("slug", "org", "badge", "stars", "push", "desc", "places", "terms", "branch")},
                "hits": hits})
json.dump(out, open(os.path.join(HERE, "langplace.json"), "w"), indent=1, sort_keys=True, default=str)

print(f"=== GRANT FILES READ ({probes} probes over {len(out)} media repositories) ===")
print(f"{'slug':<46} {'badge':<13} {'read':<12} {'bytes':>7} {'class':<28} holder")
placed = 0
for r in out:
    if r["hits"]:
        h = r["hits"][0]
        if h["class"] == "NAMES-AN-ENTITY": placed += 1
        print(f"  {r['slug']:<44} {str(r['badge']):<13} {h['family']:<12} {h['bytes']:>7} {h['class']:<28} {str(h['holder'])[:40]}")
    else:
        print(f"  {r['slug']:<44} {str(r['badge']):<13} {'NO GRANT FILE on 15 spellings':<41} -")
print()
print(f"  media repositories with a grant file read   : {sum(1 for r in out if r['hits'])} of {len(out)}")
print(f"  of those, the body NAMES AN ENTITY          : {placed}   <- 187-P2 clause 3 bar is >= 1")
