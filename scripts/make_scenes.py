"""Draw one moving scene per project, each in its own style.

    python scripts/make_scenes.py

The scenes explain the idea of a project; they are illustrations, not plots of results.
"""

from kit import ARAB, DIN, ITALIC, MONO, SANS, SERIF, SLAB, TYPE, arabic, math, random, save, text, typed

W, H = 600, 340


def patchvesselnet():
    cx, cy, R, s = 410, 170, 146, 44
    rnd = random.Random(11)
    tiles, k = [], 0
    hot = {(3, 2): "#e8201f", (4, 2): "#ff7a1a", (3, 3): "#ff7a1a", (2, 2): "#ffd21f", (4, 3): "#ffd21f", (5, 4): "#ff7a1a", (4, 4): "#ffd21f", (1, 4): "#5fd48a", (2, 4): "#5fd48a", (5, 1): "#5fd48a", (1, 1): "#2f9fd0", (2, 1): "#5fd48a"}
    x0, y0 = cx - 3.5 * s, cy - 3.5 * s
    for r in range(7):
        for c in range(7):
            x, y = x0 + c * s, y0 + r * s
            if math.hypot(x + s / 2 - cx, y + s / 2 - cy) < R - 6:
                col = hot.get((c, r), "#2453a8")
                op = .62 if (c, r) in hot else .3
                tiles.append(f'<rect class="t" style="animation-delay:{(r*7+c)*.09:.2f}s" x="{x+1:.0f}" y="{y+1:.0f}" width="{s-2}" height="{s-2}" fill="{col}" fill-opacity="{op}"/>')
    vessels = ('M292 164C318 104 372 70 446 78M292 164C316 226 370 268 452 262M318 122C346 128 372 118 398 132S452 150 470 142'
               'M322 212C350 200 384 214 412 200S462 196 486 208M372 86C392 100 424 102 442 118M372 252C396 236 424 240 448 226')
    thin = 'M398 132q16-18 34-14M412 200q14 20 34 18M350 126q6 18 24 24M352 204q8-14 26-18M446 78q26 8 44 30M452 262q24-8 40-26'
    css = (".t{animation:t 11s both infinite}@keyframes t{0%,4%{opacity:0}9%,84%{opacity:1}92%,100%{opacity:0}}"
           ".bar{animation:bar 11s linear infinite}@keyframes bar{0%{transform:translateY(0);opacity:0}4%{opacity:1}42%{transform:translateY(296px);opacity:1}46%,100%{transform:translateY(296px);opacity:0}}"
           ".v{stroke-dasharray:3 9;animation:v 1.6s linear infinite}@keyframes v{to{stroke-dashoffset:-24}}")
    body = (f'<rect width="{W}" height="{H}" fill="#130a10"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="#df6a34"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#g)"/>'
            f'<g clip-path="url(#eye)"><path d="{vessels}" fill="none" stroke="#8a1a1c" stroke-width="6" stroke-linecap="round"/><path d="{thin}" fill="none" stroke="#8a1a1c" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path class="v" d="{vessels}" fill="none" stroke="#ff9a6b" stroke-width="2.4" stroke-linecap="round"/>'
            f'<circle cx="294" cy="165" r="22" fill="#ffd792"/><circle cx="438" cy="172" r="16" fill="#8f2f1b" opacity=".6"/>'
            + "".join(f'<circle cx="{370+rnd.random()*110:.0f}" cy="{110+rnd.random()*120:.0f}" r="{2+rnd.random()*3:.1f}" fill="#6b0f12"/>' for _ in range(12))
            + "".join(tiles) + '<rect class="bar" x="260" y="20" width="300" height="3" fill="#fff"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="{R+7}" fill="none" stroke="#ffe3cf" stroke-width="2" stroke-dasharray="2 10"/>'
            + text(SERIF, "Patch", 32, 86, 44, "#fff1e6") + text(SERIF, "Vessel", 32, 134, 44, "#ff8a4f") + text(SERIF, "Net", 32, 182, 44, "#fff1e6")
            + text(SANS, "Where in the eye", 33, 274, 23, "#dcb9aa") + text(SANS, "is the disease?", 33, 303, 23, "#dcb9aa"))
    save("scenes/patchvesselnet.svg", W, H, "PatchVesselNet: a retina scanned patch by patch into a heatmap", css, body,
         f'<clipPath id="eye"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath><radialGradient id="g"><stop offset=".5" stop-color="#54120f" stop-opacity="0"/><stop offset="1" stop-color="#54120f" stop-opacity=".75"/></radialGradient>')


