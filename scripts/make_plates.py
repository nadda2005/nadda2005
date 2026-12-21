"""Draw the four profile plates: Swiss grid meets brutalist geometry.

    python scripts/make_plates.py

Writes 16 SVGs to assets/: plate-0N-{desktop|mobile}-{light|dark}.svg.
Rules kept everywhere: no <text> (digits are glyph outlines), square corners,
no gradients or shadows, one accent colour per plate, motion that is mechanical
(linear or stepped), and a frame 0 that already reads as a finished poster.
Change ACCENT below to recolour the whole profile.
"""

import math
from pathlib import Path

from outline import Font

OUT = Path(__file__).resolve().parent.parent / "assets"
NUM = Font("C:/Windows/Fonts/arialbd.ttf")    # Helvetica-like digits, as outlines
SMALL = Font("C:/Windows/Fonts/arial.ttf")

THEMES = {
    "light": dict(bg="#ffffff", surf="#f6f8fa", surf2="#f2f2f2", hair="#d0d7de", hair2="#8c959f",
                  ink="#111111", accent="#8250df"),
    "dark": dict(bg="#0d1117", surf="#161b22", surf2="#1c2128", hair="#30363d", hair2="#6a6a6a",
                 ink="#f2f2f2", accent="#a371f7"),
}
PHI = (1 + 5 ** .5) / 2


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Plate:
    def __init__(self, n, variant, mode, w, h):
        self.n, self.variant, self.mode, self.w, self.h = n, variant, mode, w, h
        self.c = THEMES[mode]
        self.id = f"p{n}{variant[0]}{mode[0]}"
        self.body = []

    def u(self, name):
        return f"{self.id}{name}"

    def add(self, s):
        self.body.append(s)

    def defs(self):
        c, u = self.c, self.u
        grid_a = ".05" if self.mode == "light" else ".07"
        return (
            "<defs>"
            f'<pattern id="{u("g")}" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<path d="M24 0H0V24" fill="none" stroke="{c["ink"]}" stroke-opacity="{grid_a}" stroke-width="1"/></pattern>'
            f'<pattern id="{u("t")}" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<line x1="0" y1="0" x2="0" y2="10" stroke="{c["ink"]}" stroke-opacity=".04" stroke-width="1"/></pattern>'
            f'<pattern id="{u("h")}" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<line x1="0" y1="0" x2="0" y2="10" stroke="{c["ink"]}" stroke-width="1.6"/></pattern>'
            f'<filter id="{u("n")}" x="0" y="0" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="{self.n * 7}"/>'
            f'<feColorMatrix values="0 0 0 0 {"0" if self.mode == "light" else "1"} '
            f'0 0 0 0 {"0" if self.mode == "light" else "1"} 0 0 0 0 {"0" if self.mode == "light" else "1"} '
            f'0 0 0 .55 0"/></filter>'
            f'<clipPath id="{u("c")}"><rect width="{self.w}" height="{self.h}"/></clipPath>'
            "</defs>"
        )

    # ---------- drawing helpers
    def rect(self, x, y, w, h, fill="none", stroke=None, sw=1, extra=""):
        s = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
        self.add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}"{s}{extra}/>')

    def line(self, x1, y1, x2, y2, stroke, sw=1, extra=""):
        self.add(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{stroke}" '
                 f'stroke-width="{f(sw)}"{extra}/>')

    def surface(self, x, y, w, h, hatch=False):
        """A textured area: flat surface + 24 px grid + paper grain (+ faint hatching)."""
        c = self.c
        self.rect(x, y, w, h, c["surf"])
        self.rect(x, y, w, h, f'url(#{self.u("g")})')
        if hatch:
            self.rect(x, y, w, h, f'url(#{self.u("t")})')
        self.rect(x, y, w, h, c["ink"], extra=f' filter="url(#{self.u("n")})" opacity=".05"')

    def digits(self, text, x, y, size, fill, font=NUM, anchor="start", tracking=0.0, rotate=None):
        d = font.path(text, x, y, size, tracking, anchor)
        t = f' transform="rotate({rotate} {f(x)} {f(y)})"' if rotate is not None else ""
        self.add(f'<path d="{d}" fill="{fill}"{t}/>')

    def reg_mark(self, x, y, r=7, color=None):
        col = color or self.c["ink"]
        self.add(f'<g stroke="{col}" stroke-width="1" fill="none">'
                 f'<line x1="{f(x - 2.2 * r)}" y1="{f(y)}" x2="{f(x + 2.2 * r)}" y2="{f(y)}"/>'
                 f'<line x1="{f(x)}" y1="{f(y - 2.2 * r)}" x2="{f(x)}" y2="{f(y + 2.2 * r)}"/>'
                 f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}"/></g>')

    def columns(self, x0, x1, y0, y1, n):
        step = (x1 - x0) / n
        for i in range(n + 1):
            self.line(x0 + i * step, y0, x0 + i * step, y1, self.c["hair"])

    def ticker(self, y, h, period=240):
        """A clipped band of geometric marks that slides left forever, one period per 14 s."""
        c, u = self.c, self.u
        self.rect(0, y, self.w, 4, c["ink"])
        marks = []
        unit = [(0, 18), (26, 6), (40, 6), (54, 40), (102, 6), (116, 18), (142, 6), (156, 6), (170, 6), (184, 30)]
        reps = int(self.w / period) + 3
        for r in range(reps):
            for dx, mw in unit:
                x = r * period + dx
                if mw == 40:
                    marks.append(f'<rect x="{x}" y="{f(y + 12)}" width="{mw}" height="{f(h - 22)}" fill="url(#{u("h")})"/>')
                else:
                    marks.append(f'<rect x="{x}" y="{f(y + 12)}" width="{mw}" height="{f(h - 22)}" fill="{c["ink"]}"/>')
        self.add(f'<clipPath id="{u("k")}"><rect x="0" y="{f(y + 4)}" width="{self.w}" height="{f(h - 4)}"/></clipPath>'
                 f'<g clip-path="url(#{u("k")})"><g>{"".join(marks)}'
                 f'<animateTransform attributeName="transform" type="translate" from="0 0" to="{-period} 0" '
                 f'dur="14s" repeatCount="indefinite"/></g></g>')

    def indicator(self, x, y, size=16, gap=6, count=4, vertical=False):
        """A row of hollow squares; the accent fill jumps from one to the next, no easing."""
        c = self.c
        pos = []
        for i in range(count):
            px = x + (0 if vertical else i * (size + gap))
            py = y + (i * (size + gap) if vertical else 0)
            pos.append((px, py))
            self.rect(px, py, size, size, "none", c["ink"], 1.5)
        xs = ";".join(f(p[0] + 3) for p in pos + pos[:1])
        ys = ";".join(f(p[1] + 3) for p in pos + pos[:1])
        self.add(f'<rect x="{f(pos[0][0] + 3)}" y="{f(pos[0][1] + 3)}" width="{size - 6}" height="{size - 6}" fill="{c["accent"]}">'
                 f'<animate attributeName="x" values="{xs}" dur="{count * .8}s" calcMode="discrete" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{ys}" dur="{count * .8}s" calcMode="discrete" repeatCount="indefinite"/></rect>')

    def stamp(self, cx, cy, s, angle, label):
        c = self.c
        g = [f'<g transform="rotate({angle} {f(cx)} {f(cy)})">',
             f'<rect x="{f(cx - s / 2)}" y="{f(cy - s / 2)}" width="{f(s)}" height="{f(s)}" fill="{c["bg"]}" stroke="{c["ink"]}" stroke-width="3"/>',
             f'<rect x="{f(cx - s / 2 + 8)}" y="{f(cy - s / 2 + 8)}" width="{f(s - 16)}" height="{f(s - 16)}" fill="none" stroke="{c["ink"]}" stroke-width="1"/>',
             f'<circle cx="{f(cx)}" cy="{f(cy - s * .1)}" r="{f(s * .2)}" fill="none" stroke="{c["ink"]}" stroke-width="1"/>',
             f'<line x1="{f(cx - s * .3)}" y1="{f(cy - s * .1)}" x2="{f(cx + s * .3)}" y2="{f(cy - s * .1)}" stroke="{c["ink"]}"/>',
             f'<line x1="{f(cx)}" y1="{f(cy - s * .4)}" x2="{f(cx)}" y2="{f(cy + s * .2)}" stroke="{c["ink"]}"/>',
             f'<path d="{NUM.path(label, cx, cy + s * .36, s * .16, 2, "middle")}" fill="{c["ink"]}"/>',
             "</g>"]
        self.add("".join(g))

    def save(self, alt):
        name = f"plate-0{self.n}-{self.variant}-{self.mode}.svg"
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{alt}">'
               f"<title>{alt}</title>{self.defs()}"
               f'<g clip-path="url(#{self.u("c")})">'
               f'<rect width="{self.w}" height="{self.h}" fill="{self.c["bg"]}"/>{"".join(self.body)}</g></svg>\n')
        (OUT / name).write_text(svg, encoding="utf-8")
        return name, len(svg.encode())


