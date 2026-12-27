#!/usr/bin/env python3
"""pass 187 -- `187-P4` step 2. The sealed clause ("the unexplained 51 falls below 30 once
multi-class membership is allowed") is VACUOUS BY CONSTRUCTION and the refutation says why: a body
that matches NO branch cannot be moved by re-ordering branches. Allowing multi-class membership can
only REDISTRIBUTE bodies that already matched at least one. What moves the unexplained class is
NAMING NEW BRANCHES -- and four of them are one-line predicates, found by READING the 51 (172-R3:
the count is not the evidence).

Zero network. `178-D1` bytes, never text. `168-R1` controls PRINTED.
"""
import json, os, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "branches.json")))
zero = [r for r in d["rows"] if r["n_classes"] == 0]

# the four branches pass 186's chain does not contain, each read off the bodies themselves
def n_extra_trailing_newline(b): return b.endswith(b"\n\n")
def n_no_blank_after_title(b):
    m = re.match(rb"(MIT License|The MIT License \(MIT\)|The MIT License)\r?\n(?!\r?\n)", b)
    return bool(m)
def n_third_title_spelling(b):   return b.startswith(b"The MIT License\n") or b.startswith(b"The MIT License\r\n")
def n_all_rights_reserved(b):    return b"All rights reserved." in b.split(b"Permission is hereby")[0]
def n_rst_underline(b):          return bool(re.match(rb"[^\n]{1,40}\r?\n=+\r?\n", b))
NEW = [("extra trailing newline at EOF", n_extra_trailing_newline, +1),
       ("no blank line after the TITLE", n_no_blank_after_title, -1),
       ("the THIRD title spelling `The MIT License`", n_third_title_spelling, +4),
       ("an inserted `All rights reserved.` line", n_all_rights_reserved, +22),
       ("an RST `===` title underline", n_rst_underline, None)]

hit = collections.defaultdict(list)
for r in zero:
    b = open(r["body"], "rb").read()
    names = [nm for nm, fn, _ in NEW if fn(b)]
    for nm in names: hit[nm].append(r)
    r["new_classes"] = names

print("=== CONTROLS (168-R1: printed, never asserted) ===")
print(f"  bodies matching NO branch of pass 186's six : {len(zero)}")
print(f"  positive control, the +22 group            : {sum(1 for r in zero if r['delta']==22)} bodies at delta exactly +22")
print(f"  must-miss control                          : {sum(1 for r in zero if r['delta']==9999)} at delta +9999 (must be 0)")
print()
print("=== THE FOUR BRANCHES PASS 186's CHAIN DOES NOT CONTAIN ===")
print(f"{'new branch':<46} {'bodies':>7} {'delta predicted':>16} {'deltas observed':>26}")
covered = set()
for nm, fn, dl in NEW:
    g = hit.get(nm, [])
    ds = collections.Counter(r["delta"] for r in g)
    covered.update(id(r) for r in g)
    print(f"{nm:<46} {len(g):>7} {str(dl) if dl is not None else 'varies':>16} "
          f"{str(dict(sorted(ds.items()))):>26}")
rest = [r for r in zero if id(r) not in covered]
print()
big = [r for r in rest if abs(r["delta"]) >= 100]
small = [r for r in rest if abs(r["delta"]) < 100]
print("=== WHAT THE FOUR BRANCHES DO NOT REACH ===")
print(f"  still unnamed                              : {len(rest)}")
print(f"    of those, |delta| >= 100 B               : {len(big)}  -- an MIT body PLUS appended content;")
print(f"                                                 the screen cannot predict a file that is not")
print(f"                                                 a canonical MIT body (148-R3)")
print(f"    of those, |delta| < 100 B                : {len(small)}   deltas {sorted(r['delta'] for r in small)}")
print()
named = len(zero) - len(rest)
print(f"=== RESULT: the 'unexplained' 51 is {named} NAMED + {len(big)} NOT-A-CANONICAL-MIT-BODY + {len(small)} genuinely unknown ===")
print(f"  named by four one-line predicates           : {named} of {len(zero)} = {100*named/len(zero):.1f} %")
print(f"  genuinely unexplained after this pass       : {len(small)} of {len(zero)} = {100*len(small)/len(zero):.1f} %")
print()
print("  the +22 class is ONE ORGANISATION, and that is the evidence it is ONE cause:")
for r in sorted(hit.get("an inserted `All rights reserved.` line", []), key=lambda x: x["body"]):
    print(f"      delta {r['delta']:+4}  {r['body'].split('/')[-1][:62]}")
json.dump({"new_branches": {nm: [r["body"] for r in hit.get(nm, [])] for nm, _, _ in NEW},
           "named": named, "zero": len(zero), "not_canonical_mit": len(big),
           "still_unknown": [{"body": r["body"], "delta": r["delta"]} for r in small]},
          open(os.path.join(HERE, "branches2.json"), "w"), indent=1, sort_keys=True)