def fedkg():
    fac = [(28, "#e4573d", "#b83d2a"), (170, "#f0b429", "#c78d12"), (312, "#1f7a8c", "#155c6b"), (454, "#5b4b8a", "#43366b")]
    hub, css, b = (420, 92), "", [f'<rect width="{W}" height="{H}" fill="#cfe9ea"/><circle cx="420" cy="92" r="150" fill="#dff2f1"/><path d="M0 268q150-36 300-8t300-12v92H0z" fill="#9fcfc4"/><rect y="306" width="{W}" height="34" fill="#23404a"/><path d="M0 323h600" stroke="#fff" stroke-width="3" stroke-dasharray="22 18" opacity=".6"/>']
    for i, (x, col, dark) in enumerate(fac):
        sx, sy = x + 59, 206
        path = f"M{sx} {sy}C{sx} 168 {hub[0]-(hub[0]-sx)*.4:.0f} 172 {hub[0]} {hub[1]}"
        b.append(f'<path d="{path}" fill="none" stroke="#23404a" stroke-width="2.5" stroke-dasharray="3 8" stroke-linecap="round" opacity=".55"/>')
        css += (f'.u{i}{{offset-path:path("{path}");offset-rotate:0deg;animation:up 6s {i*.22}s ease-in-out infinite both}}'
                f'.d{i}{{offset-path:path("{path}");offset-rotate:0deg;animation:dn 6s {i*.1}s ease-in-out infinite both}}')
        for j in range(3):
            b.append(f'<circle class="sm" style="animation-delay:-{j*1.4+i*.6:.1f}s" cx="{x+98}" cy="204" r="8" fill="#fff"/>')
        b.append(f'<rect x="{x+89}" y="206" width="17" height="60" fill="{dark}"/><rect x="{x+86}" y="204" width="23" height="7" fill="{dark}"/>'
                 f'<path d="M{x} 306v-66l30 20v-20l30 20v-20l30 20h28v46z" fill="{col}"/><path d="M{x+100} 260h18v46h-18z" fill="{dark}"/>'
                 f'<g fill="#fff3cf"><rect x="{x+10}" y="272" width="14" height="13"/><rect x="{x+76}" y="272" width="14" height="13"/></g>'
                 f'<path d="M{x+42} 281v-6a8 8 0 0 1 16 0v6" fill="none" stroke="#fff" stroke-width="4"/><rect x="{x+37}" y="280" width="26" height="19" rx="4" fill="#fff"/><circle cx="{x+50}" cy="289" r="3" fill="{dark}"/>')
    b.append('<g class="hub"><circle cx="420" cy="92" r="42" fill="#23404a"/></g><circle cx="420" cy="92" r="42" fill="#23404a"/>'
             '<path d="M420 70L441 84L434 110L406 110L399 84zM420 70L434 110M441 84L406 110M399 84L434 110" fill="none" stroke="#7fd6c8" stroke-width="2.4"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#ffe9a8"/>' for x, y in ((420, 70), (441, 84), (434, 110), (406, 110), (399, 84))))
    for i, (_, col, _d) in enumerate(fac):
        b.append(f'<rect class="u{i}" x="-9" y="-9" width="18" height="18" rx="5" fill="{col}" stroke="#fff" stroke-width="3"/><circle class="d{i}" r="8" fill="#23404a" stroke="#7fd6c8" stroke-width="4"/>')
    css += ("[class^=u],[class^=d]{transform-box:border-box}@keyframes up{0%{offset-distance:0%;opacity:0}6%{opacity:1}36%{offset-distance:88%;opacity:1}42%,100%{offset-distance:100%;opacity:0}}"
            "@keyframes dn{0%,50%{offset-distance:100%;opacity:0}58%{opacity:1}88%{offset-distance:12%;opacity:1}94%,100%{offset-distance:0%;opacity:0}}"
            ".hub{transform-origin:center;opacity:.25;animation:hub 6s infinite}@keyframes hub{0%,40%{transform:scale(1)}48%{transform:scale(1.35)}60%,100%{transform:scale(1)}}"
            ".sm{animation:sm 4.2s ease-out infinite}@keyframes sm{from{transform:translateY(0);opacity:.95}to{transform:translate(16px,-40px);opacity:0}}"
            "@media (prefers-reduced-motion:reduce){[class^=u]{offset-distance:45%}[class^=d]{opacity:0}.sm{opacity:.6}}")
    b.append(text(DIN, "FedKG-Maint", 30, 66, 44, "#23404a") + text(SANS, "The data stays home.", 31, 104, 22, "#2f5a64") + text(SANS, "The learning travels.", 31, 132, 22, "#2f5a64"))
    save("scenes/fedkg.svg", W, H, "FedKG-Maint: four factories share model updates, never data", css, "".join(b))