# ------------------------------------------------------------------ plate 01
def plate1(variant, mode):
    desk = variant == "desktop"
    w, h = (1200, 420) if desk else (600, 760)
    p = Plate(1, variant, mode, w, h)
    c = p.c
    if desk:
        split, top, base = 700, 40, 372
        p.surface(split, top, w - split, base - top)
        p.columns(0, w, top, base, 12)
        for y in (top, 160, 280, base):
            p.line(0, y, w, y, c["hair"])
        p.rect(0, 0, w, 8, c["ink"])
        # coordinate ruler along the top
        for x in range(0, w + 1, 100):
            p.digits(str(x), x + 4 if x < w else x - 4, 30, 10, c["hair2"], SMALL, "start" if x < w else "end")
        # cantilever monolith: a tall block with a beam reaching over the 7:5 split
        p.add(f'<path d="M60 70H800V150H380V352H60Z" fill="{c["ink"]}"/>')
        p.rect(380, 150, 420, 202, f'url(#{p.u("h")})', extra=' opacity=".35"')
        p.line(800, 150, 800, 352, c["ink"], 1, ' stroke-dasharray="4 6"')
        p.digits("01", 82, 334, 170, c["bg"], tracking=-6)
        p.rect(760, 110, 24, 24, c["bg"])
        p.stamp(1040, 262, 132, -14, "01")
        p.rect(880, 196, 60, 132, f'url(#{p.u("h")})')
        p.indicator(996, 64)
        for x, y in ((60, 60), (1140, 60), (60, 362), (1140, 362)):
            p.reg_mark(x, y)
        p.ticker(base, h - base)
    else:
        top, mid, base = 40, 430, 712
        p.rect(0, 0, w, 8, c["ink"])
        p.columns(0, w, top, base, 6)
        for y in (top, 240, mid, base):
            p.line(0, y, w, y, c["hair"])
        for x in range(0, w + 1, 100):
            p.digits(str(x), x + 4 if x < w else x - 4, 30, 10, c["hair2"], SMALL, "start" if x < w else "end")
        p.surface(0, mid, w, base - mid)
        p.add(f'<path d="M40 70H560V150H300V400H40Z" fill="{c["ink"]}"/>')
        p.rect(300, 150, 260, 250, f'url(#{p.u("h")})', extra=' opacity=".35"')
        p.digits("01", 60, 382, 150, c["bg"], tracking=-6)
        p.rect(524, 100, 22, 22, c["bg"])
        p.stamp(420, 572, 128, -14, "01")
        p.rect(100, 480, 60, 180, f'url(#{p.u("h")})')
        p.indicator(200, 488, vertical=True)
        for x, y in ((40, 60), (560, 60), (40, 700), (560, 700)):
            p.reg_mark(x, y)
        p.ticker(base, h - base)
    return p.save("01, plate: cantilever monolith on a Swiss grid")


