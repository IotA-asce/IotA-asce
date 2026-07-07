# GitHub Profile README Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the generator-era profile README with a crafted dark visual identity: an animated generative SVG banner, two custom SVG project cards (Echodraft, Mneme), and curated markdown sections.

**Architecture:** A committed Python generator script (`tools/gen_assets.py`, stdlib only, deterministic seed) emits all three SVG assets into `assets/`. The README references the assets by relative path. No third-party dynamic services remain. Spec: `docs/superpowers/specs/2026-07-07-profile-readme-redesign-design.md`.

**Tech Stack:** Python 3 (stdlib only), SVG with embedded CSS animation, GitHub-flavored markdown.

## Global Constraints

- Palette (exact values): background `#0b0f14`, border `#1c2630`, text `#e6edf3`, muted `#8b98a8`, teal `#3fa7b8`, dim teal `#23414c`, amber `#e8a849`.
- Dark plate only — no light-mode asset variants.
- No JS, no external fonts, no `<style>` in markdown (GitHub strips it); all styling lives inside the SVG files. SVG text uses system font stacks.
- SVGs must read well as static images if animation is stripped (animation is enhancement, not structure).
- No third-party dynamic widgets (no komarev, vercel stats, streak-stats, trophies).
- Git identity for this repo is already set repo-locally to `Mu In Nasif <muinnasif@gmail.com>` — do not change it.
- All repo links point at `https://github.com/IotA-asce/<repo>`.
- Voice: lowercase section headings (`current systems`, `field notes`, `stack`, `reach me`); copy taken verbatim from this plan.

---

### Task 1: Asset generator — banner

**Files:**
- Create: `tools/gen_assets.py`
- Create (generated): `assets/banner.svg`

**Interfaces:**
- Consumes: nothing.
- Produces: `tools/gen_assets.py` with functions `banner() -> str`, `path_d(pts) -> str`, `trail(...)`, `flow_angle(x, y)`, constants `BG/BORDER/TEXT/MUTED/TEAL/TEAL_DIM/AMBER/SANS/MONO`, and a `main()` that writes every asset. Task 2 extends this same file with `card_echodraft()` and `card_mneme()` and registers them in `main()`.

- [ ] **Step 1: Write the generator script with the banner**

Create `tools/gen_assets.py`:

```python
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


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "banner.svg").write_text(banner(), encoding="utf-8")
    print("wrote", OUT / "banner.svg")


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Run the generator**

Run: `python tools/gen_assets.py`
Expected: `wrote ...\assets\banner.svg`

- [ ] **Step 3: Validate the output**

Run:

```powershell
python -c "import xml.dom.minidom as m; s = open('assets/banner.svg', encoding='utf-8').read(); m.parseString(s); assert 'iota' in s and '@keyframes drift' in s and s.count('<path') >= 30; print('banner OK,', s.count('<path'), 'paths')"
```

Expected: `banner OK, <N> paths` with N >= 30 (static + comet layers). If the trail count comes out low (short trails filtered), raise the `range(22)` seed count until N >= 30.

- [ ] **Step 4: Visual check in browser**

Open `assets/banner.svg` in Chrome (file:// path). Verify: dark plate, teal trails drifting with one amber stream, left-side fade keeps the `ι` glyph and both text lines legible, animation loops smoothly. Iterate on seed/opacity/step values if trails clump or cover the text — re-run steps 2–3 after any change.

- [ ] **Step 5: Commit**

```bash
git add tools/gen_assets.py assets/banner.svg
git commit -m "feat: add generative flow-field banner and asset generator"
```

---

### Task 2: Asset generator — project cards

**Files:**
- Modify: `tools/gen_assets.py` (append card functions, extend `main()`)
- Create (generated): `assets/card-echodraft.svg`, `assets/card-mneme.svg`

**Interfaces:**
- Consumes: constants and `main()` from Task 1 (`BG`, `BORDER`, `TEXT`, `MUTED`, `TEAL`, `TEAL_DIM`, `AMBER`, `SANS`, `MONO`, `OUT`).
- Produces: `card_echodraft() -> str`, `card_mneme() -> str`; files `assets/card-echodraft.svg`, `assets/card-mneme.svg` consumed by the README in Task 3.

- [ ] **Step 1: Add card code to `tools/gen_assets.py`**

Append before `main()`:

```python
# ---------------------------------------------------------------- cards

