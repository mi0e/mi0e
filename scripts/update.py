"""Refresh mi0e's profile from public GitHub REST data. Python 3.10+, stdlib."""
import json
import math
import os
import time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError

ROOT = Path(__file__).resolve().parents[1]
USER = "mi0e"


def get(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "mi0e-profile"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(3):
        try:
            with urlopen(Request("https://api.github.com/" + path, headers=headers), timeout=30) as response:
                data = json.load(response)
            if isinstance(data, dict) and data.get("incomplete_results"):
                raise ValueError("Incomplete GitHub search")
            return data
        except (URLError, TimeoutError, ValueError):
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))


def metrics():
    projects = {}
    page = 1
    while True:
        batch = get(f"users/{USER}/repos?per_page=100" + (f"&page={page}" if page > 1 else ""))
        for repo in batch:
            if (not repo["private"] and not repo["fork"] and repo["name"].lower() != USER
                    and repo["owner"]["login"].lower() == USER):
                projects[repo["id"]] = repo["stargazers_count"]
        if len(batch) < 100:
            break
        page += 1
    if not projects:
        raise ValueError("No projects returned, preserving previous chart")
    commits = get(f"search/commits?q=author:{USER}&per_page=1")["total_count"]
    prs = get(f"search/issues?q=author:{USER}+type:pr+-user:{USER}&per_page=1")["total_count"]
    return (commits, len(projects), sum(projects.values()), prs)


def render(values, dark):
    if not all(type(x) is int and x >= 0 for x in values):
        raise ValueError("Invalid GitHub counters")
    ink, sub, grid, accent = (("#f0f6fc","#c1cedb","#41546b","#80c6ff") if dark else
                              ("#1f2328","#3d5064","#bbccda","#0969bb"))
    cx, cy = 755, 120
    def points(radii):
        a,b,c,d = radii
        return [(cx, cy-a), (cx+b, cy), (cx, cy+c), (cx-d, cy)]
    def coords(pts):
        return " ".join(f"{x:.2f},{y:.2f}" for x,y in pts)
    radii = [min(1,math.log1p(n)/math.log1p(limit))*83
             for n,limit in zip(values,(2000,40,3000,40))]
    shape = points(radii)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1070" height="240" viewBox="0 0 1070 240">',
         f'<title>mi0e · {values[0]} commits · {values[1]} projects · {values[2]} stars · {values[3]} external PRs</title>',
         f'<g font-family="Liberation Sans, Arial, Helvetica, sans-serif" fill="{sub}">',
         f'<text x="22" y="69" fill="{ink}" font-size="40" font-weight="bold">mi0e.</text>',
         f'<path aria-label="偶尔写点没用的东西。" transform="translate(23 107) scale(.021 -.021)" d="{(ROOT/"scripts/tagline.path").read_text()}"/>']
    icons = json.loads((ROOT/"scripts/icons.json").read_text())
    for i,(name,path) in enumerate(icons.items()):
        x=56+88*i
        s += [f'<path transform="translate({x-15} 142) scale(.234375)" fill-rule="evenodd" d="{path}"/>',
              f'<text x="{x}" y="196" text-anchor="middle" font-size="16">{name}</text>']
    for r in (20.75,41.5,62.25,83):
        s.append(f'<polygon points="{coords(points([r]*4))}" fill="none" stroke="{grid}"/>')
    s += [f'<path d="M672 120H838 M755 37V203" stroke="{grid}" fill="none"/>',
          f'<polygon points="{coords(shape)}" fill="{accent}" fill-opacity=".24" stroke="{accent}" stroke-width="2"/>']
    for x,y in shape:
        s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.8" fill="{accent}"/>')
    for (x,y,anchor,label),n in zip([(755,24,"middle","Coding"),(853,126,"start","Projects"),
                                    (755,229,"middle","Impact"),(657,126,"end","Collaboration")],values):
        s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="17">{label} <tspan fill="{accent}" font-weight="bold">{n:,}</tspan></text>')
    return "\n".join(s+["</g></svg>",""])


if __name__ == "__main__":
    values = metrics()
    print("Commits, projects, stars, external PRs:", values)
    for theme in ("dark","light"):
        (ROOT/f"assets/profile-{theme}.svg").write_text(render(values,theme=="dark"),encoding="utf-8")
