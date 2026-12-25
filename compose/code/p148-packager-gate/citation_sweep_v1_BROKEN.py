"""pass 148: find VERBATIM quoted passages that carry no resolvable source.

A passage counts as verbatim-statutory if it is a markdown blockquote of >= 25 words
containing quote marks. It is 'sourced' if a github repo path (owner/name), a raw
URL, a commit sha or an explicit host URL appears within +/- WINDOW lines.
"""
import io, re, sys, os

WINDOW = 25
MINWORDS = 25
REPO = re.compile(r'(github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+|`[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+`|raw\.githubusercontent|\b[0-9a-f]{7,40}\b|https?://)')

def sweep(path):
    lines = io.open(path, encoding="utf-8").read().split("\n")
    # group consecutive blockquote lines into passages
    passages, cur, start = [], [], None
    for i, l in enumerate(lines):
        if l.lstrip().startswith(">"):
            if start is None: start = i
            cur.append(l)
        else:
            if cur: passages.append((start, i - 1, " ".join(cur)))
            cur, start = [], None
    if cur: passages.append((start, len(lines) - 1, " ".join(cur)))

    out = []
    for a, b, text in passages:
        if '"' not in text and '\u201c' not in text: continue
        if len(text.split()) < MINWORDS: continue
        ctx = "\n".join(lines[max(0, a - WINDOW): b + WINDOW + 1])
        if not REPO.search(ctx):
            out.append((a + 1, b + 1, re.sub(r'\s+', ' ', text)[:150]))
    return out

total = 0
for path in sys.argv[1:]:
    res = sweep(path)
    print("### %s -> %d unsourced verbatim passage(s)" % (os.path.basename(path), len(res)))
    for a, b, t in res:
        print("   L%d-%d  %s" % (a, b, t))
    total += len(res)
print("TOTAL UNSOURCED =", total)
