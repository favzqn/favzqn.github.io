# Hyperframes Composition Brief: Axiomara

## Objective
Create a short launch-style brag video for Axiomara, an Interactive Discrete Mathematics Simulator.

## Output
- Composition directory: `brag-output-2026-11-25-213000/composition/`
- Rendered video: `brag-output-2026-11-25-213000/brag.mp4`
- Format: landscape — 1920x1080
- Duration: 20s

## Source Material
- Project root: /tmp/axiomara (github.com/favzqn/axiomara, live at favzqn.github.io/axiomara)
- Primary files read: index.html, src/index.css, src/app/pages/Home.tsx, README.md, PRODUCT.md
- Product name: Axiomara
- Tagline / strongest claim: "Interactive Discrete Mathematics Simulator — a virtual math laboratory where abstract concepts become interactive experiences."
- Key UI or visual moment to recreate: the Sets module Venn diagram with inline set editor and KaTeX result; the 11-card home module grid
- Copy that must appear verbatim:
  - "Axiomara"
  - "Discrete Mathematics Simulator"
  - "A virtual math laboratory where abstract concepts become interactive experiences."
  - "11 modules" / "0 backend servers" (grounded: README lists 11 modules; portfolio metrics list "0 backend servers")
  - "favzqn.github.io/axiomara"

## Creative Direction
- Tone preset: polished
- Creative direction: quiet premium product film for a digital math laboratory
- Interpretation: soft crossfades, deliberate holds for readability, restrained motion; energy comes from the math animating, not flash cuts
- Angle: calm precise product film — the visuals (Venn drawing itself, truth table evaluating row by row) are the hook; punchline is 11 modules, 0 servers
- Hook: emerald Venn circles draw themselves on near-black, title types in
- Outro / punchline: "11 modules." / "0 backend servers." then the URL
- Avoid:
  - Generic SaaS language ("streamline", "boost productivity")
  - Abstract filler visuals
  - Unrelated visual redesign — use the product's emerald/dark palette and Inter/JetBrains Mono

## Visual Identity
- Background: hsl(240 10% 3.9%) (dark theme)
- Text: hsl(0 0% 98%)
- Accent: hsl(160 84% 39%) / #059669
- Display font: Inter 700
- Body font: Inter; mono accents: JetBrains Mono
- Visual references from the project: D3 Venn diagrams, truth tables, Karnaugh maps, 11-module card grid, lucide-style module icons

## Storyboard
Use the storyboard in `brag-plan.md` as the creative contract.

Scene summary:
1. Hero hook — 4s — Venn circles draw, "Axiomara" + "Discrete Mathematics Simulator" types in
2. The lab: 11 modules — 4s — 11 real module cards stagger in on beats
3. Set Theory in action — 5s — set editor + live Venn + KaTeX "A ∩ B = {2, 3}"
4. Truth tables that think — 4s — "p → q" table evaluates 4 rows, counter ticks, AST tree
5. Outro — 3s — "11 modules." / "0 backend servers." / URL

## Audio
- Audio role: warm bed with sparse professional accents
- Audio arc: fade in over hero, light rhythmic taps through grid, precise ticks in truth-table scene, two low hits on outro, clean fade
- Music: bundled happy-beats-business-moves track (pick mid-tempo volume-1 track from skill assets)
- Music treatment: fade-in 1s, low posture under all scenes, fade-out on URL card
- Music cue guidance: detect at composition via `npx hyperframes beats`; target 1-3 strong cue locks (Venn reveal, grid stagger, outro)
- Audio-reactive treatment: subtle; emerald accent glow breathes with RMS on hero title and Venn. No waveform/equalizer visuals.
- Audio-coupled moments:
  - Scene 1 Venn draw — whoosh + title reveal on a strong cue
  - Scene 2 grid — card taps snapped to beats[] (beat-grid)
  - Scene 3 KaTeX result — one confirmation tick when "A ∩ B = {2, 3}" settles
  - Scene 4 truth table — 4 row ticks on consecutive beats (beat-grid)
  - Scene 5 outro — two low hits on the two lines
- SFX selection guidance: sparse, motion-matched, lower high-frequency sounds; nothing on holds
- SFX analysis guidance: `<skill-dir>/assets/sfx/sfx-analysis.md`
- Exact SFX choice: Hyperframes should choose filenames, timestamps, density, and volume based on the implemented animation.
- Audio files: copy the chosen music and any selected SFX into `composition/assets/`

## Hyperframes Instructions
Follow the hyperframes skill contract (check gate, timed clips, paused timeline registration). Skip the storyline/SPEC steps — this brief and brag-plan.md replace them. Single 20s root composition or scene sub-compositions as the format reference dictates; `npx hyperframes check` must pass with zero errors before render.

## Deviations (post-render)
- Audio-reactive treatment: skipped. `media-use` extraction helper not wired this run; outro glow is a static tween instead of RMS-driven. Upgrade path: run the media-use audio-data extraction and modulate `#outro-glow` opacity with it.
- Beat sync: timings kept at natural readability positions on the 120 BPM grid (±0.13s of beats) rather than hard-locked; no `// beat-locked` marks.
- Type floor warnings accepted: card descriptions at 18px are texture-scale for a landscape 1080p film, not phone vertical.

