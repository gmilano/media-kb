#!/usr/bin/env python3
"""Nomination 2 / 153-P2: the NY Gen. Bus. Law Sec. 1512 procurement matrix.

Sec. 1512 bars a platform from degrading provenance data "in whole or in part"
and, unlike California AB 853, provides NO technical-feasibility defence.  So
for a platform the question is not "can this be preserved" but "does our
pipeline preserve it".  This measures the permissive image pipelines a platform
actually runs, on a RESIZE -- the single most common platform transform.

Each pipeline is run twice: default, and with metadata preservation EXPLICITLY
requested by whatever means the tool offers.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armc

C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus")
P = lambda n: os.path.join(C, n)
LBL = armc.annex_e_label(gen_id="produce-0001", prop_svc="globant-cdn",
                         prop_id="propagate-0002")

# Build labelled sources with this pass's own arm C writer.
png_src, _ = armc.png_write_label_inplace(open(P("base.png"),"rb").read(), LBL)
open(P("s1512_src.png"),"wb").write(png_src)
jpg_src, _ = armc.jpeg_write_label_inplace(open(P("base.jpg"),"rb").read(), LBL)
open(P("s1512_src.jpg"),"wb").write(jpg_src)

def png_label_present(fn):
    try: b = open(fn,"rb").read()
    except Exception: return False
    if b[:8] != armc.PNG_SIG: return False
    try: return armc.png_read_label(b) is not None
    except Exception: return False

def jpg_label_present(fn):
    try: b = open(fn,"rb").read()
    except Exception: return False
    if b[:2] != b"\xff\xd8": return False
    try: return armc.jpeg_read_label(b) is not None
    except Exception: return False

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, shell=isinstance(cmd,str))
    return r.returncode, (r.stderr or "").strip()[:140]

rows = []

def case(pipeline, container, preserve_requested, how, fn, runner):
    src = P(f"s1512_src.{container}")
    out = P(fn)
    if os.path.exists(out): os.remove(out)
    code, err = runner(src, out)
    present = (png_label_present if container=="png" else jpg_label_present)(out)
    rows.append({
        "pipeline": pipeline, "container": container,
        "preservation_requested": preserve_requested, "how": how,
        "exit_code": code, "stderr_empty": err == "",
        "label_survived": present,
        "DESTROYED_SILENTLY": (not present) and code == 0 and err == "",
        "stderr": err,
    })

# 1. Pillow -------------------------------------------------------------
def pillow(preserve, container):
    def r(src, out):
        code = f'''
from PIL import Image
im = Image.open({src!r})
im2 = im.resize((160,120))
'''
        if preserve and container == "png":
            code += f'''
info = im.info.copy()
from PIL import PngImagePlugin
meta = PngImagePlugin.PngInfo()
for k,v in info.items():
    if isinstance(v,str): meta.add_itxt(k, v)
im2.save({out!r}, pnginfo=meta)
'''
        elif preserve:
            code += f'im2.save({out!r}, exif=im.info.get("exif", b""))\n'
        else:
            code += f'im2.save({out!r})\n'
        return run([sys.executable, "-I", "-c", code])
    return r

case("Pillow 13.0.0 resize+save", "png", False, "default", "o_pil.png", pillow(False,"png"))
case("Pillow 13.0.0 resize+save", "png", True, "PngInfo re-attach from im.info", "o_pil_keep.png", pillow(True,"png"))
case("Pillow 13.0.0 resize+save", "jpg", False, "default", "o_pil.jpg", pillow(False,"jpg"))
case("Pillow 13.0.0 resize+save", "jpg", True, "exif= from im.info", "o_pil_keep.jpg", pillow(True,"jpg"))

# 2. ImageMagick --------------------------------------------------------
def im_conv(extra):
    def r(src, out): return run(["convert", src, "-resize", "160x120"] + extra + [out])
    return r
case("ImageMagick convert -resize", "png", False, "default", "o_im.png", im_conv([]))
case("ImageMagick convert -resize", "png", True, "+profile '!text,*' (keep text)", "o_im_keep.png",
     im_conv(["-define","png:include-chunk=all"]))
case("ImageMagick convert -resize", "jpg", False, "default", "o_im.jpg", im_conv([]))
case("ImageMagick convert -resize", "jpg", True, "-profile preserve via -define", "o_im_keep.jpg",
     im_conv(["-define","jpeg:preserve-settings"]))

# 3. ffmpeg -------------------------------------------------------------
def ff(extra):
    def r(src, out): return run(["ffmpeg","-v","error","-y","-i",src,"-vf","scale=160:120"]+extra+[out])
    return r
case("ffmpeg scale", "png", False, "default", "o_ff.png", ff([]))
case("ffmpeg scale", "png", True, "-map_metadata 0", "o_ff_keep.png", ff(["-map_metadata","0"]))
case("ffmpeg scale", "jpg", False, "default", "o_ff.jpg", ff([]))
case("ffmpeg scale", "jpg", True, "-map_metadata 0", "o_ff_keep.jpg", ff(["-map_metadata","0"]))

# 4. sharp (libvips, Node) ------------------------------------------------
have_sharp = subprocess.run([ "node","-e","require('sharp')"],
                            capture_output=True).returncode == 0
if have_sharp:
    def sharp(preserve):
        def r(src, out):
            js = f"const s=require('sharp');s({src!r}).resize(160,120)" + \
                 (".withMetadata()" if preserve else "") + f".toFile({out!r}).then(()=>{{}},e=>{{console.error(e.message);process.exit(1)}})"
            return run(["node","-e",js])
        return r
    case("sharp (libvips)", "png", False, "default", "o_sharp.png", sharp(False))
    case("sharp (libvips)", "png", True, ".withMetadata()", "o_sharp_keep.png", sharp(True))
else:
    rows.append({"pipeline":"sharp (libvips)","container":"-","preservation_requested":None,
                 "how":"NOT PROBED -- module absent in this container",
                 "exit_code":None,"label_survived":None,"DESTROYED_SILENTLY":None,
                 "stderr":"require('sharp') failed: not installed"})

d = sum(1 for r in rows if r["DESTROYED_SILENTLY"])
destroyed_any = {r["pipeline"] for r in rows if r["label_survived"] is False}
destroyed_despite = {r["pipeline"] for r in rows
                     if r["preservation_requested"] and r["label_survived"] is False}
print(json.dumps({
    "rows": rows,
    "SUMMARY": {
        "distinct_pipelines_that_destroy_on_resize": sorted(destroyed_any),
        "count_destroying": len(destroyed_any),
        "destroy_even_with_preservation_requested": sorted(destroyed_despite),
        "count_destroying_despite_request": len(destroyed_despite),
        "silent_destructions_exit0_no_stderr": d,
        "total_cases": len(rows),
    }}, indent=2))
