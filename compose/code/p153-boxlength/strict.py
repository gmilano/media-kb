#!/usr/bin/env python3
"""A STRICT ISOBMFF oracle, because ffprobe is not one.

Pass 153 control: a naive payload substitution that corrects NO ancestor size
field produced a file that `ffprobe` accepted at exit 0 with the correct
duration.  That is the pass-152 shape repeating (four of five transcodes
destroyed the label at exit 0), so the verdict is not taken from ffprobe.

Two checks a lenient demuxer does not make:
  1. TILING -- a container box's children must exactly fill its payload.
  2. SAMPLE OFFSETS -- stco/co64 hold ABSOLUTE file offsets into mdat.  If a
     box before mdat changes size, every one of those offsets is now wrong,
     and no size-field fixup corrects them.
"""
import struct, sys, os, json, hashlib, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armc

def tiling_errors(buf):
    errs = []
    def walk(start, end, path):
        off = start
        while off + 8 <= end:
            (size,) = struct.unpack(">I", buf[off:off+4])
            typ = buf[off+4:off+8]; hdr = 8
            if size == 1:
                (size,) = struct.unpack(">Q", buf[off+8:off+16]); hdr = 16
            elif size == 0:
                size = end - off
            if size < hdr:
                errs.append({"path": "/".join(path), "at": off,
                             "problem": f"size {size} < header {hdr}"}); return
            if off + size > end:
                errs.append({"path": "/".join(path + [typ.decode('latin1')]),
                             "at": off, "declared_size": size,
                             "problem": f"box ends at {off+size}, parent payload ends at {end} "
                                        f"-- OVERRUNS parent by {off+size-end}"})
                return
            if typ in armc.CONTAINER_BOXES:
                inner = off + hdr + (4 if typ == b"meta" else 0)
                walk(inner, off + size, path + [typ.decode('latin1')])
            off += size
        if off != end:
            errs.append({"path": "/".join(path) or "<file>", "problem":
                         f"children end at {off} but payload ends at {end} "
                         f"-- {end-off} byte GAP (children do not tile parent)"})
    walk(0, len(buf), [])
    return errs

def stco_offsets(buf):
    """Return [(box_offset, type, [absolute chunk offsets])]."""
    out = []
    for off, size, typ, hdr, poff, path in armc.iso_walk(buf):
        if typ in (b"stco", b"co64"):
            n = struct.unpack(">I", buf[poff+4:poff+8])[0]
            w = 4 if typ == b"stco" else 8
            f = ">I" if typ == b"stco" else ">Q"
            vals = [struct.unpack(f, buf[poff+8+i*w:poff+8+(i+1)*w])[0]
                    for i in range(n)]
            out.append((off, typ.decode(), vals))
    return out

def mdat_span(buf):
    for off, size, typ, hdr, poff, path in armc.iso_walk(buf):
        if typ == b"mdat":
            return poff, off + size
    return None

def decoded_hash(path):
    """Decode to raw frames and hash -- the only oracle that proves the MEDIA
    survived, as opposed to the HEADER parsing."""
    r = subprocess.run(["ffmpeg","-v","error","-i",path,"-f","rawvideo",
                        "-pix_fmt","rgb24","-"], capture_output=True)
    return {"exit": r.returncode, "bytes": len(r.stdout),
            "sha256": hashlib.sha256(r.stdout).hexdigest()[:16],
            "stderr": r.stderr.decode()[:200]}

if __name__ == "__main__":
    C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus")
    report = {}
    for name in ["base.mp4", "mp4_labelled.mp4", "mp4_merged.mp4", "mp4_naive.mp4"]:
        p = os.path.join(C, name)
        if not os.path.exists(p): continue
        buf = open(p, "rb").read()
        te = tiling_errors(buf)
        st = stco_offsets(buf)
        md = mdat_span(buf)
        first_chunks = st[0][2][:3] if st else []
        in_range = all(md[0] <= v < md[1] for v in st[0][2]) if (st and md) else None
        report[name] = {
            "bytes": len(buf),
            "tiling_errors": te,
            "tiling_clean": not te,
            "mdat_payload_span": md,
            "stco_boxes": [(s[0], s[1], len(s[2])) for s in st],
            "first_chunk_offsets": first_chunks,
            "all_chunk_offsets_inside_mdat": in_range,
            "decoded": decoded_hash(p),
        }
    print(json.dumps(report, indent=2, default=str))
