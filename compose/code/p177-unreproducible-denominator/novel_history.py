#!/usr/bin/env python3
"""pass 177 -- nomination 1: re-run the advisor over the nomination sections of the last 30 passes.

176-R2 is the trap, and it is closed HERE in code rather than described: a nomination section lives
INSIDE intel/trends.md, so matching it against the whole catalogue matches it against ITSELF. Every
hit inside the section under test is dropped, and -- for intel/trends.md, the file with pass-bounded
sections throughout -- each surviving hit is classified PRIOR (in a pass section earlier than N) or
LATER. Only PRIOR/OTHERFILE hits can be what 174-R1 is about: a nomination restating material the
catalogue ALREADY held when it was written.

166-R2: this does not re-implement the advisor's tokenizer. It EXECUTES the wired tool's own source
for the definitions it needs, so the two cannot drift. novel.py runs its main() at import time,
which is why it is sliced at the first function this file does not need rather than imported.
"""
import os, re, sys, bisect, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

# --- load the wired advisor's own STOP / tokens() / phrases(), without running its main() ---
_src = open(os.path.join(ROOT, "compose/code/p174-absent-exemplar/novel.py"),
            encoding="utf-8").read()
_cut = _src.index("def load_corpus")
_ns = {"re": re, "os": os, "sys": sys, "collections": collections}
exec(compile(_src[:_cut], "novel.py[sliced]", "exec"), _ns)
tokens, phrases, FILES = _ns["tokens"], _ns["phrases"], _ns["FILES"]
print(f"  tokenizer: loaded from the wired novel.py ({_cut} bytes of its source), STOP={len(_ns['STOP'])} words")

TR = os.path.join(ROOT, "intel/trends.md")
lines = open(TR, encoding="utf-8", errors="replace").read().splitlines()

secs = []
for i, l in enumerate(lines, 1):
    if re.match(r"^## (Pass|Nominations for pass|Trend) ", l):
        p = re.search(r"[Pp]ass (\d+)", l)
        secs.append((i, int(p.group(1)) if p else None, l))
nom = {}
for idx, (ln, pn, l) in enumerate(secs):
    if l.startswith("## Nominations for pass "):
        n = int(re.search(r"pass (\d+)", l).group(1))
        end = secs[idx + 1][0] - 1 if idx + 1 < len(secs) else len(lines)
        nom[n] = (ln, end)

anchors = sorted((ln, pn) for ln, pn, _ in secs if pn)
alines = [a[0] for a in anchors]
def owner(line_no):
    j = bisect.bisect_right(alines, line_no) - 1
    return anchors[j][1] if j >= 0 else None

corpus = {}
for f in FILES:
    p = os.path.join(ROOT, f)
    if os.path.exists(p):
        corpus[f] = open(p, encoding="utf-8", errors="replace").read().lower().splitlines()

targets = sorted(n for n in nom if 147 <= n <= 176)
print(f"  nomination sections re-run : {len(targets)}  (passes {targets[0]}-{targets[-1]})")
print(f"  unit: 4-content-word phrase, self-section excluded (176-R2)\n")

flagged, detail = [], {}
for n in targets:
    s, e = nom[n]
    phs = set(phrases("\n".join(lines[s - 1:e]), 4))
    hits = collections.Counter()
    where = collections.defaultdict(list)
    for f, cl in corpus.items():
        same = (f == "intel/trends.md")
        for i, line in enumerate(cl, 1):
            if same and s <= i <= e:
                continue
            for ph in phs:
                if ph in line:
                    o = owner(i) if same else None
                    tag = "PRIOR" if (o is not None and o < n) else ("LATER" if o is not None else "OTHERFILE")
                    hits[tag] += 1
                    if len(where[tag]) < 4:
                        where[tag].append((f, i, ph))
    held = hits["PRIOR"] + hits["OTHERFILE"]
    if held:
        flagged.append(n); detail[n] = (dict(hits), where)
    print(f"   pass {n}: PRIOR={hits['PRIOR']:5}  OTHERFILE={hits['OTHERFILE']:5}  LATER={hits['LATER']:5}"
          f"   {'<-- already held' if held else ''}")

print(f"\n  nominations with >=1 phrase the catalogue already held: {len(flagged)} of {len(targets)}")
print(f"  bar (177-P1 clause 1): >= 5  =>  {'CONFIRMED' if len(flagged) >= 5 else 'REFUTED'}")
print(f"\n  EXEMPLARS, for the hand-check 176-R2 requires (a match is evidence to READ):")
for n in flagged:
    h, w = detail[n]
    for f, i, ph in (w.get("PRIOR") or w.get("OTHERFILE") or [])[:1]:
        print(f"   pass {n:3} <- {f}:{i}  \u201c{ph[:78]}\u201d")
