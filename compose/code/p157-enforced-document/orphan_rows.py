"""Fence-aware detector for header/example rows left as data, and em-dash placeholder rows.
Pass 156's version gave 3 false positives by matching inside code fences and ASCII diagrams."""
import re, sys, glob
PLACEHOLDER = re.compile(r"^(nombre|repo|repositorio|licencia|licence|license|descripcion|"
                         r"descripción|description|name|url|tbd|por completar|to ?do|xxx|"
                         r"ejemplo|example|placeholder|n/?a|-+|—+|\.\.\.|\?+)$", re.I)
bad = rows = 0
for path in sys.argv[1:]:
    fence = False
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        s = line.strip()
        if s.startswith("```"):
            fence = not fence; continue
        if fence or not s.startswith("|") or not s.endswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not cells or all(re.fullmatch(r"[:\- ]+", c) for c in cells):
            continue                      # separator row
        rows += 1
        meaningful = [c for c in cells if c]
        if len(meaningful) >= 2 and all(PLACEHOLDER.fullmatch(c) for c in meaningful):
            print(f"  ORPHAN {path}:{n}: {s[:100]}"); bad += 1
print(f"{rows} table rows analysed, {bad} orphan/placeholder row(s)")
sys.exit(1 if bad else 0)
