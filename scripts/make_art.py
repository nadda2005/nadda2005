"""Draw the static images of the profile: banner, section titles, project cards,
tech stack and footer.

    python scripts/make_art.py

Needs fontTools (pip install fonttools) and the Windows fonts named in theme.py.
Edit the PROJECTS / STACK lists below, run it again, and commit the new SVGs.
"""

import base64
import random
from pathlib import Path

from outline import Font
from theme import ACCENT, ACCENT_DEEP, ACCENT_SOFT, BG, BORDER, DIM, FONT_DISPLAY, FONT_MONO, MUTED, PANEL, TEXT

OUT = Path(__file__).resolve().parent.parent / "assets"

DISPLAY_BOLD = Font(FONT_DISPLAY, wght=700, wdth=100)
DISPLAY_SEMI = Font(FONT_DISPLAY, wght=600, wdth=100)
DISPLAY = Font(FONT_DISPLAY, wght=350, wdth=100)
MONO = Font(FONT_MONO, wght=400)
MONO_BOLD = Font(FONT_MONO, wght=600)

TAGLINE = "> building models that see, and apps that explain them"

# The four projects that show the most, each with a real picture from the project.
FEATURED = [
    {
        "file": "feat_patchvesselnet.svg", "preview": "patchvesselnet.jpg", "live": True,
        "title": "PatchVesselNet", "kind": "MEDICAL IMAGING · PAPER",
        "text": "Shows where in the retina diabetic retinopathy is suspected. A vessel-aware "
                "patch network turns a fundus photo into a heatmap a doctor can read.",
        "metrics": [("Paper", "co-author"), ("0.72 M", "parameters"), ("64×64", "patch heatmap")],
        "tags": ["PyTorch", "Medical imaging", "Explainability"],
    },
    {
        "file": "feat_fedkg.svg", "preview": "fedkg.jpg", "live": False,
        "title": "FedKG-Maint", "kind": "FEDERATED LEARNING",
        "text": "Factories train one maintenance model without sharing raw data: federated "
                "learning, differential privacy, a knowledge graph per factory and a Mamba RUL model.",
        "metrics": [("10.3", "best RMSE, C-MAPSS"), ("DP-SGD", "privacy, ε about 2"), ("43", "tests passing")],
        "tags": ["Federated learning", "Mamba", "Streamlit"],
    },
    {
        "file": "feat_arabic_asr.svg", "preview": "arabic_asr.jpg", "live": True,
        "title": "Arabic ASR", "kind": "SPEECH RECOGNITION",
        "text": "Arabic speech to text, trained from scratch: CNN + BiLSTM + CTC with beam "
                "search and a character language model. Try the predictions on its page.",
        "metrics": [("41.7%", "test WER"), ("107K", "clips"), ("36.9 M", "parameters")],
        "tags": ["PyTorch", "CTC", "librosa"],
    },
    {
        "file": "feat_dice.svg", "preview": "dice.jpg", "live": True,
        "title": "Smart Dice Board", "kind": "REINFORCEMENT LEARNING",
        "text": "A 3D snakes-and-ladders game whose robot learned to play. Q-Learning, SARSA, "
                "DQN, PPO and A2C compared, and trained live in the browser.",
        "metrics": [("5", "RL algorithms"), ("74%", "unseen boards won"), ("6", "game worlds")],
        "tags": ["Reinforcement learning", "Gymnasium", "three.js"],
    },
]

