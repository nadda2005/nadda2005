"""Small helpers shared by the drawings: fonts, Arabic shaping and the SVG shell."""

import math
import random
import unicodedata
from pathlib import Path

from outline import Font

OUT = Path(__file__).resolve().parent.parent / "assets"
_F = "C:/Windows/Fonts/"
SLAB = Font(_F + "ROCKEB.TTF")
SERIF = Font(_F + "georgiab.ttf")
ITALIC = Font(_F + "georgiaz.ttf")
SANS = Font(_F + "seguisb.ttf")
DIN = Font(_F + "bahnschrift.ttf", wght=700, wdth=100)
MONO = Font(_F + "consolab.ttf")
TYPE = Font(_F + "courbd.ttf")
ARAB = Font(_F + "arialbd.ttf")

# Every drawing is complete when still, so switching motion off loses nothing.
BASE_CSS = ("[class]{transform-box:fill-box}"
            "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")


def text(font, s, x, y, size, fill, anchor="start", tracking=0, extra=""):
    return f'<path d="{font.path(s, x, y, size, tracking, anchor)}" fill="{fill}" {extra}/>'


def save(name, w, h, label, css, body, defs="", radius=16):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'role="img" aria-label="{label}"><title>{label}</title><style>{BASE_CSS}{css}</style>'
           f'<defs><clipPath id="frame"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>{defs}</defs>'
           f'<g clip-path="url(#frame)">{body}</g></svg>\n')
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")
    print(f"{name}: {len(svg) // 1024} KB")


def typed(cls, count, step, loop, start):
    """Keyframes that show items one after another, then hide them all together."""
    css = ""
    for i in range(count):
        a = 1 + 100 * i * step / loop
        css += (f".{cls}{i}{{animation:{cls}{i} {loop}s infinite}}@keyframes {cls}{i}{{0%,{a:.1f}%{{opacity:0;transform:{start}}}"
                f"{a+2.5:.1f}%,93%{{opacity:1;transform:none}}98%,100%{{opacity:0}}}}")
    return css


# Arabic letters change shape with their neighbours. Unicode keeps every shape as
# a separate character, so a lookup table is enough for plain, unvowelled text.
_FORMS = {}
for _cp in range(0xFE80, 0xFEFD):
    _d = unicodedata.decomposition(chr(_cp)).split()
    if len(_d) >= 2:
        _FORMS[("".join(chr(int(c, 16)) for c in _d[1:]), _d[0].strip("<>"))] = chr(_cp)


def arabic(s):
    """Return the text in visual (left to right) order with joined letter shapes."""
    joins_next = lambda c: (c, "initial") in _FORMS
    joins_prev = lambda c: (c, "final") in _FORMS
    s = s.replace("\u0644\u0627", "\u0001")
    out = []
    for i, c in enumerate(s):
        key = "\u0644\u0627" if c == "\u0001" else c
        prev = i > 0 and s[i - 1] != "\u0001" and joins_next(s[i - 1]) and joins_prev(key)
        nxt = i + 1 < len(s) and joins_next(key) and (s[i + 1] == "\u0001" or joins_prev(s[i + 1]))
        form = {(0, 0): "isolated", (0, 1): "initial", (1, 0): "final", (1, 1): "medial"}[(int(prev), int(nxt))]
        out.append(_FORMS.get((key, form), key))
    return "".join(reversed(out))