def asr():
    b = [f'<rect width="{W}" height="{H}" fill="#04352c"/><circle cx="300" cy="150" r="190" fill="#07463a"/><circle cx="300" cy="150" r="120" fill="#0a5747"/>']
    for i in range(46):
        env = math.exp(-((i - 22.5) / 13) ** 2)
        h = 12 + 104 * env * (.45 + .55 * abs(math.sin(i * 1.7) * math.cos(i * .6)))
        b.append(f'<rect class="w" style="animation-delay:-{(i*.137)%1.9:.2f}s;animation-duration:{.8+(i*7%5)*.16:.2f}s" x="{26+i*12}" y="{150-h/2:.0f}" width="6.500" height="{h:.0f}" rx="3.2" fill="{"#ffd36b" if 15 < i < 30 else "#5fe0a8"}"/>')
    said, wrote = "ولد الكلب منذ شهرين", "ولذ الكلب منض شهرين"
    v = arabic(wrote)
    b.append(text(SANS, "Arabic ASR", 30, 54, 36, "#eafff4"))
    b.append(text(SANS, "said", 34, 257, 20, "#8fcdb6") + text(ARAB, arabic(said), 566, 259, 34, "#a9dcc8", "end"))
    b.append(text(SANS, "heard", 34, 309, 20, "#8fcdb6"))
    x, size, n = 566 - ARAB.width(v, 40), 40, len(v)
    wrong = {n - 1 - i for i, (p, q) in enumerate(zip(said, wrote)) if p != q}
    for i, ch in enumerate(v):
        if ch != " ":
            b.append(f'<g class="l{n-1-i}">{text(ARAB, ch, x, 312, size, "#ff9d6b" if i in wrong else "#ffffff")}</g>')
        x += ARAB.width(ch, size)
    css = (".w{transform-origin:center;animation:w 1s ease-in-out infinite alternate}@keyframes w{from{transform:scaleY(.22)}to{transform:scaleY(1)}}"
           + typed("l", n, .2, 9, "translateY(8px)"))
    save("scenes/arabic-asr.svg", W, H, "Arabic ASR: a sentence from the test set, as said and as the model heard it", css, "".join(b))


