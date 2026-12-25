"""pass 148, instrument v2. v1 had two defects, both found by reading its hits:
  (1) no statutory-language gate -> a file's own header blurb scored as a statute;
  (2) blockquotes only -> every INLINE verbatim quotation was invisible to it.
"""
import io, re, sys, os

WINDOW = 25
MINWORDS = 15
SRC = re.compile(r'(github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+|`[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+`'
                 r'|raw\.githubusercontent|\b[0-9a-f]{7,40}\b|https?://)')
# statutory register: a quotation of law, not of a person or of this KB itself
STAT = re.compile(r'\b(shall|Provided that|sub-rule|sub-section|Article|Art\.|§|paragraph|'
                  r'pursuant to|is required to|must be|deberá|debe |será |artículo|deve |'
                  r'第[一二三四五六七八九十百]+条|조\b)', re.I)
INLINE = re.compile(r'[*_]{0,2}["\u201c]([^"\u201c\u201d]{80,})["\u201d][*_]{0,2}')

def passages(lines):
    cur, start = [], None
    for i, l in enumerate(lines):
        if l.lstrip().startswith(">"):
            if start is None: start = i
            cur.append(l)
        else:
            if cur: yield (start, i - 1, " ".join(cur), "block")
            cur, start = [], None
    if cur: yield (start, len(lines) - 1, " ".join(cur), "block")

def sweep(path):
    lines = io.open(path, encoding="utf-8").read().split("\n")
    cands = list(passages(lines))
    # inline quotations, joined across the wrapped lines they sit on
    joined = " ".join(lines)
    for i in range(len(lines)):
        window = " ".join(lines[i:i + 4])
        for m in INLINE.finditer(window):
            cands.append((i, min(i + 3, len(lines) - 1), m.group(1), "inline"))
    seen, out = set(), []
    for a, b, text, kind in cands:
        if len(text.split()) < MINWORDS: continue
        if not STAT.search(text): continue
        key = re.sub(r'\W+', '', text)[:60]
        if key in seen: continue
        seen.add(key)
        ctx = "\n".join(lines[max(0, a - WINDOW): b + WINDOW + 1])
        if not SRC.search(ctx):
            out.append((a + 1, kind, re.sub(r'\s+', ' ', text)[:120]))
    return out

total = 0
for path in sys.argv[1:]:
    res = sweep(path)
    print("### %s -> %d unsourced statutory quotation(s)" % (os.path.basename(path), len(res)))
    for a, kind, t in res:
        print("   L%-6d [%s] %s" % (a, kind, t))
    total += len(res)
print("TOTAL UNSOURCED STATUTORY QUOTATIONS =", total)
