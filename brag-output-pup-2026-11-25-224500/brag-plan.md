# Brag Plan: PUP

## What is this app?
Production bowel-movement tracker live on Google Play — offline-first, guest-first React Native app with an 8-app monorepo behind it. Warm, witty, honest.

## The angle
Lead with the product's own uncomfortable truth: "A health tracker people avoid is a failed health tracker." Then prove PUP isn't one — log in seconds with no account, the offline promise verbatim, the 8-app machine behind it, and the restraint (67 test files, two API versions coexisting, zero paywalls in V2).

## Hook (first 2-3 seconds)
Warm cream #FFF8E8. The case-study line lands hard: "A health tracker people avoid" / "is a failed health tracker." — second half in brand orange #F79F59. PUP wordmark + "Live on Google Play" pill below.

## Key moments (the middle)
- Phone frame with the actual log form: Bristol type chips 1–7 (chip 4 taps), toilet position, duration, Save — the core loop in one gesture.
- Offline banner verbatim: "Saved on this device. We will sync when you are online." — the product promise the code keeps.
- Monorepo grid: 8 deployable apps ticking in (pup-rn, backend, backend-cf, updates-cf, backoffice, landing, android, pup-ios).
- Proof cards: 67 test files · V1 + V2 side by side (/api frozen, /api/v2 growing) · 0 paywalls in V2.

## Outro / punchline
"Live on Google Play." then `play.google.com/store/apps/details?id=id.my.pup`.

## User flow worth showing
Open app (no account) → tap Bristol type → Save → "Saved on this device" banner. Entry → key action → result.

## Tone
- Preset: polished
- Creative direction: warm honest product film — cream canvas, brand orange, playful but not silly
- Interpretation: soft crossfades, the phone mock as motion hero, chips on beats; warmth and plain speech over flash.

## Format: landscape — 1920x1080
## Duration: 30s

## Visual identity (from DESIGN.md — normative)
- Background: #FFF8E8 (bg), warm #F5E8C8
- Card: #FFFBF5, border #E0D5C3, divider #EDE5D4
- Ink: #2D2416 (foreground), secondary #988F7F, muted #ABA090
- Brand: #F79F59, deep #99650E, highlight #FFE992
- Primary: #443D31, primary-on #FFFBF5
- Bristol: normal #388E3C, warning #E65100, alert #D32F2F; gold #F4A820
- Display font: Instrument Sans not bundled — Inter as video face (state in brief)
- Mono: JetBrains Mono
- Strongest visual element: phone log form with Bristol chips; offline banner

## Share copy (draft)
A health tracker people avoid is a failed health tracker. PUP: log in seconds, works offline, no account needed — live on Google Play, 8 apps, 67 test files, zero paywalls in V2.

## Audio direction
- Role: warm playful bed, light accents
- Music: bundled happy-beats track vol-11
- Music treatment: fade in 1s, low, clean fade on Play Store URL
- Music cue guidance: `npx hyperframes beats`; lock Bristol tap + banner + stat pops to strong cues
- Audio-reactive treatment: subtle; brand-orange glow on phone breathes with RMS. No waveform visuals.
- SFX posture: light — key ticks on typing, soft taps for chips/cards, one satisfying save ding, two outro hits
- Audio-coupled moments: chip taps on beats, save click on strong cue, stat sequence beat-grid, banner reveal on swell
- Restraint rule: nothing on holds; never over the bed

## Storyboard

### Scene 1 — Truth hook — 5s
Cream bg, soft highlight blob. Line 1 "A health tracker people avoid" ink, line 2 "is a failed health tracker." orange, both large. PUP wordmark pill + "LIVE ON GOOGLE PLAY" mono badge. Sequential/interaction: yes — two lines, badge. Audio intent: bed enters, tick per line. Audio-coupled idea: line reveals on beats.

### Scene 2 — The log loop — 6s
Phone frame (warm card screen): "New log" title, Bristol type row 1–7 chips (chip 4 highlighted green #388E3C after tap), position row, duration row, orange Save button. Simulated tap on chip 4, then Save. Sequential/interaction: yes — rows, chip tap, save. Audio intent: soft taps, one save ding on strong cue. Audio-coupled idea: tap + save click on cues.

### Scene 3 — Offline promise — 5s
Warm banner card slides up with verbatim line: "Saved on this device. We will sync when you are online." Below: "Guest-first — opens and logs with no account." Sequential/interaction: yes — banner, then subline. Audio intent: warm swell, gentle. Audio-coupled idea: banner on strong cue.

### Scene 4 — Eight apps — 6s
"One monorepo. Eight deployable apps." Grid of 8 chips ticking in: pup-rn (RN + Expo), backend (NestJS + Prisma), backend-cf, updates-cf (Workers), backoffice, landing (Astro), android, pup-ios. Sequential/interaction: yes — 8 chips on beats. Audio intent: light taps per chip. Audio-coupled idea: chip sequence on beats[].

### Scene 5 — Proof — 4s
Three cards: "67 / test files" · "2 / API versions side by side" · "0 / paywalls in V2". Sequential/interaction: yes — 3 cards. Audio intent: pops. Audio-coupled idea: card sequence.

### Scene 6 — Outro — 4s
Cream. "Live on Google Play." ink + orange, pill `play.google.com/store/apps/details?id=id.my.pup`. Sequential/interaction: yes — line, pill. Audio intent: two low hits, bed fades. Audio-coupled idea: line hits.

Total: 30s
