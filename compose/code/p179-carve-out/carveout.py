#!/usr/bin/env python3
"""pass 179 -- nomination 1: THE ASSET-CARVE-OUT CENSUS, re-priced.

The nomination asks for a sweep over ">= 1,000 already-fetched bodies". Measured before the seal:
there are 179 bodies committed in this repository and the addressable ceiling is 593 slugs
(pop_sealed.json). The 272 bodies pass 178 read are GITIGNORED BY POLICY (.gitignore:29) -- this
repository deliberately keeps licence bodies re-fetchable rather than fetched, so the nomination
priced a sweep against files its own repo guarantees are absent. 177-R1, sixth reproduction.

Rules armed:
  178-D3  every family/predicate term is WORD-BOUNDED (MPL matched IMPLIED, ISC matched DISCLAIM).
  164-R6  bytes from a binary read, never a text-mode read (CRLF).
  172-R2  no hardcoded "main": trunk comes from the sealed population or ls-remote --symref.
  178-D4  JSON is written INCREMENTALLY, not only at the end.
  167-R5  whitespace flattened before matching, so a template line break cannot hide a phrase.
  176-R2  a match is a CANDIDATE. Nothing here is a row until it is hand-read.

The discriminant the nomination does not name, and the one that decides the census:
BOILERPLATE vs BESPOKE. Apache-2.0 section 6 carves out trade names and trademarks in EVERY Apache
file; a count of `trademark` is therefore a count of Apache files. A carve-out is BESPOKE only when
the excluded thing is a NAMED artefact class outside the standard clause.
"""
import json, os, re, subprocess, sys, collections
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT  = os.path.join(HERE, "bodies"); os.makedirs(OUT, exist_ok=True)
SEAL = json.load(open(os.path.join(HERE, "pop_sealed.json")))
PAIRS = SEAL["pairs"]
_TC = os.path.join(HERE, "trunk_cache.json")
_cache = json.load(open(_TC)) if os.path.exists(_TC) else {}
# warm start: trunks already resolved by pass 178, never re-spent (147-R3)
for src in ["compose/code/p178-unread-population/trunk_cache.json"]:
    p = os.path.join(ROOT, src)
    if os.path.exists(p):
        for k, v in json.load(open(p)).items(): _cache.setdefault(k.lower(), v)

def resolve_trunk(slug, hint):
    if hint: return hint
    k = slug.lower()
    if k in _cache: return _cache[k]
    try:
        p = subprocess.run(["git","ls-remote","--symref",f"https://github.com/{slug}","HEAD"],
                           capture_output=True, text=True, timeout=60)
        for ln in p.stdout.splitlines():
            if ln.startswith("ref:"):
                _cache[k] = ln.split()[1].rsplit("/",1)[-1]; return _cache[k]
    except Exception: pass
    _cache[k] = None; return None

# ---- the carve-out predicates the nomination names, WORD-BOUNDED (178-D3) ----
PRED = {
 "does_not_apply_to":  r"\bdoes not apply to\b",
 "property_of":        r"\b(are|is|remains?|remain) the (?:sole |exclusive )?property of\b",
 "may_not_be_reproduced": r"\bmay not be reproduced\b",
 "excluding":          r"\bexcluding the\b",
 "except_the":         r"\bexcept (?:for )?the\b",
 "trademark":          r"\btrade ?marks?\b",
 "logo":               r"\blogos?\b",
 "font":               r"\bfonts?\b",
 "typeface":           r"\btypefaces?\b",
 "theme":              r"\bthemes?\b",
 "assets":             r"\bassets?\b",
}
PRED_RE = {k: re.compile(v, re.I) for k, v in PRED.items()}

# ---- boilerplate the predicates fire on in every file of that family ----
APACHE6 = re.compile(r"6\.\s*Trademarks\.\s*This License does not grant permission to use the "
                     r"trade names, trademarks, service marks, or product names", re.I)
APACHE6_LOOSE = re.compile(r"This License does not grant permission to use the trade names, "
                           r"trademarks", re.I)
MIT_TM_NONE = re.compile(r"Permission is hereby granted, free of charge", re.I)
GPL_ASSET = re.compile(r"\"?The Program\"? refers to any copyrightable work", re.I)
OFL = re.compile(r"SIL OPEN FONT LICENSE", re.I)
CC = re.compile(r"Creative Commons (Attribution|Legal Code|Corporation)", re.I)
# a BESPOKE carve-out names something outside the standard clause: a company, a foundry, a theme,
# a font family, an image set. Heuristic SIGNAL only -- every hit is hand-read (176-R2).
BESPOKE_SIG = re.compile(
    r"(?:\btypefaces?\b|\bfonts?\b|\btheme\b|\bimages?\b|\bphotograph|\bbrand(?:ing)?\b|"
    r"\bartwork\b|\bassets?\b|\bicons?\b|\bsound|\bmusic\b|\bvideo\b|\bdata(?:set)?\b)", re.I)
