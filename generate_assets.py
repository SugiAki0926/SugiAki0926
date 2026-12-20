"""Generate the self-contained SVG assets for the SugiAki0926 profile.
Python 3 standard library only; no tokens or network required.
"""

from pathlib import Path
from html import escape

ASSETS = Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)
W = 680
BG = "#fcfcf9"
NAVY = "#17384b"
TEAL = "#245d63"
MUTED = "#65767d"
RULE = "#dce5e1"
FONT = "Arial, Helvetica, sans-serif"


def label(x, y, value, size=16, color=NAVY, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color}" {extra}>{escape(value)}</text>'


def save(name, height, inner, background=BG):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}"><rect width="{W}" height="{height}" rx="5" fill="{background}"/>{inner}</svg>\n'
    (ASSETS / (name + ".svg")).write_text(svg, encoding="utf-8")


header = (
    label(23, 53, "SugiAki0926", 35, NAVY, 700)
    + f'<path d="M23 79H657" stroke="{TEAL}" stroke-width="2"/>'
)
save("header", 90, header)
save(
    "study-heading",
    47,
    label(23, 29, "Statistics & Data Engineering Study Notes", 22, NAVY, 700),
)

ICONS = {
    "chart": '<path d="M1 25V2M1 25H29M3 23C8 23 9 20 13 12S20 3 23 12S26 23 29 23"/>',
    "sigma": '<path d="M24 4H5L16 14L5 25H24M24 4V8M24 25V21"/>',
    "database": '<ellipse cx="15" cy="6" rx="12" ry="4"/><path d="M3 6V23C3 29 27 29 27 23V6M3 14C3 20 27 20 27 14"/>',
    "workflow": '<rect x="1" y="1" width="10" height="10" rx="2"/><rect x="19" y="19" width="10" height="10" rx="2"/><path d="M11 6H24V19M20 15L24 19L28 15"/>',
}


def icon(kind, x=25, y=20):
    return f'<g transform="translate({x} {y})" fill="none" stroke="{TEAL}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[kind]}</g>'


def arrow(y):
    return f'<path d="M643 {y+8}l10 -10m-8 0h8v8" fill="none" stroke="#96b1b3" stroke-width="1.7" stroke-linecap="round"/>'


def note(name, title, desc, kind):
    save(
        name,
        76,
        icon(kind)
        + label(70, 30, title, 20, NAVY, 600)
        + label(70, 53, desc, 15, MUTED)
        + arrow(25)
        + f'<path d="M23 75H657" stroke="{RULE}"/>',
    )


note(
    "statistical-note",
    "Statistical Note",
    "Statistics, Bayesian modeling, causal inference and machine learning.",
    "chart",
)
note(
    "mathematics-note",
    "Statistical Mathematics Note",
    "Probability theory and mathematical statistics.",
    "sigma",
)
note("sql-note", "SQL Query Note", "SQL techniques for data analysis.", "database")
note(
    "data-engineering-note",
    "Data Engineering Note",
    "Small Data Analytics Platform.",
    "workflow",
)
save("footer", 18, f'<path d="M23 9H657" stroke="{TEAL}" stroke-width="2"/>')