# The rest, as compact cards. "stat" is the one number that sums each up.
PROJECTS = [
    {
        "file": "card_asgf.svg", "icon": "field", "title": "asgf", "stat": "57× fewer violations",
        "text": "An optimizer that keeps neural networks inside their constraints while they train. Paper + code.",
        "tags": ["PyTorch", "Optimization", "Paper"],
    },
    {
        "file": "card_mini_gpt.svg", "icon": "code", "title": "mini-gpt-codegen", "stat": "5.27 M params",
        "text": "A GPT written from scratch, with its own BPE tokenizer, learning to write Python from English.",
        "tags": ["Transformer", "BPE", "live page"],
    },
    {
        "file": "card_signsense.svg", "icon": "octagon", "title": "SignSense", "stat": "99.14% accuracy",
        "text": "Traffic-sign recognition: a CNN + MobileNetV2 ensemble with Grad-CAM and a Flask app.",
        "tags": ["PyTorch", "Flask", "Grad-CAM"],
    },
    {
        "file": "card_elliptic.svg", "icon": "graph", "title": "elliptic-fraud-gnn", "stat": "PR-AUC 0.784",
        "text": "Do graph networks beat a Random Forest at spotting illicit Bitcoin transactions?",
        "tags": ["PyG", "GNN", "scikit-learn"],
    },
    {
        "file": "card_library.svg", "icon": "book", "title": "library", "stat": "Tkinter app",
        "text": "A personal library manager dressed as an old Victorian library, with turning pages.",
        "tags": ["Python", "Tkinter", "OOP"],
    },
    {
        "file": "card_ecommerce.svg", "icon": "bag", "title": "e-commerce", "stat": "SQL Server",
        "text": "An online shop's database: customers, products, orders, with soft deletes.",
        "tags": ["T-SQL", "Databases", "HTML"],
    },
]

STACK = [
    ("machine learning", ["PyTorch", "PyTorch Geometric", "torchvision", "scikit-learn", "NumPy", "Matplotlib"]),
    ("vision · audio · nlp", ["OpenCV", "scikit-image", "librosa", "tokenizers", "HF datasets"]),
    ("apps", ["Flask", "Tkinter", "HTML / CSS", "JavaScript"]),
    ("data", ["SQL Server", "T-SQL", "Jupyter"]),
    ("tools", ["Git", "GitHub", "Docker", "pytest"]),
]

SECTIONS = [("01", "about"), ("02", "featured"), ("03", "more projects"), ("04", "stack")]

GLOW = ('<filter id="glow" x="-50%" y="-50%" width="200%" height="200%">'
        '<feGaussianBlur stdDeviation="3" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')


def save(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print(f"wrote assets/{name}  ({len(content) // 1024} KB)")


# ----------------------------------------------------------------- banner
def network(x0, y_mid):
    layers = [4, 5, 5, 3]
    gap_x, gap_y = 110, 50
    nodes = [[(x0 + i * gap_x, y_mid + (j - (n - 1) / 2) * gap_y) for j in range(n)]
             for i, n in enumerate(layers)]
    out = []
    for a, b in zip(nodes, nodes[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                out.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
                           f'stroke="{BORDER}" stroke-width="1"/>')
    rng = random.Random(7)
    for k in range(7):
        route = [rng.choice(layer) for layer in nodes]
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in route)
        begin = k * 0.55
        out.append(f'<path d="{d}" fill="none" stroke="{ACCENT}" stroke-width="1.4" opacity="0">'
                   f'<animate attributeName="opacity" values="0;.55;0" dur="2.4s" begin="{begin}s" '
                   f'repeatCount="indefinite"/></path>')
        out.append(f'<circle r="3.6" fill="{ACCENT_SOFT}" filter="url(#glow)" opacity="0">'
                   f'<animateMotion path="{d}" dur="2.4s" begin="{begin}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="2.4s" '
                   f'begin="{begin}s" repeatCount="indefinite"/></circle>')
    for i, layer in enumerate(nodes):
        for j, (x, y) in enumerate(layer):
            lit = i == len(nodes) - 1 and j == 0
            stroke = ACCENT if lit else DIM
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{BG}" stroke="{stroke}" stroke-width="1.6"/>')
            if lit:
                out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="{ACCENT}">'
                           f'<animate attributeName="opacity" values=".35;1;.35" dur="2.4s" repeatCount="indefinite"/></circle>')
    return "".join(out), nodes


