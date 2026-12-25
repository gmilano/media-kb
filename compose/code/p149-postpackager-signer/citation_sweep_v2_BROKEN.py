#!/usr/bin/env python3
"""Pass 149 citation sweeper v2 — fixes 148-R5 (quotation regex with no statutory gate, 70% FP).

Tier 1 = unattributed  : a statutory passage naming no document at all.
Tier 2 = attributed-but-unresolvable : names the instrument, gives nothing to resolve it with.
Resolvable = owner/name, a raw.githubusercontent URL, or a 7-40 hex commit within +/-25 lines.

Run:  python3 -I citation_sweep_v2.py <kb_root>
Prints EVERY hit and never reports only a count (Pattern 429 / P148).
"""
import os, re, sys

CODE_FENCE = re.compile(r'^\s*(```|~~~)')
# A statutory marker: the language a legal instrument actually uses.
MARKERS = [r'\bshall\b', r'\bProvided that\b', r'\bsub-rule\b', r'\bArticle\s+\d', r'§',
           r'\bdeberá\b', r'\bdeve\b', r'第\s*\d+\s*条', r'\d+\s*조', r'\bparagraph\s+\d',
           r'\bpursuant to\b', r'\bis hereby\b', r'\bsub-section\b', r'\bArt\.\s*\d']
MARKER_RE = re.compile('|'.join(MARKERS), re.IGNORECASE)
# An instrument is NAMED if a statute-shaped identifier appears in or near the quote.
INSTRUMENT_RE = re.compile(
    r'\b(Act|Law|Decree|Decreto|Lei|Ley|Resolution|Resolu|Regulation|Rules?|Directive|'
    r'Provisions|Code|Order|Notification|GB\s*\d|No\.\s*\d|n\.\s*\d|\d+/\d{4}|'
    r'Article\s+\d|Section\s+\d|Annex)\b', re.IGNORECASE)
RESOLVER_RE = re.compile(
    r'(raw\.githubusercontent\.com|github\.com/[\w.-]+/[\w.-]+|\b[0-9a-f]{7,40}\b|'
    r'\b[\w.-]+/[\w.-]+\.(?:md|rego|xml|json|cql|sql|txt|rs|go|py)\b)')
QUOTED = re.compile(r'[""«"]([^""«»"]{60,})[""»"]')

def words(s): return len(s.split())

def sweep(root):
    hits = []
    for dirpath, _, files in os.walk(root):
        if '.git' in dirpath.split(os.sep): continue
        for fn in sorted(files):
            if not fn.endswith('.md'): continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, root)
            try: lines = open(p, encoding='utf-8', errors='replace').read().split('\n')
            except OSError: continue
            infence = False
            for i, ln in enumerate(lines):
                if CODE_FENCE.match(ln): infence = not infence; continue
                if infence: continue
                cands = []
                if ln.lstrip().startswith('>') and words(ln) >= 15:
                    cands.append(ln.lstrip('> ').strip())
                for m in QUOTED.finditer(ln):
                    if words(m.group(1)) >= 15: cands.append(m.group(1))
                for c in cands:
                    if not MARKER_RE.search(c): continue      # the gate 148-R5 lacked
                    lo, hi = max(0, i-25), min(len(lines), i+26)
                    ctx = '\n'.join(lines[lo:hi])
                    named = bool(INSTRUMENT_RE.search(c) or INSTRUMENT_RE.search(ctx))
                    resolvable = bool(RESOLVER_RE.search(ctx))
                    if resolvable: continue                    # properly sourced
                    hits.append((2 if named else 1, rel, i+1, c[:150]))
    return hits

if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    hits = sweep(root)
    for tier in (1, 2):
        sel = [h for h in hits if h[0] == tier]
        print(f"\n===== TIER {tier} ({'unattributed' if tier==1 else 'attributed but UNRESOLVABLE'}) "
              f"= {len(sel)} =====")
        for _, rel, lineno, txt in sel:
            print(f"  {rel}:{lineno}\n      {txt}")
    print(f"\nTOTAL={len(hits)}  TIER1={sum(1 for h in hits if h[0]==1)}  "
          f"TIER2={sum(1 for h in hits if h[0]==2)}")
