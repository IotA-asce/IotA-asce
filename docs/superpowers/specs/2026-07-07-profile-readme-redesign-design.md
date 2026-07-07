# GitHub Profile README Redesign — Design Spec

**Date:** 2026-07-07
**Repo:** IotA-asce/IotA-asce (GitHub profile landing page)
**Approach:** Hybrid — custom SVG banner + two custom SVG project cards, everything else native markdown.

## Goal

Replace the generator-era profile README (badge wall, trophies, stats widgets, broken links) with a crafted visual identity that repositions the profile from "student/hobbyist with many tools" to "engineer building local-first AI systems and creative production infrastructure."

A visitor should:
1. Understand the current technical direction in under 10 seconds.
2. Click Echodraft first.
3. Read the owner as a serious engineer with unusually broad creative ambition.

**Audience:** recruiters/hiring managers (AI/backend/product), potential collaborators on local-first AI tooling, fellow hobbyist-builders.

## Voice

Clear, slightly playful, builder-first. Not corporate, not quirky-for-quirkiness. Key line carried over and matured: *"an explorer who happens to code."* Tone anchor: *"I build local-first AI tools, creative pipelines, and odd little systems that slowly become serious."*

## Visual system

- **Palette:** near-black base `#0b0f14`; dim teal for generative trails; single warm amber accent stream/highlights. No purple gradients, no badge icons.
- **Motif:** generative/simulation — Perlin-style flow-field particle trails (nods to the simulation project cluster). Pre-computed paths animated via CSS keyframes embedded in the SVG (GitHub renders CSS animation inside `<img>`-loaded SVGs; no JS, no external fonts — text uses system font stacks or paths).
- **Dark plate only:** one dark banner/card set, no light-mode variants. A dark rectangle reads as intentional on both GitHub themes.

## Assets (new `assets/` directory in this repo)

1. **`assets/banner.svg`** (~1000×280)
   - Dark base, flow-field particle trails (teal, one amber stream), subtle animation.
   - Type: large quiet `ι` glyph; `iota · Mu In Nasif`; small line "an explorer who happens to code."
2. **`assets/card-echodraft.svg`** (~480×200)
   - Waveform-being-assembled motif. Title `echodraft`, one-liner "local-first audiobook production studio — manuscripts in, cast-aware editable audio productions out." 2–3 drawn-in tech tags (e.g. `python` `fastapi` `local-ai`).
3. **`assets/card-mneme.svg`** (~480×200)
   - Sparse node-graph (memory) motif. Title `mneme`, one-liner "memory-centered cognition engine for lifelike androids." Tags (e.g. `python` `cognition` `robotics`).
   - Cards share the banner's palette and type treatment; each card image is wrapped in a markdown link to its repo.

## README structure (top → bottom)

1. **Banner** — full-width image.
2. **Intro** — plain markdown, two lines:
   - "I build local-first AI tools, creative pipelines, and odd little systems that slowly become serious."
   - `SDE · prev @amazon · Jadavpur University CSE`
3. **`## current systems`** — the two SVG cards side by side (HTML `<a><img></a>` pair or table for layout). Echodraft first, Mneme second.
4. **`## field notes`** — small curated markdown table, grouped by theme:
   - **simulations** → links: [Biome-simulation], [Julia-Sets-fractal], [Perlin_noise_map], [TSP_visualization]
   - **hardware** → link: [PiVault]; mention FPV drones / 3D printing (no links)
   - **creative pipelines** → manga→novel continuation pipeline (unlinked teaser), Remotion trek-film work (mention)
   - Everything else on the account is deliberately not surfaced.
5. **`## stack`** — one honest text block, no icons:
   - `daily — Python · C#/.NET · TypeScript/React · MongoDB · FastAPI`
   - `moving toward — local inference · agentic workflows · robotics`
6. **`## reach me`** — one line: email `muinnasif@gmail.com`, Instagram `@iota_asce`, CTA "local-first AI, creative tooling, or weird serious systems."
7. **Footer** — one quiet line: "off-keyboard: Formula 1 · chess · manga · mountains."

## Removed from the old README

Profile-views counter, trophy strip, GitHub stats / top-langs / streak widgets, the 22-icon languages-and-tools wall, Twitter link, broken `[loading](loading)` placeholder, malformed chess-engine link.

## Side task

Set the `IotA-asce/echodraft` repo description (currently empty) to: *"Local-first audiobook production studio — manuscripts in, cast-aware editable audio productions out."* (Approved by owner.)

## Acceptance criteria

- README renders correctly on github.com in both dark and light themes (dark assets on light background look intentional).
- Banner and card animations play when the SVGs are viewed on GitHub.
- All links resolve (repo links, mailto, Instagram).
- No external/third-party dynamic services (no vercel stats, komarev, heroku streak).
- Both project cards navigate to their repos on click.

## Error handling / constraints

- GitHub sanitizes README HTML: no CSS `<style>` in markdown, no JS, no external fonts inside SVGs. All styling lives inside the committed SVG files; SVG text must use generic font families or outlined paths.
- SVGs referenced by relative path (`assets/banner.svg`) so they render via camo without hardcoding raw URLs.
- If GitHub's camo proxy ever strips animation, the SVGs must still read well as static images (animation is enhancement, not structure).

## Testing

- Preview rendered README (GitHub or grip-equivalent) before finalizing.
- Verify each SVG renders in a browser as a standalone file (fonts, animation).
- Click-test every link on the live profile after push.