RULE_SPLIT = re.compile(r"(?m)^\s*(?:-{3,}|={3,}|\*{3,}|_{3,})\s*$")

def fetch(rec):
    slug, path, hint = rec["slug"], rec["path"], rec.get("ref")
    tr = resolve_trunk(slug, hint)
    if not tr:
        return {"slug":slug,"path":path,"http":"ls-remote-REFUSED","read":False}
    dest = os.path.join(OUT, slug.replace("/","__") + "." + path.replace("/","__"))
    if not (os.path.exists(dest) and os.path.getsize(dest) > 0):
        try:
            p = subprocess.run(["curl","-s","--max-time","40","-o",dest,"-w","%{http_code}",
                                f"https://raw.githubusercontent.com/{slug}/{tr}/{path}"],
                               capture_output=True, text=True, timeout=60)
            code = (p.stdout or "000").strip()[-3:]
        except subprocess.TimeoutExpired: code = "124"
        if code != "200":
            if os.path.exists(dest): os.remove(dest)
            return {"slug":slug,"path":path,"http":code,"read":False,"ref":tr}
    raw = open(dest,"rb").read()                       # 164-R6
    return classify(slug, path, tr, raw)

def classify(slug, path, tr, raw):
    txt  = raw.decode("utf-8","replace")
    flat = re.sub(r"\s+", " ", txt)                    # 167-R5
    hits = {k: len(r.findall(flat)) for k, r in PRED_RE.items() if r.search(flat)}
    ap6  = bool(APACHE6.search(flat) or APACHE6_LOOSE.search(flat))
    # strip the Apache trademark clause and re-measure, so "trademark" is not a count of Apache
    stripped = APACHE6_LOOSE.sub(" ", flat)
    stripped = re.sub(r"6\.\s*Trademarks\..{0,400}?(?=7\.\s*Disclaimer|$)", " ", stripped, flags=re.I|re.S)
    hits_ns = {k: len(r.findall(stripped)) for k, r in PRED_RE.items() if r.search(stripped)}
    rule = bool(RULE_SPLIT.search(txt))
    tail = RULE_SPLIT.split(txt)[-1] if rule else ""
    return {"slug":slug,"path":path,"ref":tr,"http":"200","read":True,"bytes":len(raw),
            "first": next((l.strip() for l in txt.splitlines() if l.strip()), "")[:90],
            "pred": hits, "pred_no_apache6": hits_ns, "apache6": ap6,
            "has_rule_split": rule, "tail_len": len(tail.strip()),
            "tail_has_signal": bool(BESPOKE_SIG.search(tail)) if rule else False,
            "bespoke_signal": bool(BESPOKE_SIG.search(stripped)),
            "n_pred_no_boiler": len(hits_ns)}

if __name__ == "__main__":
    print(f"  sealed population: {len(PAIRS)} (slug,path) pairs / "
          f"{len({p['slug'] for p in PAIRS})} slugs   [nomination said >= 1,000 already fetched]")
    sys.stdout.flush()
    res, J = [], os.path.join(HERE, "carveout.json")
    with ThreadPoolExecutor(max_workers=10) as ex:
        for i, r in enumerate(ex.map(fetch, PAIRS)):
            res.append(r)
            if (i+1) % 40 == 0:                        # 178-D4: write INCREMENTALLY
                json.dump(res, open(J,"w"), indent=1)
                json.dump(_cache, open(_TC,"w"), indent=1)
                print(f"   ... {i+1}/{len(PAIRS)}"); sys.stdout.flush()
    json.dump(res, open(J,"w"), indent=1); json.dump(_cache, open(_TC,"w"), indent=1)
    read = [r for r in res if r.get("read")]
    nonhttp = collections.Counter(r.get("http") for r in res if not r.get("read"))
    print(f"\n  READ: {len(read)} of {len(PAIRS)}    not read: {dict(nonhttp)}")
    tm = [r for r in read if "trademark" in r["pred"]]
    tm_ns = [r for r in read if "trademark" in r["pred_no_apache6"]]
    print(f"  `trademark` ANY                    : {len(tm)}")
    print(f"  `trademark` after Apache-6 removed : {len(tm_ns)}   <-- the boilerplate discriminant")
    for k in PRED:
        a = sum(1 for r in read if k in r["pred"]); b = sum(1 for r in read if k in r["pred_no_apache6"])
        print(f"    {k:22s} any={a:4d}  non-boilerplate={b:4d}")
    cand = [r for r in read if r["n_pred_no_boiler"] and r["bespoke_signal"]]
    print(f"\n  CANDIDATES for hand-reading: {len(cand)}")
    json.dump(cand, open(os.path.join(HERE,"candidates.json"),"w"), indent=1)
