# Brag Plan: Senara

## What is this app?
Free, nonprofit interactive story platform teaching life skills through visual-novel stories — pick a story, make choices, live the scenario. Static Astro site, 6 story worlds, 3 languages, zero servers.

## The angle
The product's own headline IS the hook: "Step into the story. You live it." Then show the thing — a VN scene where a line types out, choices appear, one gets picked — then the quiet flex: 6 worlds, 3 languages, 0 servers, no sign-up.

## Hook (first 2-3 seconds)
Light canvas with soft indigo blobs. Badge "FREE · NONPROFIT · NO SIGN-UP" then headline lands: "Step into the story." / "You live it." (second line indigo #4F46E5).

## Key moments (the middle)
- VN player scene: dialogue box types "Your choices decide where the story goes.", two choice buttons appear, cursor clicks one, line swaps — the actual product loop.
- Story-world chips ticking: Mental health · Money · Communication · Digital literacy · Relationships · Environment.
- Stats: 6 story worlds / 3 languages (id · en · ja) / 0 servers.

## Outro / punchline
"No sign-up. No payment." then `senara.wasmer.app`.

## User flow worth showing
Land → pick story → read line → click choice → story branches. VN scene is the centerpiece.

## Tone
- Preset: polished
- Creative direction: warm storybook product film — soft light, indigo accent, gentle pacing
- Interpretation: soft crossfades, typewriter dialogue as the motion hero, restrained chips; warmth over flash.

## Format: landscape — 1920x1080
## Duration: 20s

## Visual identity (from the project)
- Background: light canvas #f8fafc with soft indigo blob tints (site hero)
- Text: #0F172A ink, muted #64748B, line #E2E8F0
- Accent: #4F46E5 (headline span, CTA), #6366F1 (badge)
- Display font: Inter (site uses system/Tailwind stack)
- Mono accents: JetBrains Mono
- Strongest visual element: VN dialogue box with choice buttons (Monogatari player)

## Share copy (draft)
Step into the story — you live it. Senara: free interactive stories teaching life skills, 6 worlds, 3 languages, zero servers, no sign-up.

## Audio direction
- Role: warm low bed, gentle accents
- Music: bundled happy-beats track vol-10
- Music treatment: fade in 1s, low, clean fade on URL
- Music cue guidance: `npx hyperframes beats`; lock choice-click and stats to strong cues
- Audio-reactive treatment: subtle; indigo blob glow breathes with RMS. No waveform visuals.
- SFX posture: sparse — key ticks for typed dialogue, one soft click on choice select, gentle pops for stats
- Audio-coupled moments: typewriter line (key ticks), choice click on beat, stat pops on beats, two outro hits
- Restraint rule: nothing on holds; never over the bed

## Storyboard

### Scene 1 — Headline hook — 5s
Light canvas, soft indigo radial blobs. Badge "FREE · NONPROFIT · NO SIGN-UP" (#6366F1, letterspaced) fades in. Headline: "Step into the story." then "You live it." (#4F46E5) below it. Sequential/interaction: yes — badge, line 1, line 2. Audio intent: warm bed enters, one soft tick per line. Audio-coupled idea: line reveals on beats.

### Scene 2 — VN player — 7s
Recreate the Monogatari VN scene: dark-bottom dialogue plate with speaker tag, line typing out character by character: "Your choices decide where the story goes." Then two choice buttons appear: "Mental Health Hero" / "Empty Wallet, Full Dreams". Simulated cursor clicks button 1 → line swaps to "You live it — chapter 1 begins." Sequential/interaction: yes — type, choices, click, swap. Audio intent: key ticks on typing, one satisfying click. Audio-coupled idea: typing ticks + click on beat.

### Scene 3 — Stats — 4s
Three stat cards pop in sequence: "6 / story worlds", "3 / languages · id · en · ja", "0 / servers needed". Sequential/interaction: yes — 3 cards on beats. Audio intent: gentle pops. Audio-coupled idea: card sequence snapping to beats[].

### Scene 4 — Outro — 4s
Light canvas. "No sign-up. No payment." ink, then pill `senara.wasmer.app` indigo-bordered. Sequential/interaction: yes — line, pill. Audio intent: two low hits, bed fades clean. Audio-coupled idea: line hits.

Total: 20s
