# Hyperframes Composition Brief: COCOK

## Objective
Short launch-style brag video for COCOK, financial reconciliation platform.

## Output
- Composition directory: `brag-output-cocok-2026-11-25-214500/composition/`
- Rendered video: `brag-output-cocok-2026-11-25-214500/brag.mp4`
- Format: landscape — 1920x1080
- Duration: 20s

## Source Material
- Project root: /tmp/cocok (github.com/favzqn/cocok)
- Primary files read: README.md, PRODUCT.md, apps/web/app/globals.css
- Product name: COCOK
- Tagline / strongest claim: "Import financial data from anywhere. Automatically reconcile everything. Investigate only what doesn't match."
- Key UI moment to recreate: match card with score bar + green MATCHED stamp; amber exceptions queue
- Copy verbatim:
  - "Import financial data from anywhere." / "Automatically reconcile everything." / "Investigate only what doesn't match."
  - "p95 9.4ms" / "0% errors" (README + case study load-test numbers)
  - "github.com/favzqn/cocok"

## Creative Direction
- Tone preset: polished
- Creative direction: enterprise fintech ops reel — tabular numbers, restrained status colors, no hype
- Interpretation: soft crossfades, deliberate holds; motion only where data moves
- Angle: the tagline is the hook; the product proves it with a scored match turning green and only leftovers going amber
- Hook: three tagline lines land one by one on navy, third in amber
- Outro: "p95 9.4ms." / "0% errors." + repo URL
- Avoid: generic SaaS language, gradients/glassmorphism (product bans them), abstract filler

## Visual Identity
- Background: #0a1628 (navy hero/outro), #f6f7f9 (canvas scenes)
- Surface: #ffffff, line #e4e7ec
- Text: #101828 on light, #ffffff on navy, muted #475467
- Accents: #067647 matched, #b54708 review, #b42318 alert (sparing)
- Display font: Inter; money/mono: JetBrains Mono
- Visual references: pipeline chips, match score card, exceptions rows, status colors

## Storyboard
Contract = `brag-plan.md`. Scenes: 1 Tagline hook 5s · 2 Pipeline 5s · 3 Match card 5s · 4 Exceptions 3s · 5 Outro 2s.

## Audio
- Role: low professional bed, sparse accents
- Music: bundled `happy-beats-business-moves-vol-9-by-ende-dot-app.mp3` (copy to `composition/assets/music/`)
- Music treatment: 1s fade-in, low posture, clean fade on URL
- Music cue guidance: run `npx hyperframes beats` after wiring; lock MATCHED stamp + outro lines to strong cues (±0.15s)
- Audio-reactive treatment: subtle; score bar/green presence breathes with RMS. No waveform visuals.
- Audio-coupled moments: pipeline chips on beats (beat-grid), score counter ticks, stamp on strong cue, two outro hits
- SFX selection guidance: sparse, motion-matched; pick from skill `assets/sfx/` (ticks, one stamp/impact, two outro hits)
- Exact SFX: Hyperframes chooses files/timestamps from implemented motion
- Audio files: copy chosen music + SFX into `composition/assets/`

## Deviations (post-render)
- Audio-reactive treatment: skipped (same as Axiomara run — extraction helper not wired). Upgrade path: RMS-drive `#co-glow` and `#mt-bar-fill` presence.
- Beat sync: natural readability timing kept; beats detected at 114 BPM but no hard `// beat-locked` marks.
- Type floor warnings accepted: mono metadata/labels at 16–19px are texture-scale for landscape 1080p, matching the product's own data-dense UI.
- Outro hold warnings accepted: 20s cap means closing lines hold ~1.2–1.8s instead of the suggested 2s. Upgrade path: `--duration 24` for a longer outro.

