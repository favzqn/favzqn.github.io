# Brag Plan: COCOK

## What is this app?
B2B financial reconciliation platform for Indonesian businesses — bank/gateway/e-wallet statements in, auto-matched transactions and a small exceptions queue out. Go + Next.js, multi-tenant, audit-grade.

## The angle
Enterprise fintech ops reel. The pitch is the tagline itself, delivered deadpan in three beats, then the product proving it: a scored match card turning green, only the leftovers going amber. Numbers do the bragging (p95 9.4ms, 0% errors).

## Hook (first 2-3 seconds)
Deep navy field. The product's own tagline lands line by line: "Import financial data from anywhere." → "Automatically reconcile everything." → "Investigate only what doesn't match." Third line hits in amber.

## Key moments (the middle)
- The pipeline as five chips lighting in sequence: CSV statements → Ingest → Normalize → Deterministic matching → splits into Reports (green) / Exceptions (amber).
- Reconciliation card: bank row Rp1.250.000 vs gateway row Rp1.250.000, score bar fills to 0.97, green MATCHED stamp lands.
- Exceptions queue: 8 amber "needs review" rows tick in — only the unmatched.

## Outro / punchline
"p95 9.4ms. 0% errors." then COCOK + `github.com/favzqn/cocok`.

## User flow worth showing
Upload CSV → typed import batch → match run → green matched + amber exceptions queue. Centerpiece scenes show the working UI, not marketing copy.

## Tone
- Preset: polished
- Creative direction: enterprise fintech ops reel — tabular numbers, restrained status colors, no hype
- Interpretation: soft crossfades, deliberate holds, motion only where data moves. Calm confidence; the amber/green states carry the energy.

## Format: landscape — 1920x1080
## Duration: 20s

## Visual identity (from the project)
- Background: #f6f7f9 (canvas) / #0a1628 (navy-950) for hero+outro
- Text: #101828 (ink) on light, #ffffff on navy
- Accents: #067647 (matched), #b54708 (review), #b42318 (alert — sparing)
- Surface: #ffffff, line #e4e7ec, ink-muted #475467
- Display font: system sans stack (ui-sans-serif/system-ui) — Inter as video face
- Mono for money: JetBrains Mono (tabular)
- Strongest visual element: match score card with green stamp; amber exceptions rows

## Share copy (draft)
Import from anywhere. Reconcile everything. Investigate only what doesn't match. COCOK's MVP: full pipeline in 7 phases, p95 9.4ms, 0% errors under load.

## Audio direction
- Role: low professional bed, sparse accents
- Music: bundled happy-beats track vol-9 (different from Axiomara's vol-1)
- Music treatment: fade in 1s, sit low, clean fade on URL card
- Music cue guidance: `npx hyperframes beats` at composition; lock the MATCHED stamp + outro lines to strong cues
- Audio-reactive treatment: subtle; green score bar presence breathes slightly with RMS. No waveform visuals.
- SFX posture: sparse — soft ticks for pipeline chips, one satisfying stamp hit on MATCHED, dry ticks for exception rows
- Audio-coupled moments: pipeline chips on beats, score counter ticking to 0.97, stamp on strong cue, two outro hits
- Restraint rule: nothing on holds; SFX never overpowers the bed

## Storyboard

### Scene 1 — Tagline hook — 5s
Navy #0a1628. Three tagline lines fade/blur in sequence, third line in amber #b54708. Small mono kicker "COCOK · reconciliation" top. Sequential/interaction: yes — three lines, one by one. Audio intent: low bed enters, one soft tick per line. Audio-coupled idea: line reveals on beats.

### Scene 2 — Pipeline — 5s
Canvas #f6f7f9. Five chips arrive left-to-right with connecting lines drawing: "CSV statements" → "Ingest" → "Normalize" → "Deterministic matching" → branch to green "Reports" chip and amber "Exceptions" chip. Sequential/interaction: yes — 5 chips + 2 branch chips on beats. Audio intent: dry ticks per chip. Audio-coupled idea: card sequence snapping to beats[].

### Scene 3 — Match card — 5s
White surface card: bank row "12 Mar · TRANSFER · Rp1.250.000" over gateway row "12 Mar · SETTLEMENT · Rp1.250.000". Score bar fills 0 → 0.97 (mono counter), green #067647 MATCHED stamp scales in. Sequential/interaction: yes — rows, bar fill, stamp. Audio intent: counter ticks, one satisfying stamp hit on the strong cue. Audio-coupled idea: stamp lands on strongCue.

### Scene 4 — Exceptions queue — 3s
Amber-tagged rows tick in: "8 unmatched · needs review" with row count ticking 1→8. Caption: "only what doesn't match". Sequential/interaction: yes — rows one by one. Audio intent: dry ticks. Audio-coupled idea: row sequence on beats.

### Scene 5 — Outro — 2s
Navy. "p95 9.4ms." white, "0% errors." green. Then `github.com/favzqn/cocok` mono. Sequential/interaction: yes — two lines, URL. Audio intent: two low hits, bed fades. Audio-coupled idea: line hits.

Total: 20s
