#!/usr/bin/env python3
"""p147: insert / detect a C2PA 'uuid' box in an ISO-BMFF file.
C2PA box UUID for ISO-BMFF: d8fec3d6-1b0e-483c-9297-5828877ec481 (C2PA spec, 'uuid' box).
Payload layout used here mirrors the mp4ff fixture: 4-byte prefix + box_purpose string."""
import struct, sys, uuid as U

C2PA_UUID = U.UUID("d8fec3d6-1b0e-483c-9297-5828877ec481").bytes

def topboxes(d):
    i = 0; out = []
    while i + 8 <= len(d):
        sz = struct.unpack('>I', d[i:i+4])[0]
        t = d[i+4:i+8].decode('latin1')
        hdr = 8
        if sz == 1:
            sz = struct.unpack('>Q', d[i+8:i+16])[0]; hdr = 16
        elif sz == 0:
            sz = len(d) - i
        if sz < hdr: break
        out.append((t, i, sz)); i += sz
    return out

def make_c2pa_box(purpose=b"manifest"):
    payload = b"\x00\x00\x00\x00" + purpose + b"\x00"
    body = C2PA_UUID + payload
    return struct.pack('>I', 8 + len(body)) + b'uuid' + body

def insert(src, dst, purpose=b"manifest"):
    d = open(src, 'rb').read()
    bx = topboxes(d)
    ftyp = next(((t, o, s) for t, o, s in bx if t == 'ftyp'), None)
    if not ftyp: sys.exit("no ftyp")
    cut = ftyp[1] + ftyp[2]
    box = make_c2pa_box(purpose)
    open(dst, 'wb').write(d[:cut] + box + d[cut:])
    return len(box)

def detect(path):
    try:
        d = open(path, 'rb').read()
    except OSError as e:
        return None
    n = 0
    for t, o, s in topboxes(d):
        if t == 'uuid' and d[o+8:o+24] == C2PA_UUID:
            n += 1
    raw = d.count(C2PA_UUID)
    return n, raw, [t for t, _, _ in topboxes(d)]

if __name__ == '__main__':
    if sys.argv[1] == 'insert':
        print("inserted bytes:", insert(sys.argv[2], sys.argv[3],
              (sys.argv[4].encode() if len(sys.argv) > 4 else b"manifest")))
    else:
        for p in sys.argv[2:]:
            r = detect(p)
            if r is None:
                print(f"{p}: MISSING")
            else:
                n, raw, tops = r
                print(f"{p}: top-level C2PA uuid boxes={n}  raw UUID occurrences anywhere={raw}  top={tops[:9]}")
