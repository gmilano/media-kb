import sys
path, secfile = sys.argv[1], sys.argv[2]
lines = open(path, encoding="utf-8").read().split("\n")
sec = open(secfile, encoding="utf-8").read().rstrip("\n")
for i, l in enumerate(lines):
    if l.startswith("## "):
        break
else:
    raise SystemExit("no ## heading found")
out = lines[:i] + sec.split("\n") + ["", ""] + lines[i:]
open(path, "w", encoding="utf-8").write("\n".join(out))
print(f"{path}: inserted {len(sec.split(chr(10)))} lines before line {i+1} ({lines[i][:60]})")
