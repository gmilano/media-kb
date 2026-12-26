#!/usr/bin/env python3
"""
p152 NY §1512 CARRIAGE PROBE.

NY S6954--A § 1512 (Content provenance preservation), read verbatim from
corpus/NY-S6954-A_delivered-to-governor_mirror.txt:

  "A social media platform shall not delete, disassociate, or DEGRADE, IN WHOLE OR IN PART,
   provenance data from or associated with content uploaded to the social media platform by a
   covered user, unless and until the content is permanently deleted ... or ... required by law."

There is NO "to the extent technically feasible" qualifier in §1512 -- unlike California
AB 853, whose strip-prohibition carries exactly that defence. So this probe asks a commercial
question with a yes/no answer: does a routine platform transcode delete the label?
"""
import subprocess, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from singlecopy_gate import itxt_payloads, XMP_KEYWORD, crc_ok

HERE = os.path.dirname(os.path.abspath(__file__))
INP  = os.path.join(HERE, "input")
src  = os.path.join(INP, "arm_a_producer_only.png")

def copies(path):
    try:
        return len(itxt_payloads(open(path, "rb").read(), XMP_KEYWORD))
    except Exception as e:
        return f"unreadable:{e}"

PROFILES = {
    # name: ffmpeg args -- each is a plausible platform-side normalisation step
    "png_to_png_copy":    ["-i", src, "-c", "copy"],
    "png_to_png_reencode":["-i", src],
    "png_resize_1080":    ["-i", src, "-vf", "scale=1080:-1"],
    "png_to_jpeg":        ["-i", src, "-q:v", "2"],
    "png_to_webp":        ["-i", src],
}
EXT = {"png_to_png_copy":"png","png_to_png_reencode":"png","png_resize_1080":"png",
       "png_to_jpeg":"jpg","png_to_webp":"webp"}

def main():
    before = copies(src)
    print(f"SOURCE {os.path.basename(src)}: {before} label copy/copies, crc_ok="
          f"{crc_ok(open(src,'rb').read())}\n")
    rows = []
    for name, args in PROFILES.items():
        out = os.path.join(INP, f"carriage_{name}.{EXT[name]}")
        r = subprocess.run(["ffmpeg","-loglevel","error","-y"]+args+[out],
                           capture_output=True, text=True)
        if r.returncode != 0:
            rows.append((name, "ffmpeg-failed", r.returncode, r.stderr.strip()[:60]))
            continue
        after = copies(out) if EXT[name] == "png" else "n/a (not PNG)"
        # For non-PNG we fall back to a raw byte search for the TC260 namespace: the
        # question §1512 asks is whether the DATA survived, not whether a chunk did.
        raw = open(out, "rb").read()
        survived = b"tc260.org.cn/ns/AIGC" in raw
        rows.append((name, after, r.returncode, "DATA PRESENT" if survived else "DATA GONE"))

    print(f"{'profile':<22} {'iTXt copies':<14} {'exit':<6} {'TC260 payload'}")
    print("-"*68)
    for name, after, rc, note in rows:
        print(f"{name:<22} {str(after):<14} {rc:<6} {note}")

    gone = [n for n,a,rc,note in rows if note == "DATA GONE"]
    print(f"\n{len(gone)} of {len(rows)} profiles DESTROYED the provenance data"
          f" while returning exit code 0." if gone else "\nAll profiles preserved the data.")
    print("Profiles that destroyed it:", ", ".join(gone) if gone else "none")

if __name__ == "__main__":
    main()
