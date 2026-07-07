"""Generate the SVG assets for the profile README.

Run:  python tools/gen_assets.py
Outputs: assets/banner.svg, assets/card-echodraft.svg, assets/card-mneme.svg
Deterministic (fixed seeds), stdlib only.
"""

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

BG = "#0b0f14"
BORDER = "#1c2630"
TEXT = "#e6edf3"
MUTED = "#8b98a8"
TEAL = "#3fa7b8"
TEAL_DIM = "#23414c"
AMBER = "#e8a849"

SANS = "'Segoe UI', -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', Consolas, Menlo, monospace"


# ---------------------------------------------------------------- banner

def flow_angle(x: float, y: float) -> float:
    """Pseudo-Perlin flow field from layered sines."""
    a = math.sin(x * 0.006 + 2.0 * math.cos(y * 0.008))
    b = math.cos(y * 0.005 + 1.5 * math.sin(x * 0.004))
    return (a + b) * math.pi / 2


def trail(x, y, w, h, steps=160, step_len=6.0):
    pts = [(x, y)]
    for _ in range(steps):
        ang = flow_angle(x, y)
        x += math.cos(ang) * step_len
        y += math.sin(ang) * step_len * 0.55  # flatten drift so trails run mostly horizontal
        if not (-60 <= x <= w + 60 and -40 <= y <= h + 40):
            break
        pts.append((x, y))
    return pts


def path_d(pts):
    head = f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"
    body = " ".join(f"L {x:.1f} {y:.1f}" for x, y in pts[1:])
    return f"{head} {body}"


def banner() -> str:
    w, h = 1000, 280
    rng = random.Random(7)
    paths = []
    for _ in range(22):
        pts = trail(rng.uniform(-40, w * 0.9), rng.uniform(10, h - 10), w, h)
        if len(pts) >= 24:
            paths.append(pts)

    # longest trail carries the amber accent
    amber_idx = max(range(len(paths)), key=lambda i: len(paths[i]))

    static, comets = [], []
    for i, pts in enumerate(paths):
        d = path_d(pts)
        color = AMBER if i == amber_idx else TEAL
        base_op = 0.30 if i == amber_idx else 0.14
        static.append(
            f'<path d="{d}" fill="none" stroke="{color}" '
            f'stroke-opacity="{base_op}" stroke-width="1"/>'
        )
        dur = 14 + (i % 7) * 3
        delay = -(i * 1.7)
        comets.append(
            f'<path class="c" d="{d}" pathLength="1" fill="none" stroke="{color}" '
            f'stroke-width="1.6" stroke-linecap="round" '
            f'style="animation-duration:{dur}s;animation-delay:{delay:.1f}s"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="iota - Mu In Nasif - an explorer who happens to code">
<defs>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{BG}" stop-opacity="0.88"/>
    <stop offset="0.45" stop-color="{BG}" stop-opacity="0.30"/>
    <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
  </linearGradient>
</defs>
<style>
  .c {{ stroke-dasharray: 0.12 0.88; stroke-opacity: 0.9; animation: drift linear infinite; }}
  @keyframes drift {{ from {{ stroke-dashoffset: 1; }} to {{ stroke-dashoffset: 0; }} }}
  .name {{ font: 600 34px {SANS}; fill: {TEXT}; letter-spacing: 0.5px; }}
  .line {{ font: 400 15px {MONO}; fill: {MUTED}; }}
  .glyph {{ font: 200 190px Georgia, 'Times New Roman', serif; fill: {TEAL}; fill-opacity: 0.16; }}
</style>
<rect width="{w}" height="{h}" fill="{BG}"/>
{"".join(static)}
{"".join(comets)}
<rect width="{w}" height="{h}" fill="url(#fade)"/>
<text class="glyph" x="52" y="232">&#953;</text>
<text class="name" x="150" y="148">iota &#183; Mu In Nasif</text>
<text class="line" x="152" y="180">an explorer who happens to code.</text>
</svg>
'''


# ---------------------------------------------------------------- cards

def _tag(x, label):
    width = 14 + len(label) * 7
    svg = (
        f'<rect x="{x}" y="152" width="{width}" height="22" rx="4" '
        f'fill="none" stroke="{BORDER}"/>'
        f'<text class="tag" x="{x + 7}" y="167">{label}</text>'
    )
    return svg, x + width + 8


def _card_shell(aria, title, desc_lines, tags, motif):
    w, h = 480, 200
    tags_svg, x = [], 24
    for t in tags:
        s, x = _tag(x, t)
        tags_svg.append(s)
    desc = "".join(
        f'<text class="desc" x="24" y="{92 + i * 19}">{line}</text>'
        for i, line in enumerate(desc_lines)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{aria}">
<style>
  .title {{ font: 600 26px {MONO}; fill: {TEXT}; }}
  .desc  {{ font: 400 13px {SANS}; fill: {MUTED}; }}
  .tag   {{ font: 500 11px {MONO}; fill: {TEAL}; }}
  .bar   {{ animation: squish 3.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  .pulse {{ animation: pulse 2.8s ease-in-out infinite; }}
  @keyframes squish {{ 0%, 100% {{ transform: scaleY(1); }} 50% {{ transform: scaleY(0.55); }} }}
  @keyframes pulse  {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
</style>
<rect width="{w}" height="{h}" fill="{BG}"/>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" fill="none" stroke="{BORDER}"/>
<text class="title" x="24" y="52">{title}</text>
{desc}
{"".join(tags_svg)}
{motif}
</svg>
'''


def _echodraft_motif():
    rng = random.Random(21)
    bars = []
    for i in range(18):
        x = 296 + i * 9
        bh = rng.randint(8, 52)
        assembled = 5 <= i <= 10
        color = AMBER if assembled else TEAL_DIM
        cls = ' class="bar"' if assembled else ""
        bars.append(
            f'<rect{cls} x="{x}" y="{100 - bh / 2:.1f}" width="5" height="{bh}" '
            f'rx="2" fill="{color}" style="animation-delay:{i * 0.15:.2f}s"/>'
        )
    return "".join(bars)


def _mneme_motif():
    nodes = [(320, 60), (376, 92), (338, 128), (420, 58), (438, 118), (394, 152)]
    edges = [(0, 1), (1, 2), (1, 3), (1, 4), (4, 5), (2, 5)]
    parts = [
        f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" '
        f'stroke="{TEAL_DIM}" stroke-width="1"/>'
        for a, b in edges
    ]
    for i, (x, y) in enumerate(nodes):
        if i == 1:
            parts.append(f'<circle class="pulse" cx="{x}" cy="{y}" r="6" fill="{AMBER}"/>')
        else:
            parts.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{TEAL}" fill-opacity="0.6"/>')
    return "".join(parts)


def card_echodraft() -> str:
    return _card_shell(
        "echodraft - local-first audiobook production studio",
        "echodraft",
        ["local-first audiobook production studio -", "manuscripts in, cast-aware editable audio out."],
        ["python", "fastapi", "local-ai"],
        _echodraft_motif(),
    )


def card_mneme() -> str:
    return _card_shell(
        "mneme - memory-centered cognition engine for lifelike androids",
        "mneme",
        ["memory-centered cognition engine", "for lifelike androids."],
        ["python", "cognition", "robotics"],
        _mneme_motif(),
    )


def main():
    OUT.mkdir(exist_ok=True)
    for name, fn in [
        ("banner.svg", banner),
        ("card-echodraft.svg", card_echodraft),
        ("card-mneme.svg", card_mneme),
    ]:
        (OUT / name).write_text(fn(), encoding="utf-8")
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()
