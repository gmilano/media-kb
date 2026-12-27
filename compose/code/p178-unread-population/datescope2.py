#!/usr/bin/env python3
"""pass 178 -- nomination 4: classify the 101 BARE citations of 2026-12-02 by sub-article.

177-D2's warning honoured: THE MAP IS WRITTEN FIRST, HERE, and the regex is derived from it.

  Art. 50(1)  PROVIDER duty. AI systems interacting directly with natural persons must be designed
              so the person is INFORMED they are interacting with an AI system.
  Art. 50(2)  PROVIDER duty. Systems GENERATING synthetic audio/image/video/text must MARK outputs
              in a MACHINE-READABLE format and make them detectable as artificially generated.
              >>> MACHINE-READABLE MARKING *IS* 50(2). Watermarking, provenance, C2PA, metadata
              >>> marking and detectability all land here, not in 50(1)/(4). <<<
  Art. 50(3)  DEPLOYER duty. Emotion recognition / biometric categorisation -> inform the persons.
  Art. 50(4)  DEPLOYER duty. Deepfakes -> DISCLOSE that the content is artificially generated or
              manipulated; public-interest text -> disclose. This is an AUDIENCE-FACING label.

The distinction that matters commercially: 50(2) is a FILE-FORMAT obligation on the producer;
50(4) is a DISCLOSURE obligation on the publisher. An artefact can satisfy one and not the other.
"""
import re, os, glob, json, collections
FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
MARK = re.compile(r"machine[- ]readable|marking|watermark|provenance|C2PA|content credential|"
                  r"detectab|metadata|embed|signature|signed|fingerprint", re.I)
DISC = re.compile(r"disclos|label(?:ling|ing|led)?|inform the|interacting with an AI|deepfake|"
                  r"audience|viewer|on-?screen|notice to", re.I)
SCOPE = re.compile(r"50\s*\(\s*[1234]\s*\)|Article\s*50\b|Art\.?\s*50\b", re.I)
rows=[]
for f in FILES:
    for i,l in enumerate(open(f,encoding="utf-8"),1):
        if "2026-12-02" not in l: continue
        scoped = bool(re.search(r"50\s*\(\s*[1234]\s*\)", l))
        rows.append({"file":f,"line":i,"scoped":scoped,"text":l.strip(),
                     "mark":bool(MARK.search(l)),"disc":bool(DISC.search(l))})
bare=[r for r in rows if not r["scoped"]]
print(f"  total citations of 2026-12-02 in the eight files : {len(rows)}   (pass 177 published 176)")
print(f"  carrying an explicit 50(n) sub-article           : {len(rows)-len(bare)}")
print(f"  BARE (no sub-article either way)                 : {len(bare)}   (nomination 4 says 101)")
m_only=[r for r in bare if r["mark"] and not r["disc"]]
d_only=[r for r in bare if r["disc"] and not r["mark"]]
both=[r for r in bare if r["mark"] and r["disc"]]
neither=[r for r in bare if not r["mark"] and not r["disc"]]
print(f"\n  of the BARE, by surrounding claim:")
print(f"   MARKING vocabulary only   -> genuinely 50(2) : {len(m_only)}   (178-P4 bar: >= 60)")
print(f"   DISCLOSURE vocabulary only -> 50(1)/(4)      : {len(d_only)}   (178-P4 bar: <= 10)")
print(f"   BOTH vocabularies present                    : {len(both)}")
print(f"   NEITHER -- a bare date with no duty language  : {len(neither)}")
json.dump({"total":len(rows),"bare":len(bare),"mark_only":len(m_only),"disc_only":len(d_only),
           "both":len(both),"neither":len(neither),
           "disc_only_rows":[{k:v for k,v in r.items() if k!='text'} for r in d_only],
           "sample_disc":[r["text"][:160] for r in d_only[:12]],
           "sample_neither":[f"{r['file']}:{r['line']} {r['text'][:120]}" for r in neither[:12]]},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"datescope2.json"),"w"),indent=1)
print("\n  --- DISCLOSURE-only rows (hand-read these, 176-R2) ---")
for r in d_only[:12]: print(f"   {r['file']}:{r['line']}  {r['text'][:120]}")
