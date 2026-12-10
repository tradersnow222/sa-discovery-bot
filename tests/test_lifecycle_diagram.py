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


HEX = re.compile(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b")


def normalize(color):
    color = color.lstrip("#").lower()
    return "#" + ("".join(c * 2 for c in color) if len(color) == 3 else color)


def fill_in(style):
    match = re.search(r"fill:\s*(#[0-9a-fA-F]{3,6})\b", style or "")
    return normalize(match.group(1)) if match else None


def css_fills(doc):
    css = doc.getElementsByTagName("style")[0].firstChild.data
    fills = {}
    for selector, body in re.findall(r"([^{}]+)\{([^}]*)\}", css):
        color = fill_in(body)
        if color:
            fills[selector.strip()] = color
    return fills


def own_fill(node, fills):
    attribute = node.getAttribute("fill")
    for candidate in (fill_in(node.getAttribute("style")), normalize(attribute) if HEX.fullmatch(attribute) else None):
        if candidate:
            return candidate
    for name in reversed(node.getAttribute("class").split()):
        if f".{name}" in fills:
            return fills[f".{name}"]
    return None


def text_fill(node, fills):
    while node is not None and node.nodeType == node.ELEMENT_NODE:
        color = own_fill(node, fills)
        if color:
            return color
        node = node.parentNode if node.tagName == "tspan" else None
    return fills["text"]


def rect_color(rect):
    return own_fill(rect, {})


def area(rect):
    return float(rect.getAttribute("width")) * float(rect.getAttribute("height"))


def position(node):
    while node.tagName == "tspan" and not (node.getAttribute("x") and node.getAttribute("y")):
        node = node.parentNode
    return float(node.getAttribute("x")), float(node.getAttribute("y"))


def background_of(node, rects):
    x, y = position(node)
    filled = [r for r in rects if rect_color(r)]
    page = rect_color(max(filled, key=area))
    containing = [
        r for r in filled
        if float(r.getAttribute("x") or 0) <= x <= float(r.getAttribute("x") or 0) + float(r.getAttribute("width"))
        and float(r.getAttribute("y") or 0) <= y <= float(r.getAttribute("y") or 0) + float(r.getAttribute("height"))
    ]
    return rect_color(min(containing, key=area)) if containing else page


def text_nodes(doc):
    return [n for tag in ("text", "tspan") for n in doc.getElementsByTagName(tag) if n.firstChild is not None and n.firstChild.nodeType == n.TEXT_NODE]


def low_contrast(doc):
    fills, rects = css_fills(doc), doc.getElementsByTagName("rect")
    return [
        (n.firstChild.data, text_fill(n, fills), background_of(n, rects))
        for n in text_nodes(doc)
        if contrast(text_fill(n, fills), background_of(n, rects)) < 4.5
    ]


def test_every_text_element_has_contrast_of_at_least_4_5_on_its_background():
    doc = minidom.parse(str(SVG))
    assert len(text_nodes(doc)) >= 12
    assert low_contrast(doc) == []


def scratch(svg_body):
    return minidom.parseString(
        '<svg><style>text{fill:#1c1a17}.l{fill:#bbb}</style>'
        '<rect x="0" y="0" width="200" height="100" fill="#f6f1e7"/>' + svg_body + "</svg>"
    )


def test_low_contrast_is_caught_for_class_attribute_tspan_and_short_hex_fills():
    assert low_contrast(scratch('<text class="l" x="10" y="20">pale</text>')) == [("pale", "#bbbbbb", "#f6f1e7")]
    assert low_contrast(scratch('<text fill="#ccc" x="10" y="20">attr</text>')) == [("attr", "#cccccc", "#f6f1e7")]
    assert low_contrast(scratch('<text x="10" y="20"><tspan fill="#ddd">span</tspan></text>')) == [("span", "#dddddd", "#f6f1e7")]
    assert low_contrast(scratch('<text x="10" y="20">fine</text>')) == []


def test_page_background_is_the_largest_rect_not_the_first_and_inner_boxes_win():
    doc = minidom.parseString(
        "<svg><style>text{fill:#1c1a17}</style>"
        '<rect x="5" y="5" width="20" height="20" fill="#0b5c58"/>'
        '<rect x="0" y="0" width="200" height="100" fill="#f6f1e7"/>'
        '<text x="10" y="10">on the box</text><text x="100" y="50">on the page</text></svg>'
    )
    assert low_contrast(doc) == [("on the box", "#1c1a17", "#0b5c58")]


def test_diagram_shows_every_stage_id():
    schema = json.loads((ROOT / "discovery_template" / "account_record.schema.json").read_text(encoding="utf-8"))
    ids = [t.firstChild.data for t in minidom.parse(str(SVG)).getElementsByTagName("text") if t.getAttribute("class").startswith("m")]
    assert ids == schema["properties"]["stage"]["enum"]
