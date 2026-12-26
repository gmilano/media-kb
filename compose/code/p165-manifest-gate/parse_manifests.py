#!/usr/bin/env python3
"""Parse manifest-declared licences. Counts SHAPES explicitly, because 165-P2
predicts a string-only reader mis-reads >5% of manifests."""
import json, os, re, sys, tomllib, collections

MD = "manifests"
shapes = collections.Counter()
decl = {}        # slug -> {manifest: (licence_text, shape)}
unparsable = []

def norm(s):
    return re.sub(r'\s+', ' ', str(s)).strip()

for fn in sorted(os.listdir(MD)):
    path = os.path.join(MD, fn)
    for suf in ("pyproject.toml","package.json","Cargo.toml","composer.json"):
        if fn.endswith("."+suf):
            slug = fn[:-(len(suf)+1)].replace("__","/"); kind = suf; break
    else:
        continue
    raw = open(path,"rb").read()
    lic, shape = None, None
    try:
        if kind.endswith(".json"):
            d = json.loads(raw.decode("utf-8","replace"))
            v = d.get("license")
            if isinstance(v, str): lic, shape = v, "json:string"
            elif isinstance(v, dict): lic, shape = v.get("type") or v.get("file"), "json:object"
            elif isinstance(v, list): lic, shape = "/".join(map(str,v)), "json:array"
            elif "licenses" in d:
                ls = d["licenses"]
                if isinstance(ls, list):
                    lic = "/".join(x.get("type","?") if isinstance(x,dict) else str(x) for x in ls)
                    shape = "json:licenses[] (deprecated)"
                elif isinstance(ls, dict): lic, shape = ls.get("type"), "json:licenses{}"
        else:
            d = tomllib.loads(raw.decode("utf-8","replace"))
            proj = d.get("project", {})
            v = proj.get("license")
            if isinstance(v, str): lic, shape = v, "toml:string"
            elif isinstance(v, dict):
                if "text" in v: lic, shape = v["text"], "toml:{text}"
                elif "file" in v: lic, shape = "FILE:"+str(v["file"]), "toml:{file}"
            if lic is None and "license" in d:          # Cargo [package] at top or bare
                v2 = d["license"]
                if isinstance(v2,str): lic, shape = v2, "toml:string"
            if lic is None and "package" in d and isinstance(d["package"],dict):
                pk = d["package"]
                if isinstance(pk.get("license"), str): lic, shape = pk["license"], "toml:string"
                elif pk.get("license-file"): lic, shape = "FILE:"+str(pk["license-file"]), "toml:license-file"
            if lic is None:
                tp = d.get("tool",{}).get("poetry",{})
                if isinstance(tp.get("license"), str): lic, shape = tp["license"], "toml:poetry"
            if lic is None:
                cl = [c for c in proj.get("classifiers",[]) if "License ::" in c]
                if cl: lic, shape = "/".join(cl), "toml:classifiers (deprecated)"
            if lic is None and proj.get("license-files"):
                lic, shape = "FILES:"+"/".join(map(str,proj["license-files"])), "toml:license-files"
    except Exception as e:
        unparsable.append((slug, kind, type(e).__name__)); shapes["UNPARSABLE"] += 1; continue

    if lic is None:
        shapes["absent"] += 1
    else:
        shapes[shape] += 1
        decl.setdefault(slug, {})[kind] = [norm(lic), shape]

print("=== SHAPE DISTRIBUTION (165-P2) ===")
tot = sum(shapes.values())
for k, v in shapes.most_common():
    print(f"  {k:34s} {v:5d}  {100*v/tot:5.1f}%")
print(f"  {'TOTAL manifests':34s} {tot:5d}")
named = sum(v for k,v in shapes.items() if k not in ("absent","UNPARSABLE"))
strings = shapes["json:string"] + shapes["toml:string"]
print(f"\nmanifests NAMING a licence: {named}")
print(f"  of those, bare-string shape: {strings} ({100*strings/named:.1f}%)")
print(f"  NON-string shapes (a string-only reader misses these): {named-strings} ({100*(named-strings)/named:.1f}%)")
print(f"  UNPARSABLE: {len(unparsable)}")
for u in unparsable[:12]: print("   ", u)
json.dump(decl, open("declared.json","w"), indent=1)
print(f"\nrepos with a manifest-declared licence: {len(decl)}")
