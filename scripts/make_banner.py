"""Draw the profile banner in a light and a dark version.

    python scripts/make_banner.py

The text is turned into outlines, so it looks the same on every computer.
The background is transparent, so the banner sits directly on GitHub's page.
"""

from pathlib import Path

from outline import Font

OUT = Path(__file__).resolve().parent.parent / "assets"
SERIF = Font("C:/Windows/Fonts/georgiab.ttf")
SANS = Font("C:/Windows/Fonts/segoeui.ttf")
SANS_SEMI = Font("C:/Windows/Fonts/seguisb.ttf")

NAME = "Nada Essam"
ROLE = "AI ENGINEERING STUDENT"
LINE = "I build models that see and hear, and I like making them explain themselves."

MODES = {
    "light": dict(ink="#1f2328", muted="#59636e", accent="#8250df"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", accent="#a371f7"),
}


def banner(mode):
    c = MODES[mode]
    w, h = 1200, 260
    cx = w / 2
    parts = [
        f'<path d="{SANS_SEMI.path(ROLE, cx, 52, 15, 4, "middle")}" fill="{c["accent"]}"/>',
        f'<path d="{SERIF.path(NAME, cx, 148, 86, 0, "middle")}" fill="{c["ink"]}"/>',
        f'<rect x="{cx - 28}" y="176" width="56" height="3" fill="{c["accent"]}"/>',
        f'<path d="{SANS.path(LINE, cx, 226, 22, 0, "middle")}" fill="{c["muted"]}"/>',
    ]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'role="img" aria-label="{NAME}, {ROLE.lower()}"><title>{NAME}</title>{"".join(parts)}</svg>\n')
    (OUT / f"banner-{mode}.svg").write_text(svg, encoding="utf-8")
    print(f"wrote assets/banner-{mode}.svg ({len(svg) // 1024} KB)")


if __name__ == "__main__":
    for m in MODES:
        banner(m)
