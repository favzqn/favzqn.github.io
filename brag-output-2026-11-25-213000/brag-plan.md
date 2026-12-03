# Brag Plan: Axiomara

## What is this app?
Interactive Discrete Mathematics Simulator — a browser "virtual math laboratory" where abstract concepts (sets, logic, Karnaugh maps, graphs) become interactive D3 visualizations across 11 modules, zero backend servers.

## The angle
A calm, precise product film for a tool that makes beautiful math visible. No hype, no SaaS language — the hook is the visuals themselves: a Venn diagram drawing itself, a truth table evaluating step by step. The punchline is the audacious simplicity: 11 modules, 0 servers.

## Hook (first 2-3 seconds)
Near-black screen. Two emerald Venn circles draw themselves and overlap — the intersection fills with the accent color — as the word "Axiomara" types in with JetBrains Mono. Subtitle: "Discrete Mathematics Simulator".

## Key moments (the middle)
- The home grid: 11 module cards (Set Theory, Logic, Boolean Algebra, Combinatorics, Relations, Functions, Induction, Pigeonhole, Inclusion-Exclusion, Recurrence Relations, Graph Algorithms) arriving in a staggered beat-grid sequence.
- Set Theory module: live Venn diagram — union/intersection labels in KaTeX updating as the set editor changes.
- Logic module: a truth table evaluating row by row with a step counter ticking, expression tree beside it.
- Boolean module: a Karnaugh map with a group highlight sweeping over the 1-cells.

## Outro / punchline
"11 modules. 0 backend servers." then the URL `favzqn.github.io/axiomara`.

## User worth showing
Entry (home grid) → key action (open Set Theory, edit sets) → result (Venn diagram + KaTeX update live). Centerpiece scenes show the working tool, not marketing copy.

## Tone
- Preset: polished
- Creative direction: quiet premium product film for a digital math laboratory
- Interpretation: soft crossfades, deliberate holds for readability, restrained motion, emerald-on-black precision. Energy comes from the math animating, not from flash cuts.

## Format: landscape — 1920x1080
## Duration: 20s

## Visual identity (from the project)
- Background: hsl(240 10% 3.9%) dark / hsl(0 0% 100%) light — use dark theme
- Accent: hsl(160 84% 39%) (emerald, theme-color #059669)
- Text: hsl(0 0% 98%)
- Display font: Inter (700)
- Body font: Inter; mono accents: JetBrains Mono
- Strongest visual element: D3 Venn diagrams, truth tables, Karnaugh maps; the 11-card module grid

## Share copy (draft)
Discrete math you can poke: 11 interactive modules — Venn diagrams, truth tables, Karnaugh maps, Dijkstra — running in the browser with zero backend. Axiomara is free and open source.

## Audio direction
- Role: warm low bed with sparse professional accents
- Music: happy-beats-business-moves track (bundled), calm confident mid-tempo
- Music treatment: fade in over first 1s, sit low under the film, clean fade on final URL card
- Music cue guidance: run `npx hyperframes beats` at composition time; target 1-3 strong cues for the module-grid stagger, Venn reveal, and outro line
- Audio-reactive treatment: subtle; emerald accent glow breathes slightly with music RMS on the hero title and Venn. No waveform/equalizer visuals.
- SFX posture: sparse — soft UI ticks for truth-table rows, one clean whoosh on Venn draw, gentle card taps for grid stagger
- Audio-coupled moments: Venn circles drawing (whoosh), truth table rows ticking (UI ticks), module cards (soft taps on beats), outro counter "11 / 0" (two low hits)
- Restraint rule: no SFX on holds; never louder than the music bed

## Storyboard

### Scene 1 — Hero hook — 4s
Dark hsl(240 10% 3.9%) field. Two emerald Venn circles stroke-draw in and overlap; intersection fills emerald at low opacity. "Axiomara" (Inter 700, large) fades up; below it JetBrains Mono subtitle "Discrete Mathematics Simulator" types out. Sequential/interaction: yes — circles draw, then title, then subtitle types. Audio intent: one soft whoosh on the draw, low bed enters. Audio-coupled idea: subtitle typing with key ticks.

### Scene 2 — The lab: 11 modules — 4s
Home module grid recreated from the product: 11 cards with lucide-style icons and real module names/descriptions, staggered in one-by-one on beat grid, slight scale/fade. Sequential/interaction: yes — 11 cards arrive sequentially. Audio intent: gentle rhythmic taps aligned to beats. Audio-coupled idea: card-by-card sequence snapping to beats[].

### Scene 3 — Set Theory in action — 5s
Recreate the Sets module UI: inline set editor {1,2,3} ∪ {2,3,4} with KaTeX result, and a live D3-style Venn diagram — circles draw, intersection highlights emerald, label "A ∩ B = {2, 3}" settles. Sequential/interaction: yes — edit, then diagram responds. Audio intent: precise, satisfying; one soft confirmation tick when the result settles. Audio-coupled idea: KaTeX result update on a strong cue.

### Scene 4 — Truth tables that think — 4s
Logic module: expression "p → q" in mono, truth table with 4 rows evaluating one by one (row highlight sweeping down), a step counter ticking 1→4, AST expression tree drawing beside it. Sequential/interaction: yes — 4 rows on consecutive beats. Audio intent: dry precise ticks per row. Audio-coupled idea: counter ticks + row reveals beat-grid locked.

### Scene 5 — Outro punchline — 3s
Hard cut to near-black. Big Inter line: "11 modules." beat, then "0 backend servers." Second line in emerald. Then URL `favzqn.github.io/axiomara` in JetBrains Mono. Sequential/interaction: yes — two lines, then URL. Audio intent: two low hits, bed fades clean. Audio-coupled idea: two-line count-up hits.

Total: 20s
