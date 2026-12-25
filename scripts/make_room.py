"""Draw the room at the top of the profile, at night.

    python scripts/make_room.py

A quiet desk with a notebook training in the background.
"""

from kit import MONO, SANS, SLAB, math, random, save, text, typed

W, H, TABLE = 1200, 600, 474

NIGHT = dict(
    wall1="#5e2a2f", wall2="#53242b", name="#ffe9c4", sub="#f3c48c", wood="#5b2c1f", wood2="#421d18", edge="#8a4a30",
    sky1="#0e1b45", sky2="#4b4f98", hill1="#2b3270", hill2="#182052", cloth="#9e2a2c", cloth2="#8c2228", drop="#5f161d",
    cork="#94603a", line="#1f0c10", bulb="#ffd479", shade="#1b070d", shadeop=.4)

CSS = """
.let{animation:drop .7s cubic-bezier(.3,1.5,.5,1) both}
@keyframes drop{from{transform:translateY(-46px) rotate(-8deg);opacity:0}}
.tw{animation:tw 3.4s ease-in-out infinite alternate}@keyframes tw{from{opacity:1}to{opacity:.35}}
.shoot{animation:shoot 11s 3s linear infinite;opacity:0}
@keyframes shoot{0%{transform:translate(0,0);opacity:0}1%{opacity:1}6%{transform:translate(-150px,70px);opacity:0}100%{opacity:0}}
.lean{transform-origin:100% 100%;animation:lean 9s ease-in-out infinite}
@keyframes lean{0%,60%,100%{transform:rotate(0)}68%,84%{transform:rotate(-13deg)}90%{transform:rotate(2deg)}}
.puff{animation:puff 4.5s ease-out infinite}@keyframes puff{from{transform:translateY(0) scale(.5);opacity:.9}to{transform:translate(9px,-22px) scale(1.5);opacity:0}}
.st{animation:st 4.6s ease-in-out infinite}@keyframes st{0%{transform:translateY(12px);opacity:0}35%{opacity:.75}100%{transform:translateY(-22px);opacity:0}}
.ty{animation:ty 9s infinite both}@keyframes ty{0%{transform:scaleX(0)}10%,92%{transform:scaleX(1)}96%,100%{transform:scaleX(0)}}
.cur{animation:cur 1s steps(1) infinite}@keyframes cur{50%{opacity:0}}
.fl{transform-origin:50% 100%;animation:fl 1.1s ease-in-out infinite alternate}@keyframes fl{0%{transform:scale(1,.94) rotate(-4deg)}40%{transform:scale(.94,1.06) rotate(3deg)}100%{transform:scale(1.03,.98) rotate(-1deg)}}
.gl{animation:gl 3.2s ease-in-out infinite alternate}@keyframes gl{from{opacity:.8}to{opacity:1}}
.loss{stroke-dasharray:100;animation:loss 16s linear infinite}@keyframes loss{0%,14%{stroke-dashoffset:100;opacity:1}82%,94%{stroke-dashoffset:0;opacity:1}98%,99%{stroke-dashoffset:0;opacity:0}100%{stroke-dashoffset:100;opacity:0}}
.prog{transform-origin:0 50%;animation:prog 16s linear infinite}@keyframes prog{0%,14%{transform:scaleX(0);opacity:1}82%,94%{transform:scaleX(1);opacity:1}98%,99%{transform:scaleX(1);opacity:0}100%{transform:scaleX(0);opacity:0}}
.disc{transform-origin:center;animation:disc 3.4s linear infinite}@keyframes disc{to{transform:rotate(360deg)}}
.note{animation:note 4.8s ease-out infinite}@keyframes note{0%{transform:translate(0,14px) rotate(-8deg);opacity:0}25%{opacity:.9}100%{transform:translate(-12px,-66px) rotate(12deg);opacity:0}}
.vine{transform-origin:50% 0;animation:vine 5s ease-in-out infinite alternate}@keyframes vine{from{transform:rotate(-2.5deg)}to{transform:rotate(2.5deg)}}
""" + typed("ln", 3, .5, 16, "translateY(5px)")


