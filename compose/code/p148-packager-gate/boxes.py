import io, struct, sys

C2PA_UUID = bytes([0xd8,0xfe,0xc3,0xd6,0x1b,0x0e,0x48,0x3c,0x92,0x97,0x58,0x28,0x87,0x7e,0xc4,0x81])

def walk(data):
    off, out = 0, []
    while off + 8 <= len(data):
        size = struct.unpack(">I", data[off:off+4])[0]
        typ = data[off+4:off+8]
        hdr = 8
        if size == 1:
            size = struct.unpack(">Q", data[off+8:off+16])[0]; hdr = 16
        elif size == 0:
            size = len(data) - off
        if size < hdr: break
        out.append((off, size, typ.decode("latin1"), hdr))
        off += size
    return out

def cmd_list(path):
    d = io.open(path, "rb").read()
    for off, size, typ, hdr in walk(d):
        extra = ""
        if typ == "uuid":
            ext = d[off+hdr:off+hdr+16]
            extra = " C2PA!" if ext == C2PA_UUID else " uuid=" + ext.hex()[:16]
        print("  %-6s off=%-8d size=%-8d%s" % (typ, off, size, extra))

def cmd_extract(path, out):
    d = io.open(path, "rb").read()
    for off, size, typ, hdr in walk(d):
        if typ == "uuid" and d[off+hdr:off+hdr+16] == C2PA_UUID:
            io.open(out, "wb").write(d[off:off+size])
            print("EXTRACTED %d bytes (whole box, header included) -> %s" % (size, out)); return
    print("NO C2PA BOX FOUND"); sys.exit(2)

def cmd_insert(path, boxfile, out):
    """Insert the box verbatim right after ftyp - what the patched packager does."""
    d = io.open(path, "rb").read()
    box = io.open(boxfile, "rb").read()
    bx = walk(d)
    ins = bx[0][1] if bx and bx[0][2] == "ftyp" else 0
    io.open(out, "wb").write(d[:ins] + box + d[ins:])
    print("INSERTED %d bytes at offset %d -> %s" % (len(box), ins, out))

if __name__ == "__main__":
    {"list": cmd_list, "extract": cmd_extract, "insert": cmd_insert}[sys.argv[1]](*sys.argv[2:])