# ------------------------------------------------------------------ plate 02
def dot_matrix(p, x0, y0, cols, rows, gap, seed):
    c = p.c
    out = []
    pulse = []
    for j in range(rows):
        for i in range(cols):
            x, y = x0 + i * gap, y0 + j * gap
            v = (i * 7 + j * 13 + (i * j) % 5 + seed) % 11
            band = i / cols
            filled = v < 2 + int(band * 7)
            big = (j % 4 == 1) and (i % 6 == 2)
            r = 6.5 if big else 4
            if filled:
                out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{c["ink"]}"/>')
            else:
                out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r - .5}" fill="none" stroke="{c["ink"]}" stroke-width="1"/>')
            if (i + j * 3) % 17 == 0 and len(pulse) < 9:
                pulse.append((x, y))
    p.add("".join(out))
    for k, (x, y) in enumerate(pulse):
        p.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="4" fill="{c["accent"]}" opacity="0">'
              f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;.12;.24" dur="{len(pulse) * .35:.2f}s" '
              f'begin="{k * .35:.2f}s" calcMode="discrete" repeatCount="indefinite"/></circle>')


def plate2(variant, mode):
    desk = variant == "desktop"
    w, h = (1200, 300) if desk else (600, 640)
    p = Plate(2, variant, mode, w, h)
    c = p.c
    if desk:
        p.rect(0, 0, w, 6, c["ink"])
        p.rect(0, h - 6, w, 6, c["ink"])
        p.surface(0, 6, 500, h - 12)
        p.rect(0, 6, 250, 141, f'url(#{p.u("h")})')
        p.rect(497, 0, 6, h, c["ink"])
        p.rect(0, 147, 500, 6, c["ink"])
        p.rect(247, 6, 4, 141, c["ink"])
        p.line(250, 147, 500, 6, c["ink"], 3)
        p.digits("02", 24, 276, 118, c["ink"], tracking=-4)
        p.indicator(380, 236, 14, 6, 4)
        dot_matrix(p, 540, 40, 23, 8, 28, 2)
    else:
        p.rect(0, 0, w, 6, c["ink"])
        p.rect(0, h - 6, w, 6, c["ink"])
        p.surface(0, 6, w, 254)
        p.rect(0, 6, 300, 124, f'url(#{p.u("h")})')
        p.rect(297, 6, 6, 254, c["ink"])
        p.rect(0, 130, w, 6, c["ink"])
        p.line(300, 130, 600, 6, c["ink"], 3)
        p.digits("02", 24, 246, 104, c["ink"], tracking=-4)
        p.indicator(420, 196, 14, 6, 4)
        p.rect(0, 260, w, 6, c["ink"])
        dot_matrix(p, 40, 300, 19, 11, 29, 5)
    return p.save("02, plate: shear wall grid and dot matrix")


