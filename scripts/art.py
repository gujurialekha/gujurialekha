"""Draw every image in the README. Edit here and run `python scripts/art.py`; don't edit the SVGs by hand.

Headlines are outlines from glyphs.json, because GitHub blocks web fonts inside images. Small text uses system fonts.
On a 375 px phone the column is 293 px wide, so the narrow hero needs text of 25 units or more, and cards 17 or more.
"""
import json
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT = "'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"
LOGOS = json.loads(Path(__file__).with_name("logos.json").read_text(encoding="utf-8"))["logos"]
DISPLAY = json.loads(Path(__file__).with_name("glyphs.json").read_text(encoding="utf-8"))

THEMES = {
    "dark": dict(bg="#070B14", bg2="#0F1E38", panel="#0D1729", border="#24324A", text="#F8FAFC", muted="#A9B6CA",
                 line="#4A5D7C", shape="#1B2A44", blue="#3B82F6", amber="#D97706", fill="#2563EB"),
    "light": dict(bg="#FFFFFF", bg2="#DCE9FC", panel="#EDF3FC", border="#CBD7E8", text="#0B1220", muted="#475569",
                  line="#8496B0", shape="#FFFFFF", blue="#2563EB", amber="#B45309", fill="#2563EB"),
}

# StockWise, product FOODS_3_587: units sold in the last 30 weeks, then the saved forecast of 26 Oct 2026
# (low, forecast, high of the 80% band).
SALES = [129, 194, 184, 160, 145, 159, 163, 151, 141, 186, 140, 192, 177, 173, 156,
         194, 237, 162, 196, 152, 267, 268, 175, 170, 176, 122, 119, 139, 136, 245]
FORECAST = [(146, 196, 233), (159, 217, 258), (165, 224, 264), (147, 207, 245)]

# Everything here is hidden or at rest unless the reader allows motion. Loops share one 6-second cycle.
MOTION = """<style>@media (prefers-reduced-motion:no-preference){
.draw{stroke-dasharray:1;animation:draw 1.4s ease-out}
.show{animation:show .6s 1.2s ease-out backwards}
.flow{animation:flow 6s linear infinite}
.ping,.lock,.blink{transform-box:fill-box;transform-origin:center}
.ping{animation:ping 6s ease-out infinite}
.lock{animation:lock 6s ease-out infinite}
.blink{animation:blink 6s infinite}
.fill{transform-box:fill-box;transform-origin:left;animation:fill 6s ease-out infinite}
.late{animation:late 6s infinite}
.scan{animation:scan 6s ease-in-out infinite}
.lit{animation:lit 6s infinite}
.turn{transform-origin:330px 72px;animation:turn 6s 3.2s ease-in-out infinite}
@keyframes draw{from{stroke-dashoffset:1}}
@keyframes show{from{opacity:0}}
@keyframes flow{from{stroke-dashoffset:14}22%,to{stroke-dashoffset:-100}}
@keyframes ping{from{opacity:.9;transform:scale(1)}18%,to{opacity:0;transform:scale(1.3)}}
@keyframes lock{from{transform:scale(1.14)}8%,to{transform:scale(1)}}
@keyframes blink{from,57%,61%,to{transform:scaleY(1)}59%{transform:scaleY(.1)}}
@keyframes fill{from{transform:scaleX(0)}14%,to{transform:scaleX(1)}}
@keyframes late{from,9%{opacity:0}14%,to{opacity:1}}
@keyframes scan{from{opacity:0;transform:translateY(0)}3%,22%{opacity:1}25%,to{opacity:0;transform:translateY(104px)}}
@keyframes lit{from,16%,to{opacity:0}4%{opacity:1}}
@keyframes turn{30%,to{transform:rotate(360deg)}}
}</style>"""


def flow(path, colour, delay=0.0, width=7):
    """A short dash that travels along a path; parked out of sight when nothing moves."""
    return (f'<path class="flow" d="{path}" pathLength="100" fill="none" stroke="{colour}" stroke-width="{width}" '
            f'stroke-linecap="butt" stroke-dasharray="14 300" stroke-dashoffset="14" style="animation-delay:{delay:.1f}s"/>')


