# Hyperframes Composition Brief: Senara

## Objective
Short launch-style brag video for Senara, interactive story platform.

## Output
- Composition directory: `brag-output-senara-2026-11-25-221500/composition/`
- Rendered video: `brag-output-senara-2026-11-25-221500/brag.mp4`
- Format: landscape — 1920x1080
- Duration: 20s

## Source Material
- Project root: /tmp/senara (github.com/favzqn/senara, live senara.wasmer.app)
- Primary files read: README.md, src/pages/index.astro (hero copy + colors), src/content case study
- Product name: Senara
- Tagline / strongest claim: "Step into the story. You live it."
- Key UI moment to recreate: VN dialogue plate with typing line + choice buttons (Monogatari player)
- Copy verbatim:
  - "FREE · NONPROFIT · NO SIGN-UP"
  - "Step into the story." / "You live it."
  - "Your choices decide where the story goes."
  - "6 story worlds" / "3 languages" / "0 servers needed"
  - "No sign-up. No payment." / "senara.wasmer.app"

## Creative Direction
- Tone preset: polished
- Creative direction: warm storybook product film — soft light, indigo accent, gentle pacing
- Interpretation: soft crossfades, typewriter dialogue as motion hero, restrained chips
- Angle: headline is the hook; VN choice-click proves the product; stats quietly flex
- Hook: badge + two-line headline on light canvas
- Outro: "No sign-up. No payment." + URL
- Avoid: generic SaaS language, dark/heavy looks (product is light and warm), abstract filler

## Visual Identity
- Background: #f8fafc light canvas with soft indigo radial blobs
- Text: #0F172A ink, muted #64748B, line #E2E8F0
- Accent: #4F46E5 (headline, CTA), #6366F1 (badge)
- Display font: Inter; mono: JetBrains Mono
- Visual references: hero headline layout, VN dialogue plate, choice buttons, stat rows

## Storyboard
Contract = `brag-plan.md`. Scenes: 1 Headline hook 5s · 2 VN player 7s · 3 Stats 4s · 4 Outro 4s.

## Audio
- Role: warm low bed, gentle accents
- Music: bundled `happy-beats-business-moves-vol-10-by-ende-dot-app.mp3` (in `composition/assets/music/`)
- Music treatment: 1s fade-in, low, clean fade on URL
- Music cue guidance: run `npx hyperframes beats`; lock choice-click + stat pops to strong cues (±0.15s)
- Audio-reactive treatment: subtle; indigo blob glow breathes with RMS. No waveform visuals.
- Audio-coupled moments: typewriter key ticks, choice click on beat, stat pops beat-grid, two outro hits
- SFX selection guidance: sparse, motion-matched; keyboard ticks, one click, gentle pops
- Exact SFX: Hyperframes chooses from implemented motion
- Audio files: already copied into `composition/assets/`

## Deviations (post-render)
- Audio-reactive: skipped (helper not wired). Upgrade: RMS-drive blob glow.
- Beat sync: natural readability timing; beats detected, no hard locks.
- Type floor + hold warnings: accepted — texture labels and 20s cap (same posture as Axiomara/COCOK runs).
