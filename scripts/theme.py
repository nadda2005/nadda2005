"""Colours and fonts shared by every image on the profile.

Change a colour here, re-run the scripts, and the whole profile follows.
"""

BG = "#0d1117"        # same as GitHub dark mode, so the cards sit flush on the page
PANEL = "#15121f"      # dark, with a little violet in it
BORDER = "#2e2840"
TEXT = "#e6edf3"
MUTED = "#8b949e"
DIM = "#484f58"
ACCENT = "#a371f7"    # the accent: GitHub purple
ACCENT_SOFT = "#d2a8ff"
ACCENT_DEEP = "#6e40c9"

# heat-map shades, from "no activity" to "a lot"
HEAT = ["#1c2128", "#2e1f52", "#4c2f8f", "#7a4fd6", "#a371f7"]

# language colours, in order of how much code each language has
LANG = ["#a371f7", "#e5534b", "#58a6ff", "#3fb950", "#bc8cff", "#8b949e"]

MONO_STACK = "'Cascadia Mono','SF Mono',Consolas,'Liberation Mono',Menlo,monospace"

# Only used by make_art.py, which runs on Windows. The text is turned into
# outlines, so the finished SVGs look the same on every computer.
FONT_DISPLAY = "C:/Windows/Fonts/bahnschrift.ttf"
FONT_MONO = "C:/Windows/Fonts/CascadiaMono.ttf"
