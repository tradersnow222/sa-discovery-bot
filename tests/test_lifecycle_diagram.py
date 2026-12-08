import json
import re
from pathlib import Path
from xml.dom import minidom

ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "docs" / "diagrams" / "lifecycle.svg"


def luminance(hex_color):
    channels = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def test_diagram_parses_with_title_and_desc():
    doc = minidom.parse(str(SVG))
    assert doc.getElementsByTagName("title")[0].firstChild.data.strip()
    assert doc.getElementsByTagName("desc")[0].firstChild.data.strip()


def css_fills(doc):
    css = doc.getElementsByTagName("style")[0].firstChild.data
    fills = {}
    for selector, body in re.findall(r"([^{}]+)\{([^}]*)\}", css):
        match = re.search(r"fill:\s*(#[0-9a-fA-F]{6})", body)
        if match:
            fills[selector.strip()] = match.group(1)
    return fills


def text_fill(node, fills):
    inline = re.search(r"fill:\s*(#[0-9a-fA-F]{6})", node.getAttribute("style"))
    if inline:
        return inline.group(1)
    for name in reversed(node.getAttribute("class").split()):
        if f".{name}" in fills:
            return fills[f".{name}"]
    return fills["text"]


def background_of(node, rects, page):
    x, y = float(node.getAttribute("x")), float(node.getAttribute("y"))
    for rect in rects:
        left, top = float(rect.getAttribute("x") or 0), float(rect.getAttribute("y") or 0)
        width, height = float(rect.getAttribute("width")), float(rect.getAttribute("height"))
        if rect.getAttribute("fill") not in ("none", page) and left <= x <= left + width and top <= y <= top + height:
            return rect.getAttribute("fill")
    return page


def test_every_text_element_has_contrast_of_at_least_4_5_on_its_background():
    doc = minidom.parse(str(SVG))
    fills = css_fills(doc)
    rects = doc.getElementsByTagName("rect")
    page = rects[0].getAttribute("fill")
    texts = doc.getElementsByTagName("text")
    assert len(texts) >= 12
    for node in texts:
        fg, bg = text_fill(node, fills), background_of(node, rects, page)
        assert contrast(fg, bg) >= 4.5, (node.firstChild.data, fg, bg)


def test_contrast_check_catches_a_low_contrast_label():
    doc = minidom.parseString(
        '<svg><style>text{fill:#1c1a17}.l{fill:#bbbbbb}</style>'
        '<rect x="0" y="0" width="100" height="50" fill="#f6f1e7"/>'
        '<text class="l" x="10" y="20">pale</text></svg>'
    )
    fg = text_fill(doc.getElementsByTagName("text")[0], css_fills(doc))
    assert contrast(fg, "#f6f1e7") < 4.5


def test_diagram_shows_every_stage_id():
    schema = json.loads((ROOT / "discovery_template" / "account_record.schema.json").read_text(encoding="utf-8"))
    ids = [t.firstChild.data for t in minidom.parse(str(SVG)).getElementsByTagName("text") if t.getAttribute("class").startswith("m")]
    assert ids == schema["properties"]["stage"]["enum"]