def banner():
    w, h = 1200, 380
    body = [f"<defs>{GLOW}"
            f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1" fill="{BORDER}"/></pattern>'
            f'<radialGradient id="aura" cx=".72" cy=".45" r=".55">'
            f'<stop offset="0" stop-color="{ACCENT}" stop-opacity=".22"/>'
            f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient></defs>',
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="{BG}" stroke="{BORDER}"/>',
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#dots)" opacity=".55"/>',
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#aura)"/>']

    # prompt line
    x = 64
    part = "~/nadda2005"
    body.append(f'<path d="{MONO.path(part, x, 86, 18)}" fill="{ACCENT}"/>')
    body.append(f'<path d="{MONO.path(" $ whoami", x + MONO.width(part, 18), 86, 18)}" fill="{MUTED}"/>')

    # name
    name_w = DISPLAY_BOLD.width("NADA", 150, 8)
    body.append(f'<path d="{DISPLAY_BOLD.path("NADA", x - 6, 222, 150, 8)}" fill="{TEXT}" opacity="0">'
                f'<animate attributeName="opacity" from="0" to="1" dur=".7s" begin=".1s" fill="freeze"/></path>')
    body.append(f'<rect x="{x}" y="240" width="0" height="5" rx="2.5" fill="{ACCENT}">'
                f'<animate attributeName="width" from="0" to="{name_w - 6:.0f}" dur=".9s" begin=".4s" '
                f'calcMode="spline" keySplines=".2 .8 .2 1" keyTimes="0;1" fill="freeze"/></rect>')

    body.append(f'<path d="{MONO_BOLD.path("AI ENGINEERING STUDENT", x, 284, 19, 5)}" fill="{ACCENT}"/>')

    # typed tagline
    size, y = 19, 326
    steps = [0.0] + MONO.advances(TAGLINE, size)
    per_char, start = 0.045, 1.2
    dur = per_char * len(TAGLINE)
    values = ";".join(f"{v:.1f}" for v in steps)
    times = ";".join(f"{i / (len(steps) - 1):.4f}" for i in range(len(steps)))
    cur = ";".join(f"{x + v + 2:.1f}" for v in steps)
    body.append(f'<clipPath id="type"><rect x="{x}" y="{y - 22}" width="0" height="30">'
                f'<animate attributeName="width" values="{values}" keyTimes="{times}" calcMode="discrete" '
                f'dur="{dur:.2f}s" begin="{start}s" fill="freeze"/></rect></clipPath>')
    body.append(f'<path d="{MONO.path(TAGLINE, x, y, size)}" fill="{MUTED}" clip-path="url(#type)"/>')
    body.append(f'<rect x="{x + 2}" y="{y - 17}" width="10" height="21" fill="{ACCENT}">'
                f'<animate attributeName="x" values="{cur}" keyTimes="{times}" calcMode="discrete" '
                f'dur="{dur:.2f}s" begin="{start}s" fill="freeze"/>'
                f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.05s" '
                f'repeatCount="indefinite"/></rect>')

    net, nodes = network(800, 182)
    body.append(net)
    caption = "fig. 1 / a small network, thinking"
    body.append(f'<path d="{MONO.path(caption, nodes[-1][0][0] + 8, 336, 13, anchor="end")}" fill="{DIM}"/>')

    save("banner.svg", svg(w, h, "".join(body), "NADA, AI engineering student"))


# ----------------------------------------------------------------- section titles
def section(num, title):
    w, h = 1200, 64
    x = 4
    body = [f'<path d="{MONO_BOLD.path(num, x, 42, 20)}" fill="{ACCENT}"/>']
    x += MONO_BOLD.width(num, 20) + 18
    body.append(f'<rect x="{x}" y="22" width="2" height="26" fill="{BORDER}"/>')
    x += 20
    label = title.upper()
    body.append(f'<path d="{DISPLAY_SEMI.path(label, x, 44, 28, 4)}" fill="{TEXT}"/>')
    x += DISPLAY_SEMI.width(label, 28, 4) + 24
    body.append(f'<rect x="{x:.0f}" y="34" width="{w - x - 4:.0f}" height="1" fill="{BORDER}"/>')
    body.append(f'<circle cx="{w - 6}" cy="34.5" r="3.5" fill="{ACCENT}"/>')
    save(f"title_{title.replace(' ', '_')}.svg", svg(w, h, "".join(body), title))


# ----------------------------------------------------------------- project cards
ICONS = {
    "octagon": '<path d="M15 2h14l11 11v14L29 38H15L4 27V13z" fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/>'
               '<rect x="13" y="18" width="18" height="4.5" rx="1" fill="{c}"/>',
    "graph": '<g stroke="{c}" stroke-width="2"><line x1="8" y1="10" x2="30" y2="8"/><line x1="8" y1="10" x2="14" y2="32"/>'
             '<line x1="30" y1="8" x2="36" y2="28"/><line x1="14" y1="32" x2="36" y2="28"/><line x1="8" y1="10" x2="36" y2="28"/></g>'
             '<g fill="#0d1117" stroke="{c}" stroke-width="2.2"><circle cx="8" cy="10" r="5"/><circle cx="30" cy="8" r="5"/>'
             '<circle cx="14" cy="32" r="5"/></g><circle cx="36" cy="28" r="5.5" fill="{c}"/>',
    "book": '<g fill="none" stroke="{c}" stroke-width="2.3" stroke-linejoin="round">'
            '<path d="M22 10c-5-4-12-4-18-2v26c6-2 13-2 18 2c5-4 12-4 18-2V8c-6-2-13-2-18 2z"/><path d="M22 10v26"/></g>',
    "bag": '<g fill="none" stroke="{c}" stroke-width="2.3" stroke-linejoin="round">'
           '<path d="M7 14h30l-2.5 24H9.5z"/><path d="M15 18v-6a7 7 0 0 1 14 0v6"/></g>',
    "eye": '<path d="M3 21c5-9 12-13 19-13s14 4 19 13c-5 9-12 13-19 13S8 30 3 21z" fill="none" stroke="{c}" '
           'stroke-width="2.3" stroke-linejoin="round"/>'
           '<circle cx="22" cy="21" r="7.5" fill="none" stroke="{c}" stroke-width="2.3"/><circle cx="22" cy="21" r="3" fill="{c}"/>',
    "wave": '<g stroke="{c}" stroke-width="2.6" stroke-linecap="round">'
            '<line x1="5" y1="17" x2="5" y2="25"/><line x1="11" y1="11" x2="11" y2="31"/><line x1="17" y1="6" x2="17" y2="36"/>'
            '<line x1="23" y1="13" x2="23" y2="29"/><line x1="29" y1="8" x2="29" y2="34"/><line x1="35" y1="15" x2="35" y2="27"/>'
            '<line x1="41" y1="19" x2="41" y2="23"/></g>',
    "field": '<g fill="none" stroke="{c}" stroke-width="2.3" stroke-linecap="round">'
             '<path d="M4 36C14 34 20 26 24 18S34 6 40 5"/><path d="M4 28C12 27 16 21 19 15S27 5 32 4" opacity=".55"/>'
             '<path d="M12 38C21 37 27 31 31 24S38 13 42 12" opacity=".55"/></g>'
             '<circle cx="24" cy="18" r="3.4" fill="{c}"/>',
    "code": '<g fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
            '<rect x="3" y="5" width="38" height="32" rx="5"/><path d="M12 16l-5 5 5 5M32 16l5 5-5 5M25 13l-6 16"/></g>',
    "fed": '<g stroke="{c}" stroke-width="2" stroke-dasharray="3 3"><line x1="22" y1="13" x2="7" y2="31"/><line x1="22" y1="13" x2="22" y2="31"/><line x1="22" y1="13" x2="37" y2="31"/></g>'
           '<rect x="13" y="3" width="18" height="11" rx="3" fill="{c}"/>'
           '<g fill="#0d1117" stroke="{c}" stroke-width="2.2"><rect x="1" y="29" width="12" height="10" rx="2.5"/>'
           '<rect x="16" y="29" width="12" height="10" rx="2.5"/><rect x="31" y="29" width="12" height="10" rx="2.5"/></g>',
    "dice": '<rect x="4" y="4" width="34" height="34" rx="8" fill="none" stroke="{c}" stroke-width="2.4"/>'
            '<g fill="{c}"><circle cx="13" cy="13" r="3"/><circle cx="29" cy="13" r="3"/><circle cx="21" cy="21" r="3"/>'
            '<circle cx="13" cy="29" r="3"/><circle cx="29" cy="29" r="3"/></g>',
}


PREVIEWS = Path(__file__).resolve().parent / "previews"


def pill(x, y, text, size, solid=False):
    tw = MONO.width(text, size)
    w = tw + 2 * round(size * .9)
    fill = ACCENT_DEEP if solid else "none"
    stroke = ACCENT_DEEP if solid else BORDER
    out = (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{size * 2.15:.0f}" rx="{size * 1.07:.0f}" '
           f'fill="{fill}" stroke="{stroke}"/>'
           f'<path d="{MONO.path(text, x + w / 2, y + size * 1.45, size, anchor="middle")}" '
           f'fill="{TEXT if solid else ACCENT_SOFT}"/>')
    return out, w


def featured(p, n):
    w, h = 1200, 372
    iw, ih, pad = 520, 324, 24
    img = base64.b64encode((PREVIEWS / p["preview"]).read_bytes()).decode()
    body = [f'<defs><linearGradient id="edge" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{ACCENT}" stop-opacity=".18"/>'
            f'<stop offset=".55" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="pic"><rect x="{pad}" y="{pad}" width="{iw}" height="{ih}" rx="12"/></clipPath></defs>',
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="{PANEL}" stroke="{BORDER}"/>',
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#edge)"/>',
            f'<image href="data:image/jpeg;base64,{img}" x="{pad}" y="{pad}" width="{iw}" height="{ih}" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#pic)"/>',
            f'<rect x="{pad}" y="{pad}" width="{iw}" height="{ih}" rx="12" fill="none" stroke="{BORDER}"/>']
    x = pad + iw + 40
    right = w - 36
    label = f"0{n}  /  " + p["kind"]
    body.append(f'<path d="{MONO_BOLD.path(label, x, 62, 14, 3)}" fill="{ACCENT}"/>')
    if p["live"]:
        tw = MONO.width("live demo", 13)
        lx = right - tw - 34
        body.append(f'<rect x="{lx:.0f}" y="42" width="{tw + 34:.0f}" height="28" rx="14" fill="{ACCENT_DEEP}"/>')
        body.append(f'<circle cx="{lx + 14:.0f}" cy="56" r="4" fill="{ACCENT_SOFT}">'
                    f'<animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>')
        body.append(f'<path d="{MONO.path("live demo", lx + 24, 61, 13)}" fill="{TEXT}"/>')
    body.append(f'<path d="{DISPLAY_BOLD.path(p["title"], x - 2, 112, 40)}" fill="{TEXT}"/>')
    y = 150
    for line in DISPLAY.wrap(p["text"], 18, right - x):
        body.append(f'<path d="{DISPLAY.path(line, x, y, 18)}" fill="{MUTED}"/>')
        y += 26
    tile_w = (right - x - 2 * 12) / 3
    for k, (big, label) in enumerate(p["metrics"]):
        tx = x + k * (tile_w + 12)
        body.append(f'<rect x="{tx:.0f}" y="240" width="{tile_w:.0f}" height="70" rx="10" fill="{BG}" stroke="{BORDER}"/>')
        body.append(f'<path d="{DISPLAY_BOLD.path(big, tx + 16, 275, 24)}" fill="{ACCENT_SOFT}"/>')
        body.append(f'<path d="{MONO.path(label, tx + 16, 297, 11.5)}" fill="{MUTED}"/>')
    tx = x
    for tag in p["tags"]:
        out, pw = pill(tx, 324, tag, 12)
        body.append(out)
        tx += pw + 8
    save(p["file"], svg(w, h, "".join(body), p["title"]))


def card(p):
    w, h = 580, 196
    body = [f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{PANEL}" stroke="{BORDER}"/>',
            f'<rect x="1" y="22" width="3" height="40" rx="1.5" fill="{ACCENT}"/>',
            f'<g transform="translate(26 22) scale(.82)">{ICONS[p["icon"]].format(c=ACCENT)}</g>',
            f'<path d="{DISPLAY_SEMI.path(p["title"], 72, 50, 23)}" fill="{TEXT}"/>']
    tw = MONO.width(p["stat"], 12.5)
    body.append(f'<rect x="{w - 26 - tw - 24:.0f}" y="28" width="{tw + 24:.0f}" height="28" rx="14" '
                f'fill="{ACCENT}" fill-opacity=".14" stroke="{ACCENT}" stroke-opacity=".5"/>')
    body.append(f'<path d="{MONO.path(p["stat"], w - 26 - tw - 12, 47, 12.5)}" fill="{ACCENT_SOFT}"/>')
    y = 96
    for line in DISPLAY.wrap(p["text"], 16, w - 52)[:2]:
        body.append(f'<path d="{DISPLAY.path(line, 26, y, 16)}" fill="{MUTED}"/>')
        y += 23
    x = 26
    for tag in p["tags"]:
        out, pw = pill(x, 146, tag, 12)
        body.append(out)
        x += pw + 8
    save(p["file"], svg(w, h, "".join(body), p["title"]))


# ----------------------------------------------------------------- stack
def stack():
    w, row_h = 1200, 58
    h = 36 + row_h * len(STACK)
    body = [f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{PANEL}" stroke="{BORDER}"/>']
    for i, (label, items) in enumerate(STACK):
        y = 34 + i * row_h
        body.append(f'<path d="{MONO.path(label.upper(), 32, y + 24, 13, 2)}" fill="{MUTED}"/>')
        x = 230
        for j, item in enumerate(items):
            tw = MONO.width(item, 16)
            first = j == 0
            body.append(f'<rect x="{x}" y="{y}" width="{tw + 30:.0f}" height="36" rx="8" '
                        f'fill="{BG}" stroke="{ACCENT if first else BORDER}"/>')
            body.append(f'<path d="{MONO.path(item, x + 15, y + 24, 16)}" fill="{TEXT if first else MUTED}"/>')
            x += tw + 42
        if i < len(STACK) - 1:
            body.append(f'<rect x="32" y="{y + row_h - 11}" width="{w - 64}" height="1" fill="{BORDER}" opacity=".5"/>')
    save("stack.svg", svg(w, h, "".join(body), "tech stack"))


# ----------------------------------------------------------------- footer
def footer():
    w, h = 1200, 70
    text = "thanks for stopping by"
    tw = MONO.width(text, 14, 1)
    left, right = (w - tw) / 2 - 24, (w + tw) / 2 + 24
    body = [f"<defs>{GLOW}</defs>",
            f'<rect x="0" y="34" width="{left:.0f}" height="1" fill="{BORDER}"/>',
            f'<rect x="{right:.0f}" y="34" width="{w - right:.0f}" height="1" fill="{BORDER}"/>',
            f'<path d="{MONO.path(text, w / 2, 39, 14, 1, anchor="middle")}" fill="{DIM}"/>',
            f'<circle cy="34.5" r="3" fill="{ACCENT_SOFT}" filter="url(#glow)">'
            f'<animate attributeName="cx" values="0;{left:.0f}" dur="3s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.8;1" dur="3s" repeatCount="indefinite"/></circle>',
            f'<circle cy="34.5" r="3" fill="{ACCENT_SOFT}" filter="url(#glow)">'
            f'<animate attributeName="cx" values="{right:.0f};{w}" dur="3s" begin="1.5s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.2;.9;1" dur="3s" begin="1.5s" repeatCount="indefinite"/></circle>']
    save("footer.svg", svg(w, h, "".join(body), text))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    banner()
    for num, title in SECTIONS:
        section(num, title)
    for n, p in enumerate(FEATURED, 1):
        featured(p, n)
    for p in PROJECTS:
        card(p)
    stack()
    footer()
