#!/usr/bin/env python3
"""pass 174 -- `make novel`: does a NOMINATION ask for what the catalogue already holds?

174-R1. Pass 173's nomination 1 called the composite-licence class "ONE REPOSITORY WIDE" and "THE
MOST EXPENSIVE CLASS THIS KB HAS FOUND", and set its bar at ">= 10 composites". Pass 111 published
the class (R111-1, per-path scope recorded), pass 141 audited it, and pass 142 published the rate at
scale: 10 of 164 = 6.1 % -- the nomination's own bar. Nothing checked.

172-R3 says this KB's CENSUS is not an oracle for this KB's PROSE. This is the mirror: this KB's
PROSE is an unused oracle for this KB's NOMINATIONS -- and a nomination sets the next pass's agenda,
so it is the more expensive of the two.

166-R2: this is wired as `make novel`, not described in a pattern. Pattern 502 was a rule written
into the files by the very pass that discovered rules must be in the call path; Pattern 506 is not
allowed to repeat that.

The tool is deliberately dumb and deliberately runs on the nomination TEXT rather than on rule ids:
`R111-1` was reachable by the phrase "which directory you take" and by no identifier at all.

Usage:  python3 -I novel.py <root> [nominations.md]
        default nominations file: the "## Nominations for pass N" section of intel/trends.md
Exit:   0 always -- this is an ADVISOR, not a gate. 169-R4 says a SKIP that returns 0 reads as a
        PASS, so a gate must fail loudly; this is not a gate and says so in its own output.
"""
import os, re, sys, collections

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]

STOP = set("""a an the and or of to in on for with by is are was were be been being this that these
those it its as at from not no any all each every some more most than then so such which what who
whom whose when where why how if but nor yet both either neither can could may might must shall
should will would do does did done has have had having one two three four five six seven eight nine
ten first second third new newest old older only also just even still already again further here
there about into over under between across per via versus vs within without before after during
while because since until unless whether though although however therefore thus hence rather
pass passes kb this_kb prediction predictions seal sealed falsifier mandatory nomination nominations
find finds found finding findings measure measured measurement measures report reported reports
say says said state stated states write written writes count counts counted row rows repo repos
repository repositories file files licence license grant grants""".split())

def tokens(s):
    return [w for w in re.findall(r"[a-z][a-z0-9.\-/]{3,}", s.lower()) if w not in STOP]

def phrases(s, n=4):
    """Contiguous n-grams of content words -- the unit that actually finds prior art. A rule id
    does not: R111-1 appears once in the whole KB and the nomination that duplicated it used no id."""
    ws = tokens(s)
    return [" ".join(ws[i:i + n]) for i in range(max(0, len(ws) - n + 1))]

def load_corpus(root):
    out = {}
    for f in FILES:
        p = os.path.join(root, f)
        if os.path.exists(p):
            out[f] = open(p, encoding="utf-8", errors="replace").read().lower()
    return out

def split_nominations(text):
    """Each numbered nomination becomes one unit."""
    body = text
    # the LAST such section is the current pass's; the first is 174's own and would make the
    # tool grade a pass that is already over.
    ms = list(re.finditer(r"^## Nominations for pass \d+.*$", text, re.M))
    if ms:
        m = ms[-1]
        body = text[m.end():]
        nxt = re.search(r"^## ", body, re.M)
        if nxt:
            body = body[:nxt.start()]
    parts = re.split(r"^\s*(\d{1,2})\.\s", body, flags=re.M)
    out = []
    for i in range(1, len(parts) - 1, 2):
        out.append((parts[i], parts[i + 1]))
    return out