def dice():
    # isometric board
    n, tw, th, ox, oy = 6, 38, 20, 358, 78
    P = lambda c, r: (ox + (c - r) * tw, oy + (c + r) * th)
    pal = ["#ffd166", "#fff4dc", "#ff7f5c", "#2ec4b6"]
    b = [f'<rect width="{W}" height="{H}" fill="#127a94"/><path d="M0 60q50-22 100 0t100 0t100 0t100 0t100 0t100 0t100 0v280H0z" fill="#0f6c86" class="sea"/><path d="M-60 200q50-22 100 0t100 0t100 0t100 0t100 0t100 0t100 0v140H-60z" fill="#0c5c75" class="sea" style="animation-delay:-3s"/>']
    a, bb, c, d = P(0, 0), P(n, 0), P(n, n), P(0, n)
    b.append(f'<g class="isl"><path d="M{d[0]} {d[1]}L{c[0]} {c[1]}L{bb[0]} {bb[1]}v14L{c[0]} {c[1]+14}L{d[0]} {d[1]+14}z" fill="#7a4420"/><path d="M{c[0]} {c[1]}L{bb[0]} {bb[1]}v14L{c[0]} {c[1]+14}z" fill="#5c3116"/>')
    for r in range(n):
        for k in range(n):
            q = [P(k, r), P(k + 1, r), P(k + 1, r + 1), P(k, r + 1)]
            b.append(f'<path d="M{"L".join(f"{x} {y}" for x, y in q)}z" fill="{pal[(k+r*2+r//2)%4]}"/>')
    ctr = lambda k, r: (P(k, r)[0], P(k, r)[1] + th)
    s1, s2, s3, s4 = ctr(4, 0), ctr(3, 2), ctr(4, 3), ctr(3, 5)
    b.append(f'<path d="M{s1[0]} {s1[1]}C{s1[0]-90} {s1[1]+6} {s2[0]+70} {s2[1]+4} {s3[0]-16} {s3[1]-6}S{s4[0]+40} {s4[1]-16} {s4[0]} {s4[1]}" fill="none" stroke="#1d7a3f" stroke-width="13" stroke-linecap="round"/>'
             f'<path d="M{s1[0]} {s1[1]}C{s1[0]-90} {s1[1]+6} {s2[0]+70} {s2[1]+4} {s3[0]-16} {s3[1]-6}S{s4[0]+40} {s4[1]-16} {s4[0]} {s4[1]}" fill="none" stroke="#8fe388" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 13"/>'
             f'<circle cx="{s1[0]}" cy="{s1[1]-3}" r="11" fill="#1d7a3f"/><circle cx="{s1[0]+4}" cy="{s1[1]-7}" r="3" fill="#fff"/><path d="M{s1[0]+10} {s1[1]}l11 3" stroke="#e8332f" stroke-width="3"/>')
    # robot pawn hops along the front row
    steps = [ctr(k, 5) for k in range(1, 5)]
    fr = "".join(f'{p}%{{transform:translate({x-steps[0][0]:.0f}px,{y-steps[0][1]:.0f}px)}}' for p, x, y in
                 ((0, *steps[0]), (30, *steps[0]), (36, (steps[0][0]+steps[1][0])/2, steps[0][1]-26), (41, *steps[1]), (46, *steps[1]), (52, (steps[1][0]+steps[2][0])/2, steps[1][1]-26), (57, *steps[2]), (62, *steps[2]), (68, (steps[2][0]+steps[3][0])/2, steps[2][1]-26), (73, *steps[3]), (94, *steps[3]), (100, *steps[0])))
    x, y = steps[0]
    b.append(f'<g class="hop"><ellipse cx="{x}" cy="{y+3}" rx="15" ry="6" fill="#000" opacity=".28"/><rect x="{x-12}" y="{y-20}" width="24" height="22" rx="7" fill="#3d5a98"/><rect x="{x-17}" y="{y-49}" width="34" height="28" rx="10" fill="#eaf1f4"/><rect x="{x-12}" y="{y-43}" width="24" height="16" rx="6" fill="#13293b"/><circle cx="{x-5}" cy="{y-35}" r="3" fill="#7de8ff"/><circle cx="{x+5}" cy="{y-35}" r="3" fill="#7de8ff"/><path d="M{x} {y-49}v-8" stroke="#eaf1f4" stroke-width="3"/><circle cx="{x}" cy="{y-59}" r="4" fill="#ff6b57"/></g></g>')
    b.append('<g class="roll"><rect x="52" y="226" width="68" height="68" rx="15" fill="#fff"/><path d="M106 226a14 14 0 0 1 14 15v39a14 14 0 0 1-14 14z" fill="#cfdde2"/>'
             + "".join(f'<circle cx="{cx}" cy="{cy}" r="6.500" fill="#e8332f"/>' for cx, cy in ((70, 243), (84, 260), (98, 277))) + '</g>')
    b.append(text(SLAB, "Smart", 28, 70, 46, "#fff4dc") + text(SLAB, "Dice", 28, 116, 46, "#ffd166") + text(SLAB, "Board", 28, 162, 46, "#fff4dc"))
    css = (".sea{animation:sea 6s ease-in-out infinite alternate}@keyframes sea{from{transform:translate(0,0)}to{transform:translate(-44px,7px)}}"
           ".isl{animation:isl 5s ease-in-out infinite alternate}@keyframes isl{to{transform:translateY(6px)}}"
           ".hop{animation:hop 9s ease-in-out infinite}@keyframes hop{" + fr + "}"
           ".roll{transform-origin:center;animation:roll 9s infinite}@keyframes roll{0%,5%{transform:none}12%{transform:translate(-14px,-46px) rotate(200deg)}20%{transform:translate(-8px,0) rotate(340deg)}24%{transform:translate(-4px,-14px) rotate(352deg)}28%,92%{transform:translate(0,0) rotate(360deg)}100%{transform:translate(0,0) rotate(360deg)}}")
    save("scenes/smart-dice-board.svg", W, H, "Smart Dice Board: a robot hops along a snakes and ladders board", css, "".join(b))


