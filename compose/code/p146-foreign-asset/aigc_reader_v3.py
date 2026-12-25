"""p146 — Annex E / AIGC conformance reader, v3.

Supersedes compose/code/p145-annexe-reader/aigc_reader.py, which was measured this
pass against output it did not write and failed three ways:

  D1  The `comment` tag value was parsed ONLY as JSON or as XMP. The one
      widely-adopted real implementation (xixihhhh/clipforge, 1,761*) writes a
      SEMICOLON-DELIMITED key=value string. Genuine compliant output read as ABSENT.
  D2  CN_KEYS mapped a Chinese vocabulary no implementation uses
      (生成标识/内容生成者/生成编号). clipforge's real keys — 内容 / 服务提供者 /
      内容制作编号 — were absent from the map.
  D3  Key comparison was case-sensitive. The Matroska family (mkv, webm) UPPERCASES
      tag names, so `Label` returns as `LABEL` and every Matroska asset read ABSENT.

v3 fixes all three and adds the container verdict the matrix measured: MPEG-TS
carries NO format tags at all, so on .ts the correct answer is NOT_CARRIABLE
rather than ABSENT. Reporting "absent" for a container that cannot carry the
field is a false accusation of non-compliance.
"""
import json, os, subprocess, sys

# v3 fixes the CONTAINER-TAG path. It must not regress the other three readers
# pass 145 shipped (PNG iTXt, JPEG APP1, ISO-BMFF top-level box), so they are
# retained by delegation rather than reimplemented. If the v1 module is not
# importable the reader says so in `delegated` instead of silently narrowing.
_V1_DIR = os.environ.get("AIGC_V1_DIR", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "p145-annexe-reader"))
try:
    sys.path.insert(0, os.path.abspath(_V1_DIR))
    import aigc_reader as _v1
except Exception:
    _v1 = None

KEYS = ["Label", "ContentProducer", "ProduceID", "ReservedCode1",
        "ContentPropagator", "PropagateID", "ReservedCode2"]
NS = "http://www.tc260.org.cn/ns/AIGC/1.0/"

# D2: the vocabulary that is ACTUALLY written in the wild, read out of
# clipforge's src/lib/compliance-metadata.ts, plus the pass-145 guesses kept
# as aliases so no previously-readable asset regresses.
CN_KEYS = {
    "内容": "Label", "服务提供者": "ContentProducer", "内容制作编号": "ProduceID",
    "生成标识": "Label", "内容生成者": "ContentProducer", "生成编号": "ProduceID",
    "内容传播者": "ContentPropagator", "传播编号": "PropagateID",
}
# Containers whose muxer carries no format-level tag vocabulary at all.
NOT_CARRIABLE = {"mpegts", "mpeg", "ts"}
_CANON = {k.lower(): k for k in KEYS}


def _canon(key):
    """D3: match a key irrespective of the case the container chose."""
    return _CANON.get(key.strip().lower())


def parse_delimited(value):
    """D1: parse `AIGC=1; 内容=AI生成合成; 服务提供者=X; 内容制作编号=Y`.

    Accepts ';' or ',' separators and both ASCII and full-width '='.
    Returns only keys that map into the seven, plus the bare AIGC=1 assertion.
    """
    out = {}
    if not isinstance(value, str) or "=" not in value:
        return out
    for part in value.replace("；", ";").replace("，", ",").split(";"):
        for piece in part.split(","):
            if "=" not in piece and "＝" not in piece:
                continue
            k, _, v = piece.replace("＝", "=").partition("=")
            k, v = k.strip(), v.strip()
            if not k:
                continue
            ck = _canon(k)
            if ck:
                out[ck] = v
            elif k in CN_KEYS:
                out[CN_KEYS[k]] = v
            elif k.lower() == "aigc" and v in ("1", "true", "yes"):
                out.setdefault("Label", v if v == "1" else "1")
    return out


def _probe_format(path):
    try:
        p = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json",
                            "-show_format", path], capture_output=True,
                           text=True, timeout=60)
        fmt = (json.loads(p.stdout or "{}").get("format", {}) or {})
        return fmt, (fmt.get("tags", {}) or {})
    except Exception:
        return {}, {}


def read_container_tags(path):
    """Format-level tags, case-insensitively, in every shape seen in the wild."""
    fmt, tags = _probe_format(path)
    out = {}
    for k, v in tags.items():
        kk = k.split(":")[-1]
        ck = _canon(kk)
        if ck:
            out[ck] = v
            continue
        if kk in CN_KEYS:
            out[CN_KEYS[kk]] = v
            continue
        if kk.lower() in ("aigc", "tc260", "comment", "description", "copyright"):
            try:
                j = json.loads(v)
                if isinstance(j, dict):
                    if set(j.keys()) == {"AIGC"} and isinstance(j["AIGC"], dict):
                        j = j["AIGC"]
                        out["_double_wrapped"] = True
                    for k2, v2 in j.items():
                        c2 = _canon(k2)
                        if c2:
                            out[c2] = v2
                    continue
            except (json.JSONDecodeError, TypeError):
                pass
            out.update(parse_delimited(v))      # D1
    return out, (fmt.get("format_name") or "")


def read(path):
    found, where = {}, []

    # (A-C) delegated to the pass-145 readers, with v3's case canonicalisation
    # applied to whatever they return (D3 reached those readers too).
    delegated = []
    if _v1 is not None:
        for name in ("read_png", "read_jpeg", "read_isobmff"):
            fn = getattr(_v1, name, None)
            if fn is None:
                continue
            try:
                got = fn(path) or {}
            except Exception as e:
                delegated.append(f"{name}:ERROR:{type(e).__name__}")
                continue
            norm = {}
            for k, v in got.items():
                ck = _canon(k)
                norm[ck or k] = v
            if {k for k in norm if k in KEYS}:
                where.append(name)
                for k, v in norm.items():
                    found.setdefault(k, v)

    # (D) the corrected container-tag reader
    tagged, fmtname = read_container_tags(path)
    if {k for k in tagged if k in KEYS}:
        where.append("container_tags")
        found.update(tagged)
    carriable = not any(n in NOT_CARRIABLE for n in fmtname.split(","))
    present = {k for k in found if k in KEYS}
    verdict = "PRESENT" if present else ("NOT_CARRIABLE" if not carriable else "ABSENT")
    return {
        "path": path,
        "verdict": verdict,
        "present": bool(present),
        "container_format": fmtname,
        "field_carriable_by_container": carriable,
        "containers": where,
        "delegated_errors": delegated,
        "v1_available": _v1 is not None,
        "fields": {k: found[k] for k in KEYS if k in found},
        "label": found.get("Label"),
        "label_in_domain": found.get("Label") in ("1", "2", "3") if "Label" in found else None,
        "mandatory_three": sorted(present & {"Label", "ContentProducer", "ProduceID"}),
        "complete_seven": sorted(present) == sorted(KEYS),
        "double_wrapped": bool(found.get("_double_wrapped")),
        "missing": [k for k in KEYS if k not in present],
    }


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(read(p), ensure_ascii=False, indent=2))