# ------------------------------------------------------------------ plate 03
def golden(x, y, w, h, n=9):
    """Squares and quarter arcs of a golden-rectangle construction; returns (squares, arc path, focus)."""
    squares, d = [], f"M{f(x)} {f(y + h)}"
    for i in range(n):
        k = i % 4
        if k == 0:
            s = h; squares.append((x, y, s)); ex, ey = x + s, y; x += s; w -= s
        elif k == 1:
            s = w; squares.append((x, y, s)); ex, ey = x + s, y + s; y += s; h -= s
        elif k == 2:
            s = h; squares.append((x + w - s, y, s)); ex, ey = x + w - s, y + s; w -= s
        else:
            s = w; squares.append((x, y + h - s, s)); ex, ey = x, y + h - s; h -= s
        d += f"A{f(s)} {f(s)} 0 0 1 {f(ex)} {f(ey)}"
    return squares, d, (x + w / 2, y + h / 2)


def spiral_block(p, gx, gy, gw, rotate=None):
    c = p.c
    gh = gw / PHI
    squares, d, (fx, fy) = golden(gx, gy, gw, gh)
    g = []
    g.append(f'<rect x="{f(gx)}" y="{f(gy)}" width="{f(gw)}" height="{f(gh)}" fill="none" stroke="{c["ink"]}" stroke-width="2"/>')
    for sx, sy, s in squares:
        g.append(f'<rect x="{f(sx)}" y="{f(sy)}" width="{f(s)}" height="{f(s)}" fill="none" stroke="{c["hair2"]}" stroke-width="1"/>')
    for r in (40, 90, 150, 220):
        g.append(f'<circle cx="{f(fx)}" cy="{f(fy)}" r="{r}" fill="none" stroke="{c["hair"]}" stroke-width="1"/>')
    g.append(f'<line x1="{f(gx)}" y1="{f(gy + gh)}" x2="{f(gx + gw)}" y2="{f(gy)}" stroke="{c["hair"]}" stroke-width="1"/>')
    g.append(f'<path d="{d}" fill="none" stroke="{c["ink"]}" stroke-width="3"/>')
    # rotating reticle at the spiral's eye, the plate's one accent
    a = c["accent"]
    g.append(f'<g stroke="{a}" stroke-width="1.5" fill="none"><circle cx="{f(fx)}" cy="{f(fy)}" r="22"/>'
             f'<g><line x1="{f(fx - 36)}" y1="{f(fy)}" x2="{f(fx - 8)}" y2="{f(fy)}"/>'
             f'<line x1="{f(fx + 8)}" y1="{f(fy)}" x2="{f(fx + 36)}" y2="{f(fy)}"/>'
             f'<line x1="{f(fx)}" y1="{f(fy - 36)}" x2="{f(fx)}" y2="{f(fy - 8)}"/>'
             f'<line x1="{f(fx)}" y1="{f(fy + 8)}" x2="{f(fx)}" y2="{f(fy + 36)}"/>'
             f'<animateTransform attributeName="transform" type="rotate" from="0 {f(fx)} {f(fy)}" '
             f'to="360 {f(fx)} {f(fy)}" dur="24s" repeatCount="indefinite"/></g></g>')
    g.append(f'<rect x="{f(fx - 3)}" y="{f(fy - 3)}" width="6" height="6" fill="{a}"/>')
    t = f' transform="rotate({rotate[0]} {f(rotate[1])} {f(rotate[2])})"' if rotate else ""
    p.add(f'<g{t}>{"".join(g)}</g>')
    return gh


