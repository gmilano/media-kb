#!/usr/bin/env python3
"""Measure the pass-145 headline directly: which Annex E keys survive which container.

The claim under test: `ffmpeg -metadata` — one of the four shapes pass 144 measured
in the wild — cannot carry the Annex E field in MP4 at all, and fails SILENTLY.
"""
import json, os, subprocess, tempfile
import aigc_reader as R

CN = "生成标识"
d = tempfile.mkdtemp(prefix="drop_")
src = os.path.join(d, "s.mp4")
subprocess.run(["ffmpeg","-y","-v","quiet","-f","lavfi","-i","testsrc=size=64x48:rate=5",
                "-t","1","-pix_fmt","yuv420p",src], check=True, timeout=120)
blob = json.dumps({"Label":"1","ContentProducer":"X"}, ensure_ascii=False)

rows = []
for ext in ("mp4","mkv","mov","webm"):
    out = os.path.join(d, "o."+ext)
    args = ["ffmpeg","-y","-v","quiet","-i",src,"-c","copy",
            "-metadata", CN+"=1", "-metadata","AIGC="+blob, "-metadata","comment="+blob]
    if ext == "webm":
        args = ["ffmpeg","-y","-v","quiet","-i",src,"-c:v","libvpx-vp9","-b:v","50k",
                "-metadata", CN+"=1", "-metadata","AIGC="+blob, "-metadata","comment="+blob]
    rc = subprocess.run(args+[out], capture_output=True, timeout=300).returncode
    if not os.path.exists(out):
        rows.append({"container":ext,"ffmpeg_rc":rc,"error":"not produced"}); continue
    pr = subprocess.run(["ffprobe","-v","quiet","-print_format","json","-show_format",out],
                        capture_output=True, text=True, timeout=60)
    tags = (json.loads(pr.stdout or "{}").get("format",{}) or {}).get("tags",{}) or {}
    raw = open(out,"rb").read()
    rows.append({
        "container": ext,
        "ffmpeg_rc": rc,                                   # 0 == "success"
        "cn_key_survives_tags": CN in tags or any(k.split(":")[-1]==CN for k in tags),
        "aigc_key_survives_tags": any(k.split(":")[-1].lower()=="aigc" for k in tags),
        "comment_key_survives_tags": any(k.split(":")[-1].lower()=="comment" for k in tags),
        "cn_key_in_container_BYTES": raw.count(CN.encode()),
        "reader_finds_field": R.read(out)["present"],
        "tag_keys": sorted(k.split(":")[-1] for k in tags),
    })

print(json.dumps(rows, ensure_ascii=False, indent=2))
print("\n--- VERDICT ---")
for r in rows:
    if "error" in r: print(f"{r['container']}: not produced"); continue
    print(f"{r['container']:5s} rc={r['ffmpeg_rc']} cn_tag={str(r['cn_key_survives_tags']):5s} "
          f"aigc_tag={str(r['aigc_key_survives_tags']):5s} cn_bytes={r['cn_key_in_container_BYTES']} "
          f"reader={r['reader_finds_field']}")
