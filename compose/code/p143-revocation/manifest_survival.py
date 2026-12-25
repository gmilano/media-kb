#!/usr/bin/env python3
"""Pass 143 — shelf debt 4: does the credential SURVIVE a re-encode?

Pass 142 published `Pattern 404` citing manifest survival. It cited it; it never
ran it. Debt 4 was ranked fourth because it "needs no new vocabulary and no new
region -- only a file and `ffmpeg`". `ffmpeg` is present in this environment, so
this runs it.

143-P4: the credential does NOT survive a re-encode by a non-provenance-aware tool.

🔴 DECLARED LIMIT, up front: `c2patool` is ABSENT here, so this does NOT write a
real C2PA manifest (no JUMBF box). It tests the TWO MECHANISMS a C2PA manifest
depends on, each separately and with a control:
    (1) does the SIDECAR/metadata carrying the credential survive?
    (2) does the ASSET HASH the credential binds to survive?
A real manifest needs BOTH. Either failure invalidates it.
"""
import os, subprocess, hashlib, json, sys

HERE = os.path.dirname(os.path.abspath(__file__))
S    = os.path.join(HERE, "survival")
OUT  = os.path.join(HERE, "out")

def sh(*a):
    return subprocess.run(a, capture_output=True, text=True)

def rule(t):
    print("\n" + "=" * 78); print(t); print("=" * 78)

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def pixel_hash(p):
    """Hash of the DECODED frames -- what a content-binding hash is computed over."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-"], capture_output=True)
    return hashlib.sha256(r.stdout).hexdigest(), len(r.stdout)

def tags(p):
    r = sh("ffprobe", "-v", "error", "-show_entries", "format_tags",
           "-of", "json", p)
    try:
        raw = json.loads(r.stdout).get("format", {}).get("tags", {})
    except Exception:
        return {}
    # 🔴 Matroska UPPERCASES tag keys on write. v2 tested `'content_credential' in
    # tags` case-sensitively and read a PRESENT tag as absent -- the same
    # case-sensitivity trap the fleet logged as `48-L3` for raw.githubusercontent.
    # Keys are normalised here so the measurement is of the PIPELINE, not of casing.
    return {k.lower(): v for k, v in raw.items()}

def main():
    os.makedirs(S, exist_ok=True)
    ver = sh("ffmpeg", "-version").stdout.splitlines()[0]
    rule("STEP 0 — the tool, named and versioned")
    print(f"  {ver}")
    print(f"  c2patool: ABSENT -> no JUMBF box is written. See the limit above.")

    # The credential we will try to carry: pass 143's own signed export.
    cred = open(os.path.join(OUT, "consent_0001.export.canonical"), "rb").read()
    cred_b64 = cred.hex()[:200]
    print(f"  credential to carry: {len(cred)} B (pass 143's signed export)")

    # ---------------------------------------------------------------- step 1
    rule("STEP 1 — make an asset and EMBED the credential in its metadata")
    # 🔴 v1 of this instrument wrote the tag into .mp4 with a bare -metadata and
    # measured LOST everywhere -- INCLUDING under `-c copy`, which is impossible if
    # the tag was ever there. The control caught the instrument, not the pipeline:
    # MP4 accepts only a restricted tag set, so v1 measured NOTHING on this limb.
    # v2 writes it two ways and ASSERTS presence before measuring survival.
    src = os.path.join(S, "asset_signed.mkv")
    r = sh("ffmpeg", "-y", "-v", "error", "-f", "lavfi",
           "-i", "testsrc=duration=2:size=320x240:rate=15",
           "-metadata", f"content_credential={cred_b64}",
           "-metadata", "c2pa_claim_generator=globant-kb-p143",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", src)
    if r.returncode != 0:
        print("  ffmpeg failed:", r.stderr[:400]); sys.exit(1)
    mp4 = os.path.join(S, "asset_signed_movflags.mp4")
    sh("ffmpeg", "-y", "-v", "error", "-f", "lavfi",
       "-i", "testsrc=duration=2:size=320x240:rate=15",
       "-metadata", f"content_credential={cred_b64}",
       "-movflags", "use_metadata_tags",
       "-c:v", "libx264", "-pix_fmt", "yuv420p", mp4)
    print(f"  mp4 + -movflags use_metadata_tags carries the tag: "
          f"{'YES' if 'content_credential' in tags(mp4) else 'NO'}")
    t0 = tags(src)
    h0, n0 = pixel_hash(src)
    print(f"  wrote {os.path.basename(src)}  ({os.path.getsize(src)} B)")
    print(f"  metadata keys present : {sorted(t0.keys())}")
    print(f"  credential in metadata: "
          f"{'YES' if 'content_credential' in t0 else 'NO'}")
    if "content_credential" not in t0:
        print("  🔴 ABORT: the tag is not present at STEP 1, so nothing below would")
        print("     measure survival. v1 of this script failed exactly here and")
        print("     reported LOST four times anyway.")
        sys.exit(2)
    print(f"  asset (pixel) hash    : {h0[:24]}…  over {n0} B of decoded frames")

    # ---------------------------------------------------------------- step 2
    rule("STEP 2 — the operations a normal post pipeline performs")
    cases = []

    # (a) re-encode, same size: the ordinary transcode
    dst = os.path.join(S, "asset_reencoded.mkv")
    sh("ffmpeg", "-y", "-v", "error", "-i", src, "-c:v", "libx264",
       "-crf", "28", "-pix_fmt", "yuv420p", dst)
    cases.append(("re-encode (libx264 crf 28)", dst))

    # (b) resize: the ordinary deliverable
    dst = os.path.join(S, "asset_resized.mkv")
    sh("ffmpeg", "-y", "-v", "error", "-i", src, "-vf", "scale=160:120",
       "-c:v", "libx264", "-pix_fmt", "yuv420p", dst)
    cases.append(("resize to 160x120", dst))

    # (c) stream copy / remux: the CONTROL -- bytes of the video stream unchanged
    dst = os.path.join(S, "asset_remuxed.mkv")
    sh("ffmpeg", "-y", "-v", "error", "-i", src, "-c", "copy", dst)
    cases.append(("remux, -c copy (CONTROL)", dst))

    # (d) explicit metadata strip: the adversarial case
    dst = os.path.join(S, "asset_stripped.mkv")
    sh("ffmpeg", "-y", "-v", "error", "-i", src, "-map_metadata", "-1",
       "-c", "copy", dst)
    cases.append(("remux + -map_metadata -1", dst))

    print(f"  {'operation':<32} {'cred?':<7} {'pixels?':<9} {'file bytes'}")
    print(f"  {'-'*32} {'-'*7} {'-'*9} {'-'*10}")
    results = []
    for label, path in cases:
        tt = tags(path)
        hh, nn = pixel_hash(path)
        cred_ok = "content_credential" in tt
        pix_ok = (hh == h0)
        results.append((label, cred_ok, pix_ok))
        print(f"  {label:<32} {'KEPT' if cred_ok else 'LOST':<7} "
              f"{'SAME' if pix_ok else 'CHANGED':<9} {os.path.getsize(path)}")

    # ---------------------------------------------------------------- verdict
    rule("VERDICT — 143-P4")
    reenc = [r for r in results if r[0].startswith("re-encode")][0]
    resize = [r for r in results if r[0].startswith("resize")][0]
    ctrl   = [r for r in results if "CONTROL" in r[0]][0]

    print(f"  A real C2PA credential is valid only if BOTH limbs hold:")
    print(f"  the manifest must be PRESENT and the asset hash must MATCH.\n")
    for label, cred_ok, pix_ok in results:
        valid = cred_ok and pix_ok
        print(f"  {label:<32} -> credential would be "
              f"{'VALID' if valid else 'INVALID'}"
              f"  ({'manifest kept' if cred_ok else 'manifest lost'}; "
              f"{'hash matches' if pix_ok else 'hash broken'})")

    print(f"\n  🔴 The decisive limb is the HASH, not the metadata.")
    print(f"     re-encode : metadata {'KEPT' if reenc[1] else 'LOST'}, "
          f"pixels {'SAME' if reenc[2] else 'CHANGED'}")
    print(f"     resize    : metadata {'KEPT' if resize[1] else 'LOST'}, "
          f"pixels {'SAME' if resize[2] else 'CHANGED'}")
    print(f"     CONTROL   : metadata {'KEPT' if ctrl[1] else 'LOST'}, "
          f"pixels {'SAME' if ctrl[2] else 'CHANGED'}")
    survived = reenc[1] and reenc[2]
    print(f"\n  143-P4 -> {'REFUTED' if survived else 'HIT'}: "
          f"the credential does {'' if survived else 'NOT '}survive a re-encode.")
    print(f"\n  🥇 And the control is what makes this a measurement rather than an")
    print(f"     assertion: `-c copy` keeps BOTH limbs, so the failure above is")
    print(f"     caused by RE-ENCODING and not by ffmpeg merely touching the file.")
    json.dump([{"operation": l, "credential_kept": c, "pixel_hash_same": p}
               for l, c, p in results],
              open(os.path.join(S, "survival_results.json"), "w"), indent=2)

if __name__ == "__main__":
    main()
