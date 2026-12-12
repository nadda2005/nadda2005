"""Draw assets/activity.svg: numbers, a contribution heat-map and top languages.

A GitHub Action runs this every day (.github/workflows/stats.yml), so the card
stays current on its own. It uses only the standard library.

    python scripts/make_stats.py            # works without a token, too
"""

import json
import os
import re
import urllib.request
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

from theme import AMBER, BORDER, DIM, HEAT, LANG, MONO_STACK, MUTED, PANEL, TEXT

USER = os.environ.get("GH_USER", "nadda2005")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = Path(__file__).resolve().parent.parent / "assets" / "activity.svg"

# Notebooks store their outputs, which makes them look far bigger than the code inside.
SKIP_LANGS = {"Jupyter Notebook"}


def fetch(url, data=None):
    headers = {"User-Agent": f"{USER}-profile-stats"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()


def repos():
    data = json.loads(fetch(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner"))
    return [r for r in data if not r["fork"]]


def languages(repo_list):
    total = Counter()
    for r in repo_list:
        if r["name"] == USER:  # skip this profile repo's own scripts
            continue
        for lang, size in json.loads(fetch(r["languages_url"])).items():
            if lang not in SKIP_LANGS:
                total[lang] += size
    return total


def calendar_graphql():
    query = ('query($u:String!){user(login:$u){contributionsCollection{contributionCalendar'
             '{weeks{contributionDays{date contributionCount}}}}}}')
    body = json.dumps({"query": query, "variables": {"u": USER}}).encode()
    data = json.loads(fetch("https://api.github.com/graphql", body))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}


def calendar_html():
    html = fetch(f"https://github.com/users/{USER}/contributions")
    ids = dict(re.findall(r'data-date="([\d-]+)" id="([\w-]+)"', html))
    tips = {m[0]: m[1] for m in re.findall(r'for="([\w-]+)"[^>]*>([^<]*)</tool-tip>', html)}
    days = {}
    for day, cell in ids.items():
        m = re.match(r"(\d+) contribution", tips.get(cell, ""))
        days[day] = int(m.group(1)) if m else 0
    return days


def calendar():
    if TOKEN:
        try:
            return calendar_graphql()
        except Exception as e:  # fall back to the public page
            print("graphql failed, reading the public calendar instead:", e)
    return calendar_html()


def streak(days):
    today = date.today()
    d = today if days.get(today.isoformat(), 0) else today - timedelta(days=1)
    n = 0
    while days.get(d.isoformat(), 0) > 0:
        n += 1
        d -= timedelta(days=1)
    return n


def level(count, top):
    if count == 0:
        return 0
    return min(4, 1 + int(3 * count / max(top, 1)))


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def draw(days, langs, n_repos, stars):
    w, h = 1200, 380
    t = lambda x, y, s, size, fill, weight=400, anchor="start": (
        f'<text x="{x}" y="{y}" font-family="{MONO_STACK}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}">{esc(str(s))}</text>')
    out = [f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{PANEL}" stroke="{BORDER}"/>']

    # numbers
    total = sum(days.values())
    stats = [(n_repos, "public repos"), (total, "contributions, last year"),
             (streak(days), "day streak"), (stars, "stars")]
    col = (w - 64) / len(stats)
    for i, (num, label) in enumerate(stats):
        x = 32 + i * col
        if i:
            out.append(f'<rect x="{x - 16:.0f}" y="30" width="1" height="62" fill="{BORDER}"/>')
        out.append(t(x, 70, num, 38, AMBER if i == 1 else TEXT, 600))
        out.append(t(x, 92, label, 13, MUTED))
    out.append(f'<rect x="32" y="116" width="{w - 64}" height="1" fill="{BORDER}"/>')

    # heat-map: 53 weeks x 7 days, newest week on the right
    cell, gap, x0, y0 = 12, 3, 32, 168
    end = date.fromisoformat(max(days)) if days else date.today()
    start = end - timedelta(days=(end.weekday() + 1) % 7 + 52 * 7)  # a Sunday, 52 weeks back
    top = sorted(days.values())[int(len(days) * 0.95)] if days else 1
    last_month = None
    for k in range((end - start).days + 1):
        d = start + timedelta(days=k)
        wk, dow = k // 7, (d.weekday() + 1) % 7
        x, y = x0 + wk * (cell + gap), y0 + dow * (cell + gap)
        c = days.get(d.isoformat(), 0)
        out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" fill="{HEAT[level(c, top)]}">'
                   f'<title>{c} on {d:%b %d}</title></rect>')
        if dow == 0 and d.month != last_month and d.day <= 7:
            out.append(t(x, y0 - 12, f"{d:%b}".lower(), 12, DIM))
            last_month = d.month
    lx = x0
    ly = y0 + 7 * (cell + gap) + 26
    out.append(t(lx, ly, "less", 12, DIM))
    for i, shade in enumerate(HEAT):
        out.append(f'<rect x="{lx + 40 + i * 16}" y="{ly - 10}" width="{cell}" height="{cell}" rx="2.5" fill="{shade}"/>')
    out.append(t(lx + 40 + 5 * 16 + 6, ly, "more", 12, DIM))

    # languages
    lx, ly, lw = 870, 162, w - 870 - 32
    out.append(t(lx, ly, "top languages", 13, MUTED))
    out.append(t(w - 32, ly, "notebooks excluded", 11, DIM, anchor="end"))
    size = sum(langs.values()) or 1
    ranked = langs.most_common(5)
    other = size - sum(v for _, v in ranked)
    if other > 0:
        ranked.append(("other", other))
    bx = lx
    for i, (name, v) in enumerate(ranked):
        bw = lw * v / size
        out.append(f'<rect x="{bx:.1f}" y="{ly + 16}" width="{max(bw - 2, 1):.1f}" height="8" rx="2" fill="{LANG[i % len(LANG)]}"/>')
        bx += bw
    for i, (name, v) in enumerate(ranked):
        y = ly + 56 + i * 26
        out.append(f'<circle cx="{lx + 5}" cy="{y - 4}" r="5" fill="{LANG[i % len(LANG)]}"/>')
        out.append(t(lx + 20, y, name, 14, TEXT))
        out.append(t(w - 32, y, f"{100 * v / size:.1f}%", 14, MUTED, anchor="end"))

    body = "".join(out)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="GitHub activity of {USER}"><title>GitHub activity of {USER}</title>'
            f'<rect width="{w}" height="{h}" fill="none"/>{body}</svg>\n')


def main():
    repo_list = repos()
    days = calendar()
    svg = draw(days, languages(repo_list), len(repo_list),
               sum(r["stargazers_count"] for r in repo_list))
    OUT.write_text(svg, encoding="utf-8")
    print(f"wrote {OUT.name}: {len(repo_list)} repos, {sum(days.values())} contributions")


if __name__ == "__main__":
    main()