def spine(p, x, w, y0, y1):
    c = p.c
    p.rect(x, y0, w, y1 - y0, c["ink"])
    step = (y1 - y0) / 20
    for i in range(21):
        y = y0 + i * step
        ln = 18 if i % 5 == 0 else 9
        p.line(x + w, y, x + w + ln, y, c["ink"], 1.5)
    # reversed index numbers, read bottom to top
    for i, k in enumerate(range(90, 0, -20)):
        y = y0 + (i + .7) * (y1 - y0) / 5
        p.digits(f"{k:02d}", x + w / 2 + 5, y, 13, c["bg"], NUM, "middle", 2, rotate=-90)
    p.digits("03", x + w / 2 + 18, y1 - 24, 46, c["bg"], NUM, "start", -2, rotate=-90)


def plate3(variant, mode):
    desk = variant == "desktop"
    w, h = (1200, 460) if desk else (600, 820)
    p = Plate(3, variant, mode, w, h)
    c = p.c
    if desk:
        p.surface(160, 0, w - 160, h)
        p.columns(160, w, 0, h, 13)
        spine(p, 40, 84, 0, h)
        gw = 600
        gh = spiral_block(p, 300, (h - gw / PHI) / 2, gw)
        top = (h - gh) / 2
        # dimension lines on the right
        x = 990
        p.line(x, top, x, top + gh, c["ink"])
        for y in (top, top + gh):
            p.line(x - 8, y, x + 8, y, c["ink"])
        p.digits(f(gh).split(".")[0], x + 16, top + gh / 2 + 5, 14, c["ink"], SMALL)
        p.line(300, top + gh + 14, 300 + gw, top + gh + 14, c["ink"])
        for xx in (300, 300 + gw):
            p.line(xx, top + gh + 8, xx, top + gh + 20, c["ink"])
        p.digits(str(gw), 300 + gw + 10, top + gh + 19, 14, c["ink"], SMALL)
        p.digits("1.618", 1080, top + 30, 26, c["ink"], NUM)
        p.rect(1080, top + 46, 84, 4, c["ink"])
        p.rect(1080, top + 70, 84, 160, f'url(#{p.u("h")})')
        # scan rule
        p.add(f'<line x1="160" x2="{w}" y1="20" y2="20" stroke="{c["ink"]}" stroke-width="1" stroke-opacity=".6">'
              f'<animate attributeName="y1" values="20;{h - 20};20" dur="9s" repeatCount="indefinite"/>'
              f'<animate attributeName="y2" values="20;{h - 20};20" dur="9s" repeatCount="indefinite"/></line>')
    else:
        p.surface(90, 0, w - 90, h)
        p.columns(90, w, 0, h, 6)
        gw = 620
        gh = gw / PHI
        # portrait: the landscape construction turned a quarter
        cx, cy = 90 + (w - 90) / 2, 330
        spiral_block(p, cx - gw / 2, cy - gh / 2, gw, rotate=(90, cx, cy))
        p.rect(64, 0, 26, h, c["bg"])
        spine(p, 0, 64, 0, h)
        p.digits("1.618", 130, 720, 30, c["ink"], NUM)
        p.rect(130, 736, 100, 4, c["ink"])
        p.rect(300, 690, 260, 70, f'url(#{p.u("h")})')
        p.add(f'<line x1="90" x2="{w}" y1="20" y2="20" stroke="{c["ink"]}" stroke-width="1" stroke-opacity=".6">'
              f'<animate attributeName="y1" values="20;{h - 20};20" dur="11s" repeatCount="indefinite"/>'
              f'<animate attributeName="y2" values="20;{h - 20};20" dur="11s" repeatCount="indefinite"/></line>')
    return p.save("03, plate: vertical spine and golden spiral")


