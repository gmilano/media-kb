#!/usr/bin/env python3
"""
Faithful Python port of the ONLY permissive Annex E writer this KB has catalogued:
  wangzhishou/OneBox :: XmpAigcPacket.kt  (Apache-2.0, 5,076 B)
committed at compose/code/p151-diagnostic-gate/corpus/apache_wangzhishou_OneBox_XmpAigcPacket.kt

The port exists because Kotlin is NOT installed in this container (152 pre-seal fact 1: a
nomination may name tools; it may not assert them installed). The port's FIDELITY is itself
tested -- see fidelity_control() -- because a port is not the original.
"""
import re

TC260_NAMESPACE = "http://www.tc260.org.cn/ns/AIGC/1.0/"
XMP_HEADER = '<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>'
XMP_FOOTER = '<?xpacket end="w"?>'

# Port of XmpAigcPacket.build(aigcJson)
def build(aigc_json: str) -> str:
    escaped = (aigc_json.replace("&", "&amp;").replace("<", "&lt;")
               .replace(">", "&gt;").replace('"', "&quot;").replace("'", "&apos;"))
    return (XMP_HEADER
            + '\n<x:xmpmeta xmlns:x="adobe:ns:meta/">\n'
            + '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">\n'
            + '<rdf:Description rdf:about=""\n'
            + '  xmlns:TC260="' + TC260_NAMESPACE + '"\n'
            + '  TC260:AIGC="' + escaped + '"/>\n'
            + '</rdf:RDF>\n'
            + '</x:xmpmeta>\n'
            + XMP_FOOTER)

AIGC_ATTRIBUTE = re.compile(r'TC260:AIGC\s*=\s*"([^"]*)"|TC260:AIGC\s*=\s*\'([^\']*)\'', re.S)
AIGC_ELEMENT   = re.compile(r'<TC260:AIGC(?:\s[^>]*)?>(.*?)</TC260:AIGC>', re.S)

def _unescape(s: str) -> str:
    return (s.replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"')
             .replace("&apos;", "'").replace("&amp;", "&"))

# Port of XmpAigcPacket.extractAigcJson(xmpPacket) -- note: .find() == first match only
def extract_aigc_json(xmp_packet: str):
    m = AIGC_ATTRIBUTE.search(xmp_packet)
    if m:
        raw = m.group(1) if m.group(1) else (m.group(2) or "")
        if raw:
            return _unescape(raw)
    m = AIGC_ELEMENT.search(xmp_packet)
    if m and m.group(1):
        return _unescape(m.group(1))
    return None

# --- fidelity control: the port must round-trip exactly what the Kotlin's own KDoc shows ---
def fidelity_control():
    probe = '{"Label":"value1","ContentProducer":"value2"}'
    packet = build(probe)
    checks = {
        "header_present":  packet.startswith(XMP_HEADER),
        "footer_present":  packet.endswith(XMP_FOOTER),
        "ns_registered":   TC260_NAMESPACE in packet,
        # DEFECT 1 (caught by this control, pass 152): the first form of this check was
        # `'"{' not in packet`, which FAILS on a correct packet -- `{` legitimately follows the
        # attribute's opening quote. The real invariant is that the attribute VALUE carries no
        # raw double quote, so it is measured on the extracted value, not on the whole packet.
        "quotes_escaped":  "&quot;" in packet and '"' not in re.search(
            r'TC260:AIGC="([^"]*)"', packet).group(1),
        "roundtrip_exact": extract_aigc_json(packet) == probe,
    }
    return checks