def asgf():
    lo = lambda x: 236 + 22 * math.sin(x / 85) 
    hi = lambda x: lo(x) - 84
    xs = range(0, 601, 12)
    curve = lambda f, pts: "M" + "L".join(f"{x} {f(x):.1f}" for x in pts)
    mid = lambda x: (lo(x) + hi(x)) / 2
    good = lambda x: mid(x) + 26 * math.sin(x / 31) * math.exp(-x / 420)
    bad = lambda x: mid(x) + (20 + x / 8.5) * math.sin(x / 47 + .4)
    band = "M" + "L".join(f"{x} {hi(x):.1f}" for x in xs) + "L" + "L".join(f"{x} {lo(x):.1f}" for x in reversed(xs)) + "z"
    pg, pb = curve(good, range(0, 565, 6)), curve(bad, range(0, 565, 6))
    grid = "".join(f"M{x} 0V{H}" for x in range(0, W, 24)) + "".join(f"M0 {y}H{W}" for y in range(4, H, 24))
    b = (f'<rect width="{W}" height="{H}" fill="#f7f4ea"/><path d="{grid}" stroke="#c9d6e6" stroke-width="1"/><path d="{band}" fill="#bfe0ff"/>'
         f'<path d="{curve(hi, xs)}M{curve(lo, xs)[1:]}" fill="none" stroke="#1746a2" stroke-width="4"/>'
         f'<path class="ln" pathLength="100" d="{pb}" fill="none" stroke="#f0532d" stroke-width="4"/><path class="ln" pathLength="100" d="{pg}" fill="none" stroke="#101c3a" stroke-width="6" stroke-linecap="round"/>'
         f'<circle class="b1" r="9" fill="#f0532d"/><circle class="b2" r="12" fill="#101c3a"/>'
         f'<rect x="20" y="22" width="280" height="98" fill="#f7f4ea"/>'
         + text(ITALIC, "ASGF", 28, 74, 54, "#101c3a") + text(SANS, "stay inside the lines", 30, 107, 23, "#1746a2")
         + f'<rect x="372" y="26" width="204" height="42" rx="21" fill="#1746a2"/>{text(SANS, "IEEE TPAMI 2026", 474, 54, 21, "#ffffff", "middle")}'
         + f'<g transform="translate(330 306)"><rect x="-14" y="-24" width="264" height="40" rx="20" fill="#f7f4ea"/><circle cx="6" cy="-4" r="7" fill="#f0532d"/>{text(SANS, "Adam", 22, 3, 21, "#101c3a")}<circle cx="110" cy="-4" r="8" fill="#101c3a"/>{text(SANS, "ASGF", 127, 3, 21, "#101c3a")}</g>')
    css = (".ln{stroke-dasharray:100;animation:ln 9s linear infinite}@keyframes ln{0%{stroke-dashoffset:100}66%,92%{stroke-dashoffset:0;opacity:1}98%,100%{stroke-dashoffset:0;opacity:0}}"
           f'.b1,.b2{{transform-box:border-box;offset-rotate:0deg;offset-distance:100%;animation:mv 9s linear infinite}}.b1{{offset-path:path("{pb}")}}.b2{{offset-path:path("{pg}")}}'
           "@keyframes mv{0%{offset-distance:0%}66%,92%{offset-distance:100%;opacity:1}98%,100%{offset-distance:100%;opacity:0}}")
    save("scenes/asgf.svg", W, H, "ASGF, published in IEEE TPAMI 2026: one path stays inside its constraint while the other drifts out", css, b)


