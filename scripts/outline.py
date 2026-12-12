"""Turn text into SVG paths, so an image never depends on the viewer's fonts."""

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont


def _num(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class Font:
    def __init__(self, path, **axes):
        font = TTFont(path)
        if axes and "fvar" in font:
            font = instantiateVariableFont(font, axes)
        self.glyphs = font.getGlyphSet()
        self.cmap = font.getBestCmap()
        self.hmtx = font["hmtx"]
        self.upm = font["head"].unitsPerEm

    def _glyph(self, ch):
        return self.cmap.get(ord(ch)) or self.cmap[ord("?")]

    def width(self, text, size, tracking=0.0):
        scale = size / self.upm
        total = sum(self.hmtx[self._glyph(c)][0] * scale + tracking for c in text)
        return total - tracking if text else 0.0

    def advances(self, text, size, tracking=0.0):
        """x offset after each character, used for the typing animation."""
        scale, x, out = size / self.upm, 0.0, []
        for c in text:
            x += self.hmtx[self._glyph(c)][0] * scale + tracking
            out.append(x)
        return out

    def path(self, text, x, y, size, tracking=0.0, anchor="start"):
        if anchor != "start":
            w = self.width(text, size, tracking)
            x -= w if anchor == "end" else w / 2
        scale = size / self.upm
        pen = SVGPathPen(self.glyphs, ntos=_num)
        for c in text:
            name = self._glyph(c)
            self.glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
            x += self.hmtx[name][0] * scale + tracking
        return pen.getCommands()

    def wrap(self, text, size, max_width):
        lines, line = [], ""
        for word in text.split():
            trial = f"{line} {word}".strip()
            if line and self.width(trial, size) > max_width:
                lines.append(line)
                line = word
            else:
                line = trial
        return lines + ([line] if line else [])
