# Visual / Mobile / Accessibility — https://fau.ai.id/

Agent: seo-visual (claude-seo 2.7.1). Date: 2025-12-03.
Browser: playwright-chromium via `guarded_chromium`, sandbox reported `true`.
Note: page rendered WITH browser sandbox (no sandbox warning emitted).

## Screenshots
- `screenshots/fau_ai_id_desktop.png` (1920×1080)
- `screenshots/fau_ai_id_laptop.png` (1366×768)
- `screenshots/fau_ai_id_tablet.png` (768×1024)
- `screenshots/fau_ai_id_mobile.png` (375×812)
- `screenshots/fau_ai_id_mobile_atf.png`, `screenshots/fau_ai_id_desktop_atf.png`, `screenshots/fau_ai_id_320_atf.png` (above-the-fold clips)

## Above-the-fold
- H1 `I build software products, backend systems, and developer tools` visible without scroll: mobile top=216px (28px font), desktop top=180px (40px font). PASS.
- Primary CTA: hero action buttons `Hire me` (82×38) and `Resume ↗` (89×38) sit at y=1920 mobile / y=1290 desktop — BELOW the fold (812 / 1080). `analyze_visual.py` reports `CTA Visible: MISSING`.
- Only above-fold conversion path: `.status-pill` link → `/hire`, 335×60 mobile / 672×38 desktop, text 13px. Works, but styled as status badge, not button.
- Hero loads: first images `complete: true`, all `<img>` carry `width`/`height` attrs (CLS-safe). No console errors, no render diagnostics.
- No overlapping/overflowing elements at 320/375/768/1920 (0 elements exceed viewport width).

## Mobile responsiveness
- Horizontal scroll: NONE at 320, 375, 768, 1920 (`scrollWidth == innerWidth`).
- Nav: plain link row visible at every width, no hamburger needed. At 320px links end at x=299 — fits, tight.
- Base font 15px — below 16px mobile readability guidance.
- Text readable without zoom otherwise; no text under 12px in mobile viewport.

## Touch targets (WCAG 2.2 AA SC 2.5.8 = 24×24 min; 48×48 guideline)
- Nav links (Hire Me/Projects/Experience/Blog/Garden): 46–67 × **23px** @375; 24px @768; 26px @1920.
- Footer/social links (Tokopedia, Shopee, LinkedIn, GitHub, email, experience…): 36–76 × **16–19px**.
- `⌘K` search button: 30×23, font 11.2px.
- Testimonial name links: height **16px**.
- Strict 2.5.8: likely satisfied via "spacing" exception (24px circles around targets do not intersect). Still far below 48px guideline → mis-taps likely.

## Accessibility tree / semantics (`agent_ux_check.py`)
- score 100/100, 418 a11y nodes, 35 interactive, **0 unnamed interactive**, 0 div-onclick widgets, 6 landmarks, 2 real buttons, 34 real anchors. PASS.

## Contrast (WCAG 1.4.3 text, 1.4.11 non-text)
- Text contrast: **67 elements checked, 0 fails** (4.5:1 / 3:1 thresholds by size). PASS.
- Focus indicator: keyboard Tab gives `outline: solid 2px rgba(45,33,20,0.28)` on `rgb(250,246,238)` bg → blended ring ≈ `rgb(193,186,177)`, contrast **1.78:1**. FAIL 1.4.11 (needs 3:1); also under 2.4.13 AAA. Ring exists but nearly invisible.

## Images
- 10 homepage `<img>` all have empty `alt=""`. A11y-correct if decorative (avatars adjacent to visible names), but crawler records `images_missing_alt: 10` → image-SEO gap.

## Findings (top)
1. **medium** — Hero primary CTAs below fold; only above-fold path is status-pill.
2. **medium** — Focus ring contrast 1.78:1, fails 1.4.11.
3. **low** — Base font 15px < 16px.
4. **low** — Touch targets 16–23px tall, below 48px guideline.
5. **low** — 10 images empty alt, flagged missing by crawler.

Raw evidence: `raw/mobile_checks.json`, `raw/contrast.json`, `raw/narrow.json`, `raw/focus.json`, `raw/pill.json`, `raw/agent_ux.json`, `raw/analyze_visual.json`, `raw/render_homepage.json`.