def minigpt():
    rows = [["count", " = ", "0"], ["for", " i", " in", " range", "(0, ", "len", "(self.", "_word", ")):"], ["    count", " += ", "1"], ["return", " count"]]
    pal = ["#4b2fb3", "#8a2f86", "#205f8f", "#1f6f62", "#7a4a1c"]
    b = [f'<rect width="{W}" height="{H}" fill="#150d2c"/><circle cx="560" cy="20" r="170" fill="#22134a"/><circle cx="560" cy="20" r="105" fill="#321a69"/>',
         text(MONO, "Mini GPT", 30, 70, 46, "#f3ecff"), text(MONO, "> count occurrences of a word in a string", 31, 118, 19.5, "#b69cff")]
    k, size, adv = 0, 22, MONO.width("0", 22)
    for i, row in enumerate(rows):
        x, y = 32, 178 + i * 42
        for t in row:
            lead = len(t) - len(t.lstrip()) if t.startswith("    ") else 0
            x += lead * adv
            t = t[lead:]
            w = MONO.width(t, size)
            b.append(f'<g class="k{k}"><rect x="{x:.1f}" y="{y-22}" width="{w-1.5:.1f}" height="31" rx="5" fill="{pal[k%5]}"/>{text(MONO, t, x, y, size, "#ffffff")}</g>')
            x += w
            k += 1
    b.append(f'<g class="k{k}"><rect class="c" x="{x+6:.0f}" y="{y-21}" width="12" height="28" fill="#c8ff5a"/></g>')
    css = (typed("k", k + 1, .24, 10, "translateY(-9px)") +
           ".c{animation:c 1s steps(1) infinite}@keyframes c{50%{opacity:0}}")
    save("scenes/mini-gpt.svg", W, H, "Mini GPT: a real output of the model, appearing token by token", css, "".join(b))


h2 = 210


def signsense():
    b = (f'<rect width="{W}" height="{h2}" fill="#ffc91f"/><path d="M0 150h600v60H0z" fill="#33363d"/><path class="road" d="M-80 180H700" stroke="#fff" stroke-width="7" stroke-dasharray="44 36"/>'
         '<rect x="458" y="120" width="12" height="60" fill="#7d8188"/><path d="M464 14L548 158H380z" fill="#d9272e" stroke="#d9272e" stroke-width="14" stroke-linejoin="round"/><path d="M464 48L518 142H410z" fill="#fff" stroke="#fff" stroke-width="8" stroke-linejoin="round"/>'
         '<rect x="457" y="68" width="14" height="42" rx="6" fill="#17181c"/><circle cx="464" cy="127" r="8" fill="#17181c"/>'
         '<g clip-path="url(#s)"><circle class="cam" cx="464" cy="96" r="62" fill="url(#h)"/></g>'
         '<path class="fr" d="M362 34V8h26M540 8h26v26M566 146v26h-26M388 172h-26v-26" fill="none" stroke="#17181c" stroke-width="6"/>'
         + text(DIN, "SignSense", 28, 70, 50, "#17181c") + text(SANS, "99.14% on 43 signs", 30, 110, 24, "#17181c"))
    css = (".road{animation:road 1.8s linear infinite}@keyframes road{to{transform:translateX(-80px)}}"
           ".cam{transform-origin:center;animation:cam 6s ease-in-out infinite}@keyframes cam{0%,100%{transform:translate(-26px,30px) scale(.7);opacity:.35}40%,75%{transform:none;opacity:1}}"
           ".fr{transform-origin:center;animation:fr 6s ease-in-out infinite}@keyframes fr{0%,100%{transform:scale(1.07)}40%,75%{transform:scale(.97)}}")
    save("scenes/signsense.svg", W, h2, "SignSense: the network finds the part of a warning sign that matters", css, b,
         '<clipPath id="s"><path d="M464 14L548 158H380z"/></clipPath><radialGradient id="h"><stop stop-color="#ff2d1a" stop-opacity=".75"/><stop offset=".45" stop-color="#ffb01a" stop-opacity=".6"/><stop offset="1" stop-color="#2ad1c9" stop-opacity="0"/></radialGradient>')