def moving(name, shape, delay=0.0, hidden=False):
    return f'<g class="{name}"{" opacity=" + chr(34) + "0" + chr(34) if hidden else ""} style="animation-delay:{delay:.1f}s">{shape}</g>'


def text(x, y, size, fill, words, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{escape(words)}</text>')


def display(x, y, size, fill, words, tracking=-20):
    out, pen = [], 0
    for char in words:
        advance, path = DISPLAY["glyphs"][char]
        if path:
            out.append(f'<path transform="translate({pen} 0)" d="{path}"/>')
        pen += advance + tracking
    scale = size / DISPLAY["units"]
    return f'<g fill="{fill}" transform="translate({x} {y}) scale({scale:.4f} {-scale:.4f})">{"".join(out)}</g>'


def line(points, colour, width=3, extra=""):
    path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    return (f'<path d="{path}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" '
            f'stroke-linejoin="round" {extra}/>')


def dot(x, y, r, fill, ring=None, width=3):
    edge = f' stroke="{ring}" stroke-width="{width}"' if ring else ""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"{edge}/>'


def box(x, y, w, h, r, fill, stroke="none", width=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-labelledby="t" font-family="{FONT}">\n<title id="t">{escape(title)}</title>\n'
            + "\n".join(body) + "\n</svg>\n")


def hero(t, wide):
    w, h = (1200, 560) if wide else (600, 620)
    sales = SALES if wide else SALES[-15:]
    top, bottom, right = (285, 500, 1130) if wide else (350, 560, 560)
    step = right / (len(sales) + 3)
    y = lambda units: bottom - (units - 110) / 160 * (bottom - top)
    past = [(i * step, y(v)) for i, v in enumerate(sales)]
    ahead = [(past[-1][0] + (i + 1) * step, *map(y, f)) for i, f in enumerate(FORECAST)]
    now = past[-1]
    band = [now] + [(x, hi) for x, _, _, hi in ahead] + [(x, lo) for x, lo, _, _ in reversed(ahead)]
    corners = " ".join(f"{x:.1f},{v:.1f}" for x, v in band)
    area = " ".join(f"{x:.1f},{v:.1f}" for x, v in [(0, h)] + past + [(now[0], h)])
    body = [MOTION,
            f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset=".35" stop-color="{t["bg"]}"/>'
            f'<stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>'
            f'<linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{t["blue"]}" stop-opacity=".28"/>'
            f'<stop offset="1" stop-color="{t["blue"]}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="c">{box(0, 0, w, h, 20, "#fff")}</clipPath></defs>',
            f'<g clip-path="url(#c)">{box(0, 0, w, h, 20, "url(#g)")}',
            f'<polygon class="show" points="{area}" fill="url(#a)"/>',
            f'<polygon class="show" points="{corners}" fill="{t["amber"]}" fill-opacity=".24"/>',
            line(past, t["blue"], 5, 'class="draw" pathLength="1"'),
            flow("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in past), t["text"], 1.6, 6),
            moving("ping", dot(ahead[-1][0], ahead[-1][2], 16, "none", t["amber"], 3), 2.8, True),
            '<g class="show">' + line([now] + [(x, mid) for x, _, mid, _ in ahead], t["amber"], 5),
            dot(*now, 9, t["blue"], t["bg"], 4), dot(ahead[-1][0], ahead[-1][2], 9, t["amber"], t["bg"], 4) + "</g></g>"]
    if wide:
        body += [display(56, 150, 128, t["text"], "Gujuri Alekha"),
                 text(62, 212, 36, t["muted"], "Data Scientist & AI / ML Engineer"),
                 text(1130, 270, 24, t["text"], "Next 4 weeks, 80% band", 600, "end"),
                 text(56, 532, 24, t["muted"], "StockWise forecast for one grocery product, on Walmart sales data")]
    else:
        body += [display(36, 118, 108, t["text"], "Gujuri"), display(36, 218, 108, t["text"], "Alekha"),
                 text(40, 270, 32, t["muted"], "Data Scientist & AI / ML Engineer"),
                 text(560, 326, 25, t["text"], "Next 4 weeks, 80% band", 600, "end"),
                 text(36, 596, 25, t["muted"], "StockWise forecast on Walmart sales data")]
    body.append(box(1, 1, w - 2, h - 2, 19, "none", t["border"]))
    return svg(w, h, "Gujuri Alekha, Data Scientist & AI / ML Engineer. Weekly sales of one product, "
                     "then a four-week forecast with its 80% band.", body)


def stockwise(t):
    """The worked example from the StockWise tests: target 105, 65 available, so order 40."""
    return [text(32, 40, 17, t["muted"], "Worked example"), text(383, 40, 18, t["text"], "Target 105", 600, "end"),
            box(32, 56, 351, 52, 8, t["shape"], t["line"]), box(32, 56, 217, 52, 8, t["blue"]),
            moving("fill", box(253, 56, 130, 52, 8, t["amber"])),
            text(32, 138, 18, t["text"], "Available 65", 600),
            moving("late", text(253, 138, 18, t["text"], "Order 40", 600))]


def parser(t):
    out = [box(48, 22, 104, 122, 8, t["shape"], t["line"]), box(62, 38, 50, 9, 4, t["text"])]
    rows = [(60, 76, t["blue"]), (78, 62, t["line"]), (92, 70, t["line"]), (110, 54, t["amber"]), (126, 66, t["line"])]
    out += [box(62, y, w, 7, 3, colour) for y, w, colour in rows]
    for y0, y1, colour, label in [(42, 42, t["text"], "name"), (63, 84, t["blue"], "email"), (113, 126, t["amber"], "skills")]:
        path = f"M160 {y0} C205 {y0} 205 {y1} 250 {y1}"
        begin = (y0 - 30) / 70 + .3
        out.append(f'<path d="{path}" fill="none" stroke="{t["line"]}" stroke-width="2.5"/>')
        out += [flow(path, colour, begin), moving("lit", box(246, y1 - 20, 124, 40, 11, "none", colour, 3), begin + 1.1, True)]
        out += [box(250, y1 - 16, 116, 32, 8, t["shape"], colour), text(308, y1 + 6, 17, t["text"], label, 600, "middle")]
    return out + [moving("scan", line([(52, 30), (148, 30)], t["blue"], 3), 0, True)]


def mask(t):
    corners = "M138 48 V24 H162 M253 24 H277 V48 M277 124 V148 H253 M162 148 H138 V124"
    return [f'<path d="M207 34 C242 34 254 58 252 86 C250 118 230 140 207 140 C184 140 164 118 162 86 C160 58 172 34 207 34Z" '
            f'fill="{t["shape"]}" stroke="{t["line"]}" stroke-width="2.5"/>',
            moving("blink", dot(189, 76, 4.5, t["text"]) + dot(226, 76, 4.5, t["text"])),
            line([(163, 84), (176, 96)], t["blue"], 3), line([(251, 84), (238, 96)], t["blue"], 3),
            f'<path d="M174 96 Q207 82 240 96 L236 120 Q207 148 178 120Z" fill="{t["blue"]}"/>',
            f'<path d="M188 106 H226 M190 117 H224" stroke="{t["panel"]}" stroke-width="2.5" stroke-linecap="round"/>',
            moving("scan", line([(150, 32), (265, 32)], t["amber"], 3), .3, True),
            moving("lock", f'<path d="{corners}" fill="none" stroke="{t["amber"]}" stroke-width="5" '
                           f'stroke-linecap="round" stroke-linejoin="round"/>', 1.8),
            text(290, 42, 18, t["text"], "mask", 600)]


def endtoend(t):
    out = []
    for i in range(6):
        y = 27 + i * 23
        path = f"M74 {y} C140 {y} 140 84 204 84"
        out += [f'<path d="{path}" fill="none" stroke="{t["line"]}" stroke-width="2.5"/>', flow(path, t["blue"], i * .2)]
        out.append(dot(68, y, 7, t["blue"]))
    out += [f'<path d="M204 84 H262" stroke="{t["amber"]}" stroke-width="3.5"/>', flow("M204 84 H262", t["text"], 2.3),
            moving("ping", dot(204, 84, 15, "none", t["amber"]), 2.2, True), dot(204, 84, 10, t["amber"]),
            box(262, 30, 112, 108, 10, t["shape"], t["line"])]
    out += [box(276, y, 84, 16, 4, t["panel"], t["line"], 1.5) for y in (46, 70)]
    return out + [box(276, 100, 84, 24, 6, t["amber"]),
                  moving("lit", box(272, 96, 92, 32, 9, "none", t["text"], 2.5), 3.4, True)]


def irrigation(t):
    out = [f'<path d="M36 128 C90 112 130 142 190 128 S310 114 380 128" fill="none" stroke="{t["line"]}" stroke-width="2.5"/>',
           line([(118, 72), (296, 72)], t["line"], 3),
           flow("M120 72 H171", t["blue"], .5), flow("M243 72 H294", t["blue"], 2.1)]
    for i, (x, colour) in enumerate([(84, t["blue"]), (207, t["blue"]), (330, t["amber"])]):
        out.append(moving("ping", dot(x, 72, 37, "none", colour), i * 1.6, True))
        out.append(dot(x, 72, 36, t["shape"], colour, 3.5))
    return out + [
        f'<path d="M84 50 C96 66 101 73 101 80 A17 17 0 0 1 67 80 C67 73 72 66 84 50Z" fill="{t["blue"]}"/>',
        line([(192, 73), (203, 84), (223, 61)], t["text"], 5),
        line([(330, 72), (343, 80)], t["text"], 5),
        f'<g class="turn">{line([(330, 72), (330, 52)], t["text"], 5)}</g>',
        text(84, 150, 17, t["text"], "Forecast", 600, "middle"), text(207, 150, 17, t["text"], "Decide", 600, "middle"),
        text(330, 150, 17, t["text"], "How long", 600, "middle")]


def composer(t):
    nodes = [(28, 62, "Data", t["line"]), (150, 24, "Train", t["blue"]), (150, 102, "Judge", t["blue"]), (284, 62, "Deploy", t["amber"])]
    out = []
    for i, d in enumerate(("M110 83 C132 83 128 45 150 45", "M191 66 V102", "M232 123 C262 123 254 83 284 83")):
        out += [f'<path d="{d}" fill="none" stroke="{t["line"]}" stroke-width="2.5"/>', flow(d, t["blue"], i * 1.3)]
    for x, y, label, colour in nodes:
        w = 100 if label == "Deploy" else 82
        begin = ["Data", "Train", "Judge", "Deploy"].index(label) * 1.3
        out += [moving("lit", box(x - 5, y - 5, w + 10, 52, 13, "none", colour, 2.5), begin, True),
                box(x, y, w, 42, 9, t["shape"], colour, 2.5), text(x + w / 2, y + 27, 18, t["text"], label, 600, "middle")]
    return out


CARDS = {
    "stockwise": ("StockWise", "Weekly demand forecasts and order", "suggestions for 100 products.", "12 models compared", stockwise),
    "resume-parser": ("resume-parser", "Turns PDF resumes into searchable", "fields in SQLite.", "Prototype", parser),
    "face-mask": ("Face-mask detection", "YOLOv5s, fine-tuned to find faces", "with and without masks.", "0.871 mAP@0.5", mask),
    "end-to-end-ml": ("End-to-End ML", "Six regressors compared, then served", "through a Flask form.", "Notebook to web app", endtoend),
    "irrigation": ("Smart Irrigation", "Three chained models behind one", "FastAPI request.", "Case study", irrigation),
    "composer": ("ML Composer", "A no-code platform for training and", "judging models.", "Case study", composer),
}


def card(t, title, first, second, foot, draw):
    return svg(415, 312, f"{title}: {first} {second}", [
        MOTION,
        f'<defs><clipPath id="c">{box(0, 0, 415, 312, 16, "#fff")}</clipPath></defs>',
        f'<g clip-path="url(#c)">{box(0, 0, 415, 312, 0, t["bg"])}{box(0, 0, 415, 166, 0, t["panel"])}</g>',
        *draw(t),
        display(24, 206, 27, t["text"], title, -8),
        text(24, 234, 18, t["muted"], first), text(24, 258, 18, t["muted"], second),
        text(24, 292, 17, t["text"], foot, 600),
        line([(366, 286), (388, 286)], t["blue"], 2.5), line([(380, 278), (388, 286), (380, 294)], t["blue"], 2.5),
        box(1, 1, 413, 310, 15, "none", t["border"])])


# Tools with no logo in logos.json, and skills, get a plain line icon on a 24-unit grid.
TOOLS = {
    "models": ("Models", {
        "scikit-learn": "",
        "LightGBM": "M12 21V3M12 9l6-4M12 13L6 9M12 17l7-4",
        "TensorFlow": "",
        "YOLOv5": "",
        "Forecasting": "M3 17l6-7 4 4 8-9M15 5h6v6",
        "LLM summaries": "M4 4h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2M7 8.5h10M7 12.5h6",
    }),
    "services": ("Services and data", {
        "Python": "",
        "SQL": "M4 6a8 3 0 1 0 16 0 8 3 0 1 0-16 0v12c0 4 16 4 16 0V6M4 12c0 4 16 4 16 0",
        "FastAPI": "",
        "Flask": "",
        "Streamlit": "",
        "MLflow": "",
    }),
}


def contrast(one, two):
    def light(colour):
        parts = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in parts]
        return .2126 * r + .7152 * g + .0722 * b
    low, high = sorted((light(one), light(two)))
    return (high + .05) / (low + .05)


def tools(t, title, items):
    body = [MOTION, box(1, 1, 413, 294, 15, t["bg"], t["border"]), display(18, 44, 25, t["text"], title, -8)]
    for i, (name, icon) in enumerate(items.items()):
        x, y = 16 + i % 2 * 196, 64 + i // 2 * 72
        ix, iy = x + 14, y + 18
        if icon:
            style = f'fill="none" stroke="{t["blue"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
        else:
            brand, icon = LOGOS[name]  # the name sits beside it, so only near-invisible colours are swapped
            style = f'fill="{brand if contrast(brand, t["panel"]) >= 1.8 else t["text"]}"'
        body += [box(x, y, 187, 64, 9, t["panel"]),
                 moving("lit", box(x, y, 187, 64, 9, "none", t["blue"], 2), i * 4.8 / len(items), True),
                 f'<path transform="translate({ix} {iy}) scale(1.17)" d="{icon}" {style}/>',
                 text(x + 54, y + 38, 18, t["text"], name)]
    return svg(415, 296, f"{title}: {', '.join(items)}", body)


# Icon paths are from Lucide (ISC licence).
BUTTONS = {
    "resume": ("Resume", 124, "M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h8"),
    "portfolio": ("Portfolio", 130, "M2 12a10 10 0 1 0 20 0 10 10 0 1 0-20 0M2 12h20M12 2a15 15 0 0 1 0 20 15 15 0 0 1 0-20"),
    "linkedin": ("LinkedIn", 130, "M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6zM2 9h4v12H2zM2 4a2 2 0 1 0 4 0 2 2 0 1 0-4 0"),
    "email": ("Email", 108, "M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zM22 7l-10 6L2 7"),
}


def button(t, label, width, icon):
    main = label == "Resume"
    ink = "#FFFFFF" if main else t["text"]
    return svg(width, 44, label, [
        box(1, 1, width - 2, 42, 10, t["fill"] if main else t["panel"], t["fill"] if main else t["border"]),
        f'<path transform="translate(16 13) scale(.75)" d="{icon}" fill="none" stroke="{ink}" stroke-width="2.2" '
        f'stroke-linecap="round" stroke-linejoin="round"/>',
        text(43, 27.5, 16, ink, label, 600)])


if __name__ == "__main__":
    # One dark hero for both themes. When a reader forces a theme, GitHub drops the screen-size half of a
    # "max-width and prefers-color-scheme" rule, so an image can switch on theme or on size, never on both.
    for name, wide in (("hero", True), ("hero-narrow", False)):
        (ASSETS / f"{name}.svg").write_text(hero(THEMES["dark"], wide), encoding="utf-8", newline="\n")
    for theme, t in THEMES.items():
        images = {f"card-{name}": card(t, *spec) for name, spec in CARDS.items()}
        images |= {f"button-{name}": button(t, *spec) for name, spec in BUTTONS.items()}
        images |= {f"tools-{name}": tools(t, *spec) for name, spec in TOOLS.items()}
        for name, image in images.items():
            (ASSETS / f"{name}-{theme}.svg").write_text(image, encoding="utf-8", newline="\n")
