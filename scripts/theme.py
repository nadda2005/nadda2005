"""Colours and fonts shared by every image on the profile.

Change a colour here, re-run the scripts, and the whole profile follows.
"""

BG = "#0d1117"        # same as GitHub dark mode, so the cards sit flush on the page
PANEL = "#161b22"
BORDER = "#30363d"
TEXT = "#e6edf3"
MUTED = "#8b949e"
DIM = "#484f58"
AMBER = "#f5a524"     # the accent: a signal light
AMBER_SOFT = "#ffd27a"

# heat-map shades, from "no activity" to "a lot"
HEAT = ["#1c2128", "#4a3710", "#8a6212", "#c98a12", "#f5a524"]

# language colours, in order of how much code each language has
LANG = ["#f5a524", "#e5534b", "#58a6ff", "#3fb950", "#bc8cff", "#8b949e"]

MONO_STACK = "'Cascadia Mono','SF Mono',Consolas,'Liberation Mono',Menlo,monospace"

# Only used by make_art.py, which runs on Windows. The text is turned into
# outlines, so the finished SVGs look the same on every computer.
FONT_DISPLAY = "C:/Windows/Fonts/bahnschrift.ttf"
FONT_MONO = "C:/Windows/Fonts/CascadiaMono.ttf"