def elliptic():
    n = [(318, 46), (376, 112), (330, 168), (430, 40), (452, 146), (496, 84), (556, 40), (560, 136), (512, 182), (402, 182)]
    e = [(0, 1), (1, 2), (1, 3), (3, 5), (5, 6), (5, 7), (4, 5), (1, 4), (4, 8), (7, 8), (2, 9), (4, 9)]
    bad = {1, 5, 7}
    b = [f'<rect width="{W}" height="{h2}" fill="#1d2b2f"/>']
    for a, c in e:
        red = a in bad and c in bad or (a, c) in ((1, 4), (4, 5))
        cls, col, w = ('class="f"', "#ff5a4a", 4) if red else ("", "#66858c", 2.5)
        b.append(f'<path {cls} d="M{n[a][0]} {n[a][1]}L{n[c][0]} {n[c][1]}" stroke="{col}" stroke-width="{w}"/>')
    for i, (x, y) in enumerate(n):
        if i in bad:
            b.append(f'<circle class="r" style="animation-delay:{i*.3:.1f}s" cx="{x}" cy="{y}" r="16" fill="#ff5a4a"/>')
        b.append(f'<circle cx="{x}" cy="{y}" r="{15 if i in bad else 11}" fill="{"#ff5a4a" if i in bad else "#a9d3d6"}"/>')
        if i in bad:
            b.append(text(TYPE, "?", x, y + 8, 24, "#1d2b2f", "middle"))
    b.append('<g class="lens"><circle cx="376" cy="112" r="34" fill="#fff" fill-opacity=".12" stroke="#f4e7c5" stroke-width="6"/><path d="M401 137l26 27" stroke="#f4e7c5" stroke-width="11" stroke-linecap="round"/></g>')
    b.append(text(TYPE, "elliptic", 26, 66, 40, "#f4e7c5") + text(TYPE, "fraud gnn", 26, 106, 40, "#ff8a7a") + text(SANS, "follow the bitcoin", 28, 152, 23, "#a9d3d6"))
    css = (".f{stroke-dasharray:9 7;animation:f 1.2s linear infinite}@keyframes f{to{stroke-dashoffset:-32}}"
           ".r{transform-origin:center;opacity:.4;animation:r 2s ease-out infinite}@keyframes r{from{transform:scale(1);opacity:.6}to{transform:scale(2.2);opacity:0}}"
           ".lens{animation:lens 10s ease-in-out infinite}@keyframes lens{0%,22%,100%{transform:translate(0,0)}34%,54%{transform:translate(120px,-28px)}66%,86%{transform:translate(184px,24px)}}")
    save("scenes/elliptic.svg", W, h2, "elliptic-fraud-gnn: a magnifying glass over a graph of transactions", css, "".join(b))


def library():
    b = [f'<rect width="{W}" height="{h2}" fill="#4a1220"/>' + "".join(f'<path d="M{x} 0l22 30l-22 30l-22-30zM{x+36} 60l22 30l-22 30l-22-30zM{x} 120l22 30l-22 30l-22-30z" fill="#57182a"/>' for x in range(0, 640, 72)),
         f'<rect y="186" width="{W}" height="24" fill="#6d3a1c"/><rect y="186" width="{W}" height="5" fill="#a9672f"/>']
    cols = ["#24365a", "#8c6a26", "#2f5a3f", "#7b1e1e", "#d8c49a", "#24365a", "#2f5a3f"]
    x = 316
    for i, (w, h) in enumerate([(26, 124), (20, 108), (30, 136), (24, 118), (18, 102), (30, 130), (22, 112)]):
        cls = ' class="pull"' if i == 3 else ""
        b.append(f'<g{cls}><rect x="{x}" y="{186-h}" width="{w}" height="{h}" rx="2" fill="{cols[i]}"/><path d="M{x+3} {186-h+14}h{w-6}M{x+3} {186-h+20}h{w-6}M{x+3} 168h{w-6}" stroke="#e7c36a" stroke-width="2.4"/><rect x="{x+w-5}" y="{186-h}" width="5" height="{h}" fill="#000" opacity=".2"/></g>')
        x += w + 2
    b.append('<circle class="gl" cx="544" cy="82" r="66" fill="url(#c)"/><path d="M530 108h28v66h-28z" fill="#f6e6c4"/><path d="M530 108h28v8q-6 14-9 0q-4 10-8 0q-6 6-11 4z" fill="#fff6de"/><path d="M514 172h60l-8 14h-44z" fill="#c79a3a"/><path d="M544 108v-9" stroke="#2a1010" stroke-width="3"/><path class="fl" d="M544 60q15 21 9 32a10 10 0 0 1-18 0q-5-12 9-32z" fill="#ffb52e"/><path class="fl" style="animation-delay:-.4s" d="M544 77q7 10 4 16a5 5 0 0 1-8 0q-2-6 4-16z" fill="#fff3c0"/>')
    b.append(text(ITALIC, "Nada's", 28, 72, 50, "#f0cf7c") + text(ITALIC, "Library", 28, 124, 50, "#f0cf7c") + text(SANS, "drawn in Tkinter", 31, 162, 22, "#e0b9a0"))
    css = (".fl{transform-origin:50% 100%;animation:fl 1.1s ease-in-out infinite alternate}@keyframes fl{0%{transform:scale(1,.94) rotate(-4deg)}40%{transform:scale(.94,1.06) rotate(3deg)}100%{transform:scale(1.03,.98) rotate(-1deg)}}"
           ".gl{transform-origin:center;animation:gl 1.7s ease-in-out infinite alternate}@keyframes gl{from{opacity:.7;transform:scale(.95)}to{opacity:1;transform:scale(1.05)}}"
           ".pull{transform-origin:50% 100%;animation:pull 7s ease-in-out infinite}@keyframes pull{0%,30%,85%,100%{transform:none}45%,70%{transform:translateY(-22px)}}")
    save("scenes/library.svg", W, h2, "Nada's Library: a candle beside a shelf of leather-bound books", css, "".join(b),
         '<radialGradient id="c"><stop stop-color="#ffb52e" stop-opacity=".55"/><stop offset="1" stop-color="#ffb52e" stop-opacity="0"/></radialGradient>')