def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--token")]
    TOKENS = []
    for a in sys.argv[1:]:
        if a.startswith("--token="):
            TOKENS = [t.strip() for t in a.split("=", 1)[1].split(",") if t.strip()]
    root = os.path.abspath(argv[0] if argv else ".")
    src = argv[1] if len(argv) > 1 else os.path.join(root, "intel/trends.md")
    if not os.path.exists(src):
        print(f"FAIL: {src} absent -- novel.py did not run."); return 0
    noms = split_nominations(open(src, encoding="utf-8", errors="replace").read())
    corpus = load_corpus(root)
    joined = "\n".join(corpus.values())

    print("— make novel: does a nomination ask for what the catalogue already holds? (174-R1) —")
    print(f"  corpus      : {len(corpus)} content files, {sum(len(v) for v in corpus.values()):,} chars")
    print(f"  nominations : {len(noms)} parsed from {os.path.relpath(src, root)}")
    # printed controls (168-R1)
    pos = "which directory you take"
    neg = "zzqq-this-phrase-is-a-printed-negative-control-zzqq"
    print(f"  control +   : {pos!r} -> {joined.count(pos)} hits (must be > 0; it is R111-1's phrase)")
    print(f"  control -   : invented phrase -> {joined.count(neg)} hits (must be 0)")
    print()
    flagged = 0
    for num, body in noms:
        hits = collections.Counter()
        for ph in phrases(body):
            for f, txt in corpus.items():
                if ph in txt:
                    hits[(f, ph)] += txt.count(ph)
        if hits:
            flagged += 1
            top = hits.most_common(4)
            print(f"  ⚠️  nomination {num}: {len(hits)} phrase(s) of >=4 content words already in the catalogue")
            for (f, ph), n in top:
                print(f"        {f}:{n}×  “{ph}”")
        else:
            print(f"  ✅ nomination {num}: no 4-word content phrase found elsewhere in the catalogue")
    print()
    # ---- layer 2: the DATA check, because layer 1 fails on its own motivating case. ------------
    # Measured in this pass: run against pass 173's own nomination set, the phrase matcher flags 4
    # of 6 and returns nomination 1 -- the one 174-R1 is ABOUT -- as CLEAN. Pass 173 wrote
    # "two distinct grant-family signatures"; pass 111 wrote "which directory you take". One class,
    # disjoint vocabulary, no shared 4-word phrase. The defect is SEMANTIC, not lexical, so a prose
    # matcher is the wrong instrument and saying so is the finding (173-R4's shape, declared in the
    # same pass that shipped the remedy instead of by the next one).
    #
    # What WOULD have caught it is a query over the catalogue's DATA rather than its prose: the
    # token COMPOSITE already stands in licence CELLS in five content files. So layer 2 takes the
    # nomination's distinctive rare nouns and counts them across the corpus, flagging any that is
    # already a load-bearing token here.
    print("— layer 2: TARGETED token check (--token w[,w...]) — 174-R1's only working form —")
    if not TOKENS:
        print("    no --token given. Layer 2 does NOT rank automatically, and the reason is measured:")
        print("    three automatic designs were built this pass and all three FAILED on the case that")
        print("    motivated the tool. (a) 4-word phrase matching returns nomination 1 CLEAN, because")
        print("    pass 173 wrote \"two distinct grant-family signatures\" and pass 111 wrote \"which")
        print("    directory you take\" -- one class, disjoint vocabulary. (b) Ranking tokens confined")
        print("    to a MINORITY of files returns nothing, because `composite` stood in 8 of 8 content")
        print("    files 76 times when that nomination was written -- in this KB ubiquity IS the prior")
        print("    art, so the filter discarded the only signal. (c) Ranking by raw count with a")
        print("    corpus-derived stoplist drowns it: this KB's own licence vocabulary runs 300-600")
        print("    occurrences, so `composite` at 76 never reaches the top six.")
        print("    => 174-R1 has NO cheap automatic remedy. The usable remedy is a DECLARATION a human")
        print("    can check: a nomination claiming novelty must name the pass it believes first found")
        print("    the class, or state that it searched and found none. This tool supports that by")
        print("    answering a claim-term on demand -- e.g. `--token composite`.")
    # Crude stemming, layer 2 only. Measured necessity: pass 173's nomination 1 writes
    # "composites"; this catalogue writes "COMPOSITE". Without a plural stem the single token that
    # carries the whole of 174-R1 does not match, and layer 2 fails the same case layer 1 fails.
    def stem(w):
        for suf in ("ies", "es", "s"):
            if len(w) > 4 and w.endswith(suf):
                return w[:-len(suf)] + ("y" if suf == "ies" else "")
        return w
    df = collections.Counter()
    stem_count = collections.Counter()
    for f, txt in corpus.items():
        ws = [stem(w) for w in tokens(txt)]
        for w in set(ws):
            df[w] += 1
        stem_count.update(ws)
    BOILER = {w for w, _ in stem_count.most_common(200)}
    if TOKENS:
        # A corpus query, not a per-nomination one: printed once.
        for w in TOKENS:
            # 176-D1: layer 2 was CASE-SENSITIVE on the query and case-FOLDED on the corpus, so an
            # UPPERCASE claim term read as ABSENT: `NOASSERTION` returned token x0 beside raw x1534,
            # `PolyForm` 0 beside 70, `BUSL` 0 beside 49, `SSPL` 0 beside 11 -- precisely the licence
            # identifiers this KB writes in capitals. The raw counter was broken the other way,
            # lowercasing the QUERY and not the CORPUS (`commons`: token x355 beside raw x265).
            # Both are fixed here; both are still PRINTED, because printing both is the only reason
            # the defect was visible at all (168-R1).
            st = stem(w.lower())
            raw = sum(t.lower().count(w.lower()) for t in corpus.values())
            print(f"    “{w}”: token×{stem_count[st]} in {df[st]}/{len(corpus)} files "
                  f"(raw substring ×{raw})")
    print()
    print(f"NOVEL ADVISORY: {flagged} of {len(noms)} nominations echo existing catalogue text.")
    print("This is an ADVISOR, not a gate: a phrase match is evidence to READ, never a verdict.")
    print("A nomination may legitimately restate prior art it intends to extend -- 174-R1 was that a")
    print("nomination restated prior art it did not KNOW about, and claimed novelty on top of it.")
    return 0

sys.exit(main())