def _tag(x, label):
    width = 14 + len(label) * 7
    svg = (
        f'<rect x="{x}" y="152" width="{width}" height="22" rx="4" '
        f'fill="none" stroke="#22303c"/>'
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
```

Replace `main()` with:

```python
def main():
    OUT.mkdir(exist_ok=True)
    for name, fn in [
        ("banner.svg", banner),
        ("card-echodraft.svg", card_echodraft),
        ("card-mneme.svg", card_mneme),
    ]:
        (OUT / name).write_text(fn(), encoding="utf-8")
        print("wrote", OUT / name)
```

- [ ] **Step 2: Run the generator**

Run: `python tools/gen_assets.py`
Expected: three `wrote ...` lines.

- [ ] **Step 3: Validate the outputs**

Run:

```powershell
python -c "import xml.dom.minidom as m; [m.parseString(open(f'assets/{n}', encoding='utf-8').read()) for n in ('banner.svg','card-echodraft.svg','card-mneme.svg')]; e = open('assets/card-echodraft.svg', encoding='utf-8').read(); n = open('assets/card-mneme.svg', encoding='utf-8').read(); assert 'echodraft' in e and e.count('<rect') > 15; assert 'mneme' in n and n.count('<circle') == 6; print('cards OK')"
```

Expected: `cards OK`

- [ ] **Step 4: Visual check in browser**

Open both card SVGs in Chrome. Verify: matching dark plate + 1px border, title/description/tags legible and not overlapping the right-side motif, echodraft's amber bars pulse, mneme's amber node pulses. Adjust desc line copy length or motif x-origin (296 / node coordinates) if anything collides; re-run steps 2–3 after changes.

- [ ] **Step 5: Commit**

```bash
git add tools/gen_assets.py assets/card-echodraft.svg assets/card-mneme.svg
git commit -m "feat: add echodraft and mneme project card assets"
```

---

### Task 3: Rewrite README.md

**Files:**
- Modify: `README.md` (full replacement)

**Interfaces:**
- Consumes: `assets/banner.svg`, `assets/card-echodraft.svg`, `assets/card-mneme.svg` from Tasks 1–2 (relative paths).
- Produces: the final README pushed in Task 4.

- [ ] **Step 1: Replace README.md content entirely**

```markdown
<p align="center">
  <img src="assets/banner.svg" alt="iota · Mu In Nasif — an explorer who happens to code" width="100%"/>
</p>

I build local-first AI tools, creative pipelines, and odd little systems that slowly become serious.

`SDE · prev @amazon · Jadavpur University CSE`

## current systems

<p>
  <a href="https://github.com/IotA-asce/echodraft"><img src="assets/card-echodraft.svg" alt="echodraft — local-first audiobook production studio" width="49%"/></a>
  <a href="https://github.com/IotA-asce/mneme"><img src="assets/card-mneme.svg" alt="mneme — memory-centered cognition engine for lifelike androids" width="49%"/></a>
</p>

## field notes

|  |  |
|---|---|
| **simulations** | [biome simulation](https://github.com/IotA-asce/Biome-simulation) · [julia sets](https://github.com/IotA-asce/Julia-Sets-fractal) · [perlin noise maps](https://github.com/IotA-asce/Perlin_noise_map) · [tsp visualization](https://github.com/IotA-asce/TSP_visualization) |
| **hardware** | [pivault](https://github.com/IotA-asce/PiVault) · FPV drones · 3D printing |
| **creative pipelines** | manga → novel continuation (not public yet) · remotion trek films |

## stack

`daily` — Python · C#/.NET · TypeScript/React · MongoDB · FastAPI<br>
`moving toward` — local inference · agentic workflows · robotics

## reach me

[muinnasif@gmail.com](mailto:muinnasif@gmail.com) · [instagram](https://instagram.com/iota_asce) — for local-first AI, creative tooling, or weird serious systems.

---

<sub>off-keyboard: Formula 1 · chess · manga · mountains</sub>
```

- [ ] **Step 2: Verify structure and links**

Run:

```powershell
python -c "s = open('README.md', encoding='utf-8').read(); assert 'komarev' not in s and 'trophy' not in s and 'github-readme-stats' not in s and 'streak' not in s and 'twitter' not in s.lower(); assert all(u in s for u in ('IotA-asce/echodraft', 'IotA-asce/mneme', 'IotA-asce/Biome-simulation', 'IotA-asce/Julia-Sets-fractal', 'IotA-asce/Perlin_noise_map', 'IotA-asce/TSP_visualization', 'IotA-asce/PiVault', 'mailto:muinnasif@gmail.com', 'instagram.com/iota_asce')); print('README OK')"
```

Expected: `README OK`

- [ ] **Step 3: Commit**

```bash
git add README.md
git commit -m "feat: redesign profile README with crafted visual identity"
```

---

### Task 4: Push, live verification, echodraft repo description

**Files:**
- None (remote operations only).

**Interfaces:**
- Consumes: all commits from Tasks 1–3.
- Produces: live profile at github.com/IotA-asce; echodraft repo description set.

- [ ] **Step 1: Push**

```bash
git push origin main
```

Expected: main pushed cleanly.

- [ ] **Step 2: Verify live rendering**

Using Chrome browser automation (load claude-in-chrome tools), open `https://github.com/IotA-asce` in a new tab. Verify on both GitHub dark and light themes if feasible (dark at minimum): banner renders and animates, both cards render side by side, no broken images (camo proxies SVGs — if animation is stripped, static must still look intentional per spec), field-notes table renders, footer line present.

- [ ] **Step 3: Click-test links**

In the browser, verify the echodraft card navigates to `IotA-asce/echodraft`, the mneme card to `IotA-asce/mneme`, and spot-check two field-notes links plus the instagram link.

- [ ] **Step 4: Set the echodraft repo description**

Via the browser (owner is logged in): on `https://github.com/IotA-asce/echodraft`, open the About gear and set the description to:

`Local-first audiobook production studio — manuscripts in, cast-aware editable audio productions out.`

Fallback if browser automation cannot reach the settings widget: ask the owner to paste it in manually.

- [ ] **Step 5: Report**

Summarize what changed, link the live profile, and note any visual issues found (e.g., camo stripping animation) with the fix applied.