def shop():
    b = [f'<rect width="{W}" height="{h2}" fill="#ffb3a7"/><circle cx="470" cy="210" r="170" fill="#ff9d90"/>']
    def box(x, w, h, col, dark, kind):
        y = 164 - h
        g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{col}"/><rect x="{x+w-12}" y="{y}" width="12" height="{h}" fill="{dark}"/>'
        if kind:
            return g + f'<rect x="{x+w/2-9}" y="{y}" width="14" height="{h}" fill="#fff" opacity=".55"/>'
        return g + f'<path d="M{x+14} {y}q0-24 {w/2-14} -24t{w/2-14} 24" fill="none" stroke="{dark}" stroke-width="5"/>'
    items = [(70, 58, "#e0a15e", "#c07f3e", 1), (54, 72, "#2a6f97", "#1c5576", 0), (84, 44, "#f7d070", "#d8ab3f", 1), (56, 66, "#c3344f", "#9c2239", 0)]
    b.append('<g clip-path="url(#out)"><g class="belt">')
    x = -10
    for _ in range(3):
        for it in items:
            b.append(box(x, *it))
            x += it[0] + 36
    b.append('</g></g>')
    b.append(f'<rect y="164" width="{W}" height="16" fill="#3b1f33"/><path class="tr" d="M-40 172H700" stroke="#7a5570" stroke-width="4" stroke-dasharray="14 14"/>' + "".join(f'<circle cx="{x}" cy="190" r="9" fill="#5b3650"/>' for x in range(20, W, 56)))
    b.append('<path d="M308 164V84q0-12 12-12h14v92z" fill="#3b1f33"/><path d="M334 72h7v92h-7z" fill="#7a5570"/>' + text(SLAB, "e-commerce", 24, 70, 36, "#3b1f33") + text(SANS, "a shop, from the", 27, 110, 23, "#6b3350") + text(SANS, "database up", 27, 138, 23, "#6b3350"))
    css = (".belt{animation:belt 14s linear infinite}@keyframes belt{from{transform:translateX(-408px)}to{transform:none}}.tr{animation:tr 1s linear infinite}@keyframes tr{to{transform:translateX(28px)}}")
    save("scenes/e-commerce.svg", W, h2, "e-commerce: parcels and shopping bags on a conveyor belt", css, "".join(b),
         f'<clipPath id="out"><rect x="334" width="{W-334}" height="{h2}"/></clipPath>')


if __name__ == "__main__":
    for scene in (patchvesselnet, fedkg, asr, dice, asgf, minigpt, signsense, elliptic, library, shop):
        scene()
