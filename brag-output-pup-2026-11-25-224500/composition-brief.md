# Hyperframes Composition Brief: PUP

## Objective
30s launch-style brag video for PUP, bowel-movement tracker live on Google Play.

## Output
- Composition directory: `brag-output-pup-2026-11-25-224500/composition/`
- Rendered video: `brag-output-pup-2026-11-25-224500/brag.mp4`
- Format: landscape — 1920x1080
- Duration: 30s (explicitly requested longer cut)

## Source Material
- Project root: /tmp/pup (github.com/pup-my-id/pup, live play.google.com/store/apps/details?id=id.my.pup)
- Primary files read: README.md, PRODUCT/DESIGN.md tokens, src/content case study
- Product name: PUP
- Tagline / strongest claim: "A health tracker people avoid is a failed health tracker."
- Key UI moment to recreate: phone log form (Bristol chips 1–7, position, duration, Save) + offline banner
- Copy verbatim:
  - "A health tracker people avoid is a failed health tracker."
  - "Saved on this device. We will sync when you are online."
  - "Live on Google Play" / metrics: 8 apps, 67 test files, V2 free-only
  - URL: play.google.com/store/apps/details?id=id.my.pup

## Creative Direction
- Tone preset: polished
- Creative direction: warm honest product film — cream canvas, brand orange, playful but not silly
- Interpretation: soft crossfades, phone mock as motion hero, chips on beats
- Angle: uncomfortable truth as hook; product proves it with the log loop + offline promise + the 8-app machine
- Hook: two-line truth, second half orange
- Outro: "Live on Google Play." + store URL
- Avoid: generic SaaS language, medical/clinical coldness, abstract filler

## Visual Identity
- Background: #FFF8E8, warm variant #F5E8C8
- Card: #FFFBF5, border #E0D5C3
- Ink: #2D2416, secondary #988F7F, muted #ABA090
- Brand: #F79F59, deep #99650E, highlight #FFE992
- Bristol green #388E3C (selected chip)
- Display font: Inter (Instrument Sans not bundled — closest available; state deviation)
- Mono: JetBrains Mono
- Visual references: DESIGN.md warm tokens, log form rows, offline banner, 8-app grid

## Storyboard
Contract = `brag-plan.md`. Scenes: 1 Truth hook 5s · 2 Log loop 6s · 3 Offline promise 5s · 4 Eight apps 6s · 5 Proof 4s · 6 Outro 4s.

## Audio
- Role: warm playful bed, light accents
- Music: bundled `happy-beats-business-moves-vol-11-by-ende-dot-app.mp3` (in `composition/assets/music/`)
- Music treatment: 1s fade-in, low, clean fade on store URL
- Music cue guidance: run `npx hyperframes beats`; lock chip tap + save ding + banner + stat pops to strong cues (±0.15s)
- Audio-reactive treatment: subtle; brand-orange phone glow breathes with RMS. No waveform visuals.
- Audio-coupled moments: chip taps beat-grid, save click on strong cue, banner on swell, stat sequence, two outro hits
- SFX selection guidance: light, motion-matched — taps, one save ding, gentle pops
- Exact SFX: Hyperframes chooses from implemented motion
- Audio files: copied into `composition/assets/`

## Deviations (post-render)
- Audio-reactive: skipped (helper not wired). Upgrade: RMS-drive phone glow.
- Beat sync: natural readability timing; beats detected, no hard locks.
- Display font: Inter instead of Instrument Sans (not in HyperFrames bundle). Upgrade: `@font-face` woff2 into `assets/fonts/`.
- Type floor + hold warnings: accepted — texture labels; outro URL long-hold under 2s floor at 30s cap (same posture as prior runs).
