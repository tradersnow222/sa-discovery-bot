import json
from pathlib import Path
from xml.dom import minidom

ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "docs" / "diagrams" / "lifecycle.svg"
PAPER, INK, MUTED, ACCENT = "#f6f1e7", "#1c1a17", "#5c564c", "#0b5c58"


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


def test_palette_contrast_is_at_least_4_5():
    text = SVG.read_text(encoding="utf-8")
    for fg, bg in ((INK, PAPER), (MUTED, PAPER), (PAPER, ACCENT)):
        assert fg in text and bg in text
        assert contrast(fg, bg) >= 4.5, (fg, bg)


def test_diagram_shows_every_stage_id():
    schema = json.loads((ROOT / "discovery_template" / "account_record.schema.json").read_text(encoding="utf-8"))
    ids = [t.firstChild.data for t in minidom.parse(str(SVG)).getElementsByTagName("text") if t.getAttribute("class").startswith("m")]
    assert ids == schema["properties"]["stage"]["enum"]