def window(c):
    x, y, w, h = 536, 72, 208, 226
    o = [f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" rx="6" fill="{c["wood"]}"/>',
         f'<g clip-path="url(#pane)"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#sky)"/>']
    rnd = random.Random(4)
    for i in range(26):
        o.append(f'<circle class="tw" style="animation-delay:-{rnd.random()*6:.1f}s" cx="{x+rnd.random()*w:.0f}" '
                 f'cy="{y+rnd.random()*130:.0f}" r="{rnd.choice([1,1.4,2])}" fill="#fff6dc"/>')
    o.append('<path class="shoot" d="M735 88l34-16" stroke="#fff6dc" stroke-width="2.5" stroke-linecap="round"/>')
    o.append('<circle cx="690" cy="122" r="27" fill="#ffeab8"/><circle cx="679" cy="115" r="24" fill="#18265a"/>')
    o.append(f'<path d="M536 236q50-44 104-16t104-20v110H536z" fill="{c["hill1"]}"/>'
             f'<path d="M536 268q60-34 120-6t88-10v60H536z" fill="{c["hill2"]}"/>')
    lit = "#ffd479"
    for bx, bh in ((556, 42), (580, 60), (606, 34), (678, 52), (704, 38)):
        o.append(f'<rect x="{bx}" y="{298-bh}" width="22" height="{bh}" fill="{c["line"]}" opacity=".62"/>')
        for k in range(bh // 14):
            for dx in (4, 12):
                if (bx + k * 3 + dx) % 5:
                    o.append(f'<rect class="tw" style="animation-delay:-{(bx*k+dx)%9}s;animation-duration:{6+dx%5}s" '
                             f'x="{bx+dx}" y="{303-bh+k*13}" width="5" height="6" fill="{lit}"/>')
    o.append('</g>')
    o.append(f'<path d="M{x+w/2} {y}v{h}M{x} {y+h/2}h{w}" stroke="{c["wood"]}" stroke-width="8"/>'
             f'<path d="M{x-14} {y-11}h{w+28}" stroke="{c["edge"]}" stroke-width="5"/>'
             f'<rect x="{x-26}" y="{y+h+8}" width="{w+52}" height="14" rx="3" fill="{c["edge"]}"/>')
    return "".join(o)


def bulbs(c):
    o, y0 = [], 10
    for i in range(6):
        x0, x1 = i * 200, (i + 1) * 200
        o.append(f'<path d="M{x0} {y0}Q{x0+100} 62 {x1} {y0}" fill="none" stroke="{c["line"]}" stroke-width="2.5"/>')
        for k, t in enumerate((.17, .39, .61, .83)):
            bx, by = x0 + 200 * t, y0 + 2 * t * (1 - t) * 52
            halo = f'<circle cx="{bx:.0f}" cy="{by+10:.0f}" r="21" fill="url(#halo)"/>'
            o.append(f'<g class="tw" style="animation-delay:-{(i*4+k)*1.3%6.8:.1f}s">{halo}'
                     f'<ellipse cx="{bx:.0f}" cy="{by+10:.0f}" rx="6" ry="8" fill="{c["bulb"]}"/></g>'
                     f'<rect x="{bx-3.5:.0f}" y="{by-1:.0f}" width="7" height="5" fill="{c["line"]}"/>')
    return "".join(o)


def monitor(c):
    """A small wall screen with a notebook that is busy training."""
    o = [f'<rect x="780" y="70" width="142" height="146" rx="7" fill="{c["edge"]}"/>'
         '<rect x="787" y="77" width="128" height="132" rx="3" fill="#22151f"/><path d="M787 80a3 3 0 0 1 3-3h122a3 3 0 0 1 3 3v14H787z" fill="#4a2f3a"/>'
         '<circle class="tw" cx="906" cy="85.500" r="3.600" fill="#ffb454"/><path d="M794 85.500h46" stroke="#f3c48c" stroke-width="4" stroke-linecap="round"/>']
    lines = [(("for", "#ff9a7a"), (" x ", "#ffe9c4"), ("in", "#ff9a7a"), (" data:", "#ffe9c4")),
             (("  loss", "#ffd479"), (" = ", "#ffe9c4"), ("f", "#8fd6c4"), ("(x)", "#ffe9c4")),
             (("  loss", "#ffd479"), (".backward()", "#8fd6c4"))]
    adv = MONO.width("0", 12.6)
    for i, parts in enumerate(lines):
        x, seg = 793, ""
        for t, col in parts:
            seg += text(MONO, t, x, 109 + i * 16, 12.6, col)
            x += len(t) * adv
        o.append(f'<g class="ln{i}">{seg}</g>')
    pts = [(798 + t * 1.07, 153 + 34 * (1 - math.exp(-t / 26)) + 2.4 * math.sin(t * .9) * math.exp(-t / 60)) for t in range(0, 101, 4)]
    o.append('<path d="M795 149v43h113" fill="none" stroke="#7a5560" stroke-width="2"/>'
             f'<path class="loss" pathLength="100" d="M{"L".join(f"{x:.0f} {y:.1f}" for x, y in pts)}" fill="none" stroke="#ffb454" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>'
             '<rect x="795" y="198" width="113" height="5" rx="2.500" fill="#4a2f3a"/><rect class="prog" x="795" y="198" width="113" height="5" rx="2.500" fill="#ffb454"/>')
    return "".join(o)


NODES = [(964, 106), (1008, 90), (1062, 110), (1120, 94), (974, 160), (1034, 152), (1088, 164), (1128, 142)]
EDGES = [(0, 1), (0, 4), (1, 2), (1, 5), (4, 5), (5, 2), (2, 3), (5, 6), (3, 7), (6, 7)]
LEVEL = [0, 1, 2, 3, 1, 2, 3, 4]   # steps from the first node
GNN_LOOP, HOP = 8, 14              # seconds per run, and the share (%) one message step takes


def gnn_css():
    """Messages leave each node in turn; a node lights up when they arrive."""
    css = ""
    for i, (a, b) in enumerate(EDGES):
        t = 4 + LEVEL[a] * HOP
        dx, dy = NODES[b][0] - NODES[a][0], NODES[b][1] - NODES[a][1]
        css += (f".m{i}{{opacity:0;animation:m{i} {GNN_LOOP}s linear infinite}}@keyframes m{i}{{0%,{t}%{{transform:none;opacity:0}}{t+1}%{{opacity:1}}"
                f"{t+HOP-1}%{{opacity:1}}{t+HOP}%,100%{{transform:translate({dx}px,{dy}px);opacity:0}}}}\n")
    for lv in range(5):
        t = 3 + lv * HOP
        css += (f".n{lv}{{transform-origin:center;animation:n{lv} {GNN_LOOP}s ease-out infinite}}@keyframes n{lv}{{0%,{t}%{{opacity:0;transform:scale(.4)}}"
                f"{t+3}%{{opacity:1;transform:scale(1.35)}}{t+8}%,90%{{opacity:1;transform:none}}97%,100%{{opacity:0;transform:none}}}}\n")
    return css


def board(c):
    """The string board, running as a small graph neural network."""
    o = [f'<rect x="936" y="66" width="216" height="126" rx="4" fill="{c["wood"]}"/><rect x="944" y="74" width="200" height="110" fill="{c["cork"]}"/>']
    for a, b in EDGES:
        o.append(f'<path d="M{NODES[a][0]} {NODES[a][1]}L{NODES[b][0]} {NODES[b][1]}" stroke="#d8332f" stroke-width="2.4"/>')
    for i, (x, y) in enumerate(NODES):
        o.append(f'<rect x="{x-11}" y="{y-11}" width="22" height="22" fill="#fff6e2" transform="rotate({(i*37)%13-6} {x} {y})"/>')
    for i, (a, _) in enumerate(EDGES):
        o.append(f'<g class="m{i}"><circle cx="{NODES[a][0]}" cy="{NODES[a][1]}" r="8" fill="#ffd479" opacity=".4"/><circle cx="{NODES[a][0]}" cy="{NODES[a][1]}" r="4" fill="#fff3c0"/></g>')
    for i, (x, y) in enumerate(NODES):
        lit = "#d8332f" if i in (2, 6) else "#2f9fa8"
        o.append(f'<circle cx="{x}" cy="{y}" r="5.500" fill="#8d7a66"/>'
                 f'<g class="n{LEVEL[i]}"><circle cx="{x}" cy="{y}" r="11" fill="{lit}" opacity=".3"/><circle cx="{x}" cy="{y}" r="6.500" fill="{lit}"/></g>')
    return "".join(o)


ROLE, ROLE_LOOP = "AI engineering student", 14


def role_css():
    """Type the line one letter at a time, hold it, then start again."""
    step, first, css = .8, 6, ""
    adv = [0] + SANS.advances(ROLE, 32)
    caret = "0%{transform:none}"
    for i in range(len(ROLE)):
        t = first + i * step
        css += f".r{i}{{animation:r{i} {ROLE_LOOP}s step-end infinite}}@keyframes r{i}{{0%{{opacity:0}}{t:.1f}%{{opacity:1}}97%{{opacity:0}}}}\n"
        caret += f"{t:.1f}%{{transform:translateX({adv[i+1]:.1f}px)}}"
    return css + (f".caret{{animation:caret {ROLE_LOOP}s step-end infinite}}@keyframes caret{{{caret}97%{{transform:none}}}}\n"
                  f"@media (prefers-reduced-motion:reduce){{.caret{{opacity:0}}}}\n")


def role(c):
    x, y, o = 66, 334, []
    for i, ch in enumerate(ROLE):
        if ch != " ":
            o.append(f'<g class="r{i}">{text(SANS, ch, x, y, 32, c["sub"])}</g>')
        x += SANS.width(ch, 32)
    return "".join(o) + f'<g class="caret"><rect class="cur" x="70" y="308" width="3.500" height="32" fill="{c["bulb"]}"/></g>'


def shelf(c):
    o = [f'<path d="M812 310v22M1130 310v22" stroke="{c["wood2"]}" stroke-width="9"/><rect x="782" y="298" width="374" height="14" rx="3" fill="{c["edge"]}"/>']
    books = [(24, 68, "#1f6f78"), (18, 58, "#f2c14e"), (28, 74, "#7b1e2b"), (16, 62, "#e9dcc3"), (24, 70, "#274b8a"), (20, 54, "#e2703a"), (26, 66, "#2f5a3f")]
    x = 796
    for i, (w, h, col) in enumerate(books):
        cls = ' class="lean"' if i == 6 else ""
        o.append(f'<g{cls}><rect x="{x}" y="{298-h}" width="{w}" height="{h}" rx="2" fill="{col}"/>'
                 f'<path d="M{x+3} {298-h+12}h{w-6}M{x+3} {298-14}h{w-6}" stroke="#ffe3a3" stroke-width="2.4" opacity=".85"/>'
                 f'<rect x="{x+w-5}" y="{298-h}" width="5" height="{h}" fill="#000" opacity=".16"/></g>')
        x += w + 2
    # factory under glass
    o.append('<g transform="translate(1064 0)"><path d="M-36 298v-34a36 36 0 0 1 72 0v34z" fill="#bfe6ea" opacity=".34"/>'
             '<path d="M-24 290v-22l15 9v-9l15 9v-9l15 9v13z" fill="#e2703a"/><rect x="11" y="248" width="8" height="28" fill="#c8392f"/>'
             '<path d="M-18 282h6M-6 282h6M6 282h6" stroke="#ffe27a" stroke-width="5"/>'
             + "".join(f'<circle class="puff" style="animation-delay:-{d}s" cx="15" cy="246" r="5" fill="#fff"/>' for d in (0, 1.5, 3))
             + f'<path d="M-25 262a26 26 0 0 1 14-20" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
             f'<rect x="-42" y="289" width="84" height="10" rx="3" fill="{c["wood2"]}"/></g>')
    return "".join(o)


def table_left(c):
    # two books with a candle on top
    o = ['<rect x="92" y="462" width="138" height="22" rx="3" fill="#1f6f78"/><rect x="98" y="466" width="132" height="14" fill="#f6e6c4"/><rect x="104" y="442" width="116" height="20" rx="3" fill="#d8843a"/><rect x="104" y="446" width="110" height="12" fill="#f6e6c4"/>',
         f'<circle class="gl" cx="160" cy="386" r="74" fill="url(#warm)"/>',
         '<ellipse cx="160" cy="441" rx="30" ry="5" fill="#c79a3a"/><path d="M144 402h32v38h-32z" fill="#fff0d2"/><path d="M168 402h8v38h-8z" fill="#dcb987" opacity=".6"/><path d="M160 403v-8" stroke="#2a1010" stroke-width="2.6"/>'
         '<path class="fl" d="M160 362q12 18 8 27a8.500 8.500 0 0 1-16 0q-4-10 8-27z" fill="#ffb52e"/><path class="fl" style="animation-delay:-.4s" d="M160 376q6 9 3 14a4 4 0 0 1-6 0q-2-5 3-14z" fill="#fff3c0"/>']
    o.append('<g transform="translate(-616 -8)">')
    # record player
    o.append(f'<ellipse cx="962" cy="559" rx="104" ry="7" fill="{c["line"]}" opacity=".3"/>'
             '<path d="M884 502h156l18 42H866z" fill="#8c4a26"/><path d="M866 544h192v13H866z" fill="#5c2c18"/><circle cx="880" cy="551" r="3" fill="#f2c14e"/>'
             '<g transform="translate(948 523) scale(1 .29)"><circle r="64" fill="#17121a"/><g fill="none" stroke="#4a4250" stroke-width="1.6"><circle r="55"/><circle r="46"/><circle r="37"/></g>'
             '<g class="disc"><circle r="64" fill="#fff" opacity="0"/><path d="M0 0L-20-60A64 64 0 0 1 12-62zM0 0L20 60A64 64 0 0 1-12 62z" fill="#fff" opacity=".17"/><circle r="24" fill="#f2c14e"/><path d="M0-24A24 24 0 0 1 24 0H0z" fill="#d8432f"/></g></g>'
             '<circle cx="948" cy="523" r="2.500" fill="#fff"/>'
             '<path d="M1030 511l-8 16l-32 1" fill="none" stroke="#e6e3dc" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><ellipse cx="1030" cy="511" rx="8" ry="5" fill="#e6e3dc"/>')
    note = "M0 0a6 4.500 0 1 1-1-3V-24l15-4V-6a6 4.500 0 1 1-3-3V-20l-9 2.500V0z"
    for i, (x, y) in enumerate(((906, 494), (938, 488))):
        o.append(f'<g class="note" style="animation-delay:-{i*2.4}s"><g transform="translate({x} {y})"><path d="{note}" fill="{c["name"]}"/></g></g>')
    o.append('</g>')
    # coffee
    for i, d in enumerate((0, -1.5, -3)):
        o.append(f'<path class="st" style="animation-delay:{d}s" d="M{503+i*11} 436q-7-9 0-18t0-18" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" opacity=".55"/>')
    o.append('<path d="M534 456a13 12 0 0 1 0 25" fill="none" stroke="#fff3dc" stroke-width="7"/><path d="M490 444h47v32a15 15 0 0 1-15 14h-17a15 15 0 0 1-15-14z" fill="#fff3dc"/>'
             '<path d="M525 444h12v32a15 15 0 0 1-12 14z" fill="#d9b98d" opacity=".6"/><ellipse cx="513.500" cy="445" rx="23.500" ry="5.500" fill="#4a2414"/>')
    return "".join(o)


def computer(c):
    o = ['<path d="M604 462h92l10 22H594z" fill="#c9b896"/><rect x="566" y="334" width="168" height="132" rx="13" fill="#eadbb9"/>'
         '<rect x="720" y="340" width="14" height="122" rx="7" fill="#000" opacity=".12"/><rect x="580" y="347" width="140" height="98" rx="9" fill="#1b1238"/>'
         '<circle cx="714" cy="456" r="3.6" fill="#7df0b2"/><path d="M584 456h38" stroke="#b7a37c" stroke-width="4"/>']
    rows = [(0, [(26, "#ff8ad1"), (44, "#c9b6ff")]), (10, [(34, "#7df0b2"), (30, "#fff3dc")]), (20, [(50, "#c9b6ff"), (18, "#ffd479")]),
            (20, [(24, "#fff3dc"), (38, "#7df0b2")]), (10, [(40, "#ff8ad1"), (22, "#ffd479")])]
    for i, (ind, parts) in enumerate(rows):
        x, seg = 591 + ind, []
        for w, col in parts:
            seg.append(f'<rect x="{x}" y="{360+i*15}" width="{w}" height="6" rx="3" fill="{col}"/>')
            x += w + 7
        o.append(f'<g class="ty" style="transform-origin:0 50%;animation-delay:{i*.9}s">{"".join(seg)}</g>')
    o.append('<rect class="cur" x="591" y="432" width="8" height="8" fill="#fff"/>')
    o.append('<path d="M578 492h146l12 22H566z" fill="#eadbb9"/><path d="M566 514h170v5H566z" fill="#a8956c"/>'
             '<path d="M584 498h134M581 503.500h140M578 509h146" stroke="#9c8a66" stroke-width="3.4" stroke-dasharray="8 3"/>')
    return "".join(o)


def corner(c):
    """A plant hanging off the shelf, a lit lamp and a spiral notebook."""
    o = []
    for i, (d, leaves) in enumerate((("M1128 300q-16 26-6 52t-4 40", [(1118, 322), (1123, 344), (1119, 366), (1118, 388)]),
                                     ("M1138 300q14 20 8 44t4 28", [(1146, 318), (1147, 340), (1148, 362)]))):
        o.append(f'<g class="vine" style="animation-delay:-{i*2}s"><path d="{d}" fill="none" stroke="#2f6b45" stroke-width="3"/>'
                 + "".join(f'<path d="M{x} {y}q-15-9-17 5q9 9 17-5z" fill="#4f9a5f"/><path d="M{x} {y+7}q15-9 17 5q-9 9-17-5z" fill="#3b8150"/>' for x, y in leaves) + '</g>')
    o.append('<path d="M1112 268h42l-6 31h-30z" fill="#fff3dc"/><path d="M1142 268h12l-6 31h-10z" fill="#000" opacity=".13"/>'
             '<path d="M1132 270q-26-8-22-30q20 4 22 30zM1132 270q-4-28 8-40q14 18-8 40zM1134 270q8-22 28-20q-4 20-28 20z" fill="#4f9a5f"/>')
    # lamp
    o.append('<circle class="gl" cx="1000" cy="412" r="170" fill="url(#warm)"/><ellipse cx="1000" cy="494" rx="150" ry="20" fill="#ffcf7a" opacity=".22"/>'
             '<path d="M996 404h8v80h-8z" fill="#8c5a2a"/><ellipse cx="1000" cy="487" rx="36" ry="7" fill="#8c5a2a"/><ellipse cx="1000" cy="484" rx="36" ry="7" fill="#c88b45"/>'
             '<path d="M970 344h60l26 66H944z" fill="#ffd98a"/><path d="M1012 344h18l26 66h-26z" fill="#f0a64a" opacity=".55"/><path d="M944 410h112v5H944z" fill="#d8843a"/><path d="M970 341h60v5h-60z" fill="#d8843a"/>')
    # spiral notebook, with a pencil lying next to it
    o.append(f'<path d="M892 558h206l8 6H886z" fill="{c["line"]}" opacity=".3"/>'
             '<path d="M906 505h178l18 54H888z" fill="#1f6f78"/>'
             '<path d="M911 505h80l-1 50H895zM999 505h80l16 50h-95z" fill="#fff3dc"/><path d="M982 505h9l-1 50h-11zM999 505h9l3 50h-11z" fill="#d9b98d" opacity=".55"/>'
             '<path d="M918 515h54M915 524h58M912 533h46M909 542h61M1019 515h52M1021 524h55M1022 533h38" fill="none" stroke="#b5673a" stroke-width="2.6" stroke-linecap="round"/>'
             + "".join(f'<path d="M{986-i*.3:.1f} {y}q{9+i*.3:.1f}-8 {18+i*.6:.1f} 0" fill="none" stroke="#4a2414" stroke-width="5" stroke-linecap="round"/>'
                       f'<path d="M{986-i*.3:.1f} {y}q{9+i*.3:.1f}-8 {18+i*.6:.1f} 0" fill="none" stroke="#eef1f3" stroke-width="2.6" stroke-linecap="round"/>'
                       for i, y in enumerate((514, 523, 532, 541, 550)))
             + f'<path d="M1118 557l38-46" stroke="{c["line"]}" stroke-width="7" opacity=".3"/>'
             '<path d="M1112 554l3-12l7 6z" fill="#f6dcae"/><path d="M1112 554l1.200-5l3 2.500z" fill="#2a1010"/><path d="M1115 542l32-39l7 6l-32 39z" fill="#f2b33d"/><path d="M1118.500 545l32-39l3.500 3l-32 39z" fill="#000" opacity=".14"/><path d="M1147 503l5-6l7 6l-5 6z" fill="#d8432f"/>')
    return "".join(o)


def room(name, c):
    b = [f'<rect width="{W}" height="{H}" fill="{c["wall1"]}"/>']
    b += [f'<rect x="{x}" width="40" height="{TABLE}" fill="{c["wall2"]}"/>' for x in range(20, W, 80)]
    b.append(f'<rect width="{W}" height="{TABLE}" fill="url(#lamp)"/>')
    # flat shadows, light from the upper left
    b.append(f'<g fill="{c["shade"]}" opacity="{c["shadeop"]}"><path d="M534 76h236v254H534zM790 80h142v146H790zM946 76h216v126H946zM792 308h374v18H792z"/></g>')
    b += [bulbs(c), window(c), monitor(c), board(c), shelf(c)]
    x, i = 62, 0
    for word, y in (("Nada", 184), ("Essam", 286)):
        x = 62
        for ch in word:
            b.append(f'<g class="let" style="animation-delay:{i*.07:.2f}s">{text(SLAB, ch, x, y, 112, c["name"])}</g>')
            x += SLAB.width(ch, 112) - 1
            i += 1
    b.append(role(c))
    b.append(f'<rect y="{TABLE}" width="{W}" height="{H-TABLE}" fill="{c["cloth"]}"/>')
    b += [f'<path d="M{600+(x-600)*.86:.0f} {TABLE}L{x} {H-26}h50L{600+(x+50-600)*.86:.0f} {TABLE}z" fill="{c["cloth2"]}"/>' for x in range(-140, 1340, 100)]
    b.append(f'<rect y="{H-26}" width="{W}" height="26" fill="{c["drop"]}"/><rect y="{H-29}" width="{W}" height="4" fill="#fff" opacity=".2"/>')
    b.append(f'<g fill="{c["line"]}" opacity=".28"><ellipse cx="172" cy="486" rx="84" ry="7"/><ellipse cx="524" cy="490" rx="36" ry="7"/><ellipse cx="660" cy="517" rx="98" ry="8"/></g>')
    b += [table_left(c), computer(c), corner(c)]
    defs = (f'<clipPath id="pane"><rect x="536" y="72" width="208" height="226"/></clipPath>'
            f'<linearGradient id="sky" x2="0" y2="1"><stop stop-color="{c["sky1"]}"/><stop offset="1" stop-color="{c["sky2"]}"/></linearGradient>'
            '<radialGradient id="halo"><stop stop-color="#ffcf6b" stop-opacity=".6"/><stop offset="1" stop-color="#ffcf6b" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="lamp" cx=".5" cy="0" r=".75"><stop stop-color="#ffb454" stop-opacity=".34"/><stop offset="1" stop-color="#ffb454" stop-opacity="0"/></radialGradient>'
f'<radialGradient id="warm"><stop stop-color="#ffc766" stop-opacity=".62"/><stop offset="1" stop-color="#ffc766" stop-opacity="0"/></radialGradient>')
    save(name, W, H, "Nada Essam, AI engineering student. A cosy room with a notebook training on the wall, a record playing and coffee on the table.", CSS + gnn_css() + role_css(), "".join(b), defs)


if __name__ == "__main__":
    room("room.svg", NIGHT)