# ------------------------------------------------------------------ plate 04
def seals(p, x, y, s, gap):
    c = p.c
    # grid block
    cell = s / 3
    for i in range(3):
        for j in range(3):
            fill = c["ink"] if (i + j) % 2 == 0 else "none"
            p.rect(x + i * cell, y + j * cell, cell, cell, fill, c["ink"], 1)
    # concrete emblem
    x2 = x + s + gap
    p.surface(x2, y, s, s, hatch=True)
    p.rect(x2, y, s, s, "none", c["ink"], 4)
    p.rect(x2 + s * .3, y + s * .3, s * .4, s * .4, c["ink"])
    # architectural seal
    x3 = x2 + s + gap
    cx, cy = x3 + s / 2, y + s / 2
    p.add(f'<g fill="none" stroke="{c["ink"]}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(s / 2)}" stroke-width="3"/>'
          f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(s / 2 - 7)}" stroke-width="1"/>'
          f'<line x1="{f(cx - s / 2)}" y1="{f(cy)}" x2="{f(cx + s / 2)}" y2="{f(cy)}" stroke-width="1"/></g>')
    p.digits("04", cx, cy - 6, s * .26, c["ink"], NUM, "middle", 1)


def ruler(p, x0, x1, y):
    c = p.c
    p.line(x0, y, x1, y, c["ink"], 1.5)
    n = int((x1 - x0) / 10)
    for i in range(n + 1):
        x = x0 + i * 10
        ln = 22 if i % 10 == 0 else (14 if i % 5 == 0 else 7)
        p.line(x, y, x, y - ln, c["ink"], 1.5 if i % 10 == 0 else 1)
        if i % 10 == 0:
            p.digits(str(i // 10), x + 4, y - 12, 10, c["ink"], SMALL)
    stops = [x0 + i * 100 for i in range(int((x1 - x0) / 100) + 1)]
    xs = ";".join(f(s - 5) for s in stops)
    p.add(f'<rect x="{f(stops[0] - 5)}" y="{f(y + 6)}" width="10" height="18" fill="{c["accent"]}">'
          f'<animate attributeName="x" values="{xs}" dur="{len(stops) * .7:.1f}s" calcMode="discrete" repeatCount="indefinite"/></rect>')


def plate4(variant, mode):
    desk = variant == "desktop"
    w, h = (1200, 140) if desk else (600, 220)
    p = Plate(4, variant, mode, w, h)
    c = p.c
    p.rect(0, 0, w, 12, c["ink"])
    if desk:
        ruler(p, 40, 740, 84)
        p.line(780, 12, 780, h, c["hair"])
        seals(p, 860, 46, 64, 54)
    else:
        ruler(p, 30, 530, 80)
        p.line(0, 124, w, 124, c["hair"])
        seals(p, 120, 140, 64, 52)
    return p.save("04, plate: scale rule and three seals")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for make in (plate1, plate2, plate3, plate4):
        for variant in ("desktop", "mobile"):
            for mode in ("light", "dark"):
                name, size = make(variant, mode)
                print(f"wrote assets/{name}  ({size // 1024} KB)")
