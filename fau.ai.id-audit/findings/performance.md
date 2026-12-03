# Performance audit — https://fau.ai.id/

## Method / limitation

- Lighthouse **13.5.0** local runs (plugin pinned version), Chromium headless, sandbox enabled (`chromium_sandbox_enabled() == True`).
- Raw LHRs kept at `perf/lhr-mobile.json`, `perf/lhr-desktop.json`, `perf/lhr-article.json` (runner: `perf/run_lh.py`, reuses plugin `build_local_cmd` + SSRF guard).
- **Lab only. No Google API key → PSI keyless quota exceeded (`perf/psi.json` error), no CrUX field data, no p75 real-user CWV.** All numbers below are single-run lab estimates under simulated throttling (mobile: RTT 150 ms, 1.6 Mbps, 4× CPU slowdown; desktop: RTT 40 ms, 10 Mbps, no slowdown). Field data must be validated later (CrUX Vis / PSI with key).
- Fetch time 2026-12-03.

## Scores

| Page | Strategy | Performance score |
|---|---|---|
| `/` | mobile | **98/100** |
| `/` | desktop | **100/100** |
| `/attention-stack/` | mobile | **99/100** |

## Core Web Vitals (lab)

Thresholds: LCP ≤2.5 s good / INP ≤200 ms good / CLS ≤0.1 good. INP not reported by Lighthouse (lab proxy = TBT).

| Metric | `/` mobile | `/` desktop | `/attention-stack/` mobile | Status |
|---|---|---|---|---|
| LCP | 1.91 s | 0.57 s | 1.79 s | **PASS** (≤2.5 s) |
| CLS | 0 | 0 | 0 | **PASS** (≤0.1) |
| TBT (INP proxy) | 0 ms | 0 ms | 0 ms | **PASS** |
| FCP | 1.91 s | 0.57 s | 1.78 s | — |
| Speed Index | 1.91 s | 0.57 s | 1.78 s | — |
| TTFB (root document) | 80 ms | 70 ms | 116 ms | PASS (≤0.8 s) |
| Total byte weight | 53.8 KB | 52.9 KB | 50.2 KB | very light |
| Requests | 17 | 21 | — | — |

No Lighthouse binary audit failed on any run (0 failed opportunities/diagnostics).

## LCP diagnosis (Lighthouse 13 `lcp-breakdown-insight`)

- LCP element = **text paragraph**, not image: `div.page-content > main > div.about > p` ("I was previously a Senior Software Engineer in Test at Fra…"). Article page: paragraph in `main`.
- Subparts (mobile `/`): time-to-first-byte **140 ms**, element render delay **260 ms**; desktop: TTFB 136 ms + render delay 275 ms; article mobile: TTFB 183 ms + render delay 369 ms. No image resource load delay/duration (text LCP).
- LCP = FCP on all runs → single paint gated by CSS + font readiness, not by image bytes.

## Bottlenecks observed (all minor; nothing in "needs improvement" band)

1. **`/fonts/Inter.woff2` = 345,588 B** full variable font, latin `unicode-range` subset only in CSS but file itself unsubset. Largest single asset on the page (Besley-Italic.woff2 = 64 KB). Preloaded high priority, `font-display: swap`, `Cache-Control: public, max-age=31536000, immutable`. LHR shows load 223→346 ms (cached/h2), so today it does not move LCP — but on slow networks it is the main byte cost after HTML.
2. **Inline `<script>` block ~33 KB** (posts JSON array + search/copy modal IIFE) plus ~8 KB other inline scripts. Mobile main-thread work 566 ms, boot-up 101 ms, **one 80 ms unattributable long task** at ~998 ms (guidance: chunk <50 ms). Desktop main thread 89 ms, no long tasks. TBT still 0 ms → no INP risk today.
3. **HTML not edge-cached**: `Server-Timing cfCacheStatus="DYNAMIC"`, `Cache-Control: public, max-age=0, must-revalidate`. TTFB already 70–140 ms from CF edge, so impact small; repeated visits revalidate HTML while `/fonts/*`, `/_astro/*`, `/assets/*`, images are immutable-cached.
4. Third parties all async: `plausible.io/js/script.js` (defer, 1.9 KB), `static.cloudflareinsights.com/beacon.min.js` (module, 10.5 KB), `/cdn-cgi/scripts/.../email-decode.min.js` (916 B). None render-blocking; none show in TBT.
5. Render-blocking: single stylesheet `/_astro/index.BdQZse9w.css` (19.9 KB raw / 5.1 KB transfer). No unused CSS/JS (`unused-css-rules` 1, `unused-javascript` 1).

## Good / already done (evidence)

- All 10 `<img>`: WebP + `srcset` 1x/2x/3x + `loading="lazy"` + `decoding="async"` + explicit dimensions → CLS 0, `unsized-images` pass.
- Fonts preloaded via `Link` response header + `<link rel=preload>`, `font-display: swap` → `font-display-insight` estimated savings 0 ms.
- Dark-mode critical style block inlined before stylesheet (no flash → CLS 0).
- No FID anywhere — INP is the interactivity metric (Lighthouse reports TBT as lab proxy only).

## Prioritized recommendations

| # | Action | Expected impact | Effort |
|---|---|---|---|
| 1 | Subset `Inter.woff2` (latin, weights actually used, e.g. fonttools `subset --flavor=woff2 --unicodes=U+0000-00FF...`) or split variable axes; keep preload + swap | −200–300 KB transferred font on first visit; faster text paint on slow networks | Low |
| 2 | Defer search-modal init / move posts JSON out of inline `<script>` (external `type=module` or fetch); keep handler tasks <50 ms | Removes 80 ms long task, cuts main-thread 566 ms; headroom for INP under load | Low |
| 3 | Get a Google API key → PSI + `crux_history.py`, or watch [CrUX Vis](https://cruxvis.withgoogle.com) for p75 LCP/INP/CLS | Lab numbers only today; field p75 is what Google ranks on | Low (config) |
| 4 | Optional: edge-cache HTML (CF Pages cache rule / `Cache-Control: public, s-maxage=60, stale-while-revalidate=…`) since content is static + auto-purge on deploy | Lower repeat TTFB; current 70–140 ms already good | Low |
| 5 | Do nothing about LCP render delay (260–370 ms) unless field LCP degrades — CSS+font path already ≤2.5 s in lab | — | — |

## Verification

- Re-run: `claude-seo run lighthouse_agentic.py https://fau.ai.id/ --local --categories performance --json` (summary) or `python perf/run_lh.py <url> <out.json> mobile` (full LHR).
- Pass criteria to re-check after changes: mobile LCP ≤2.5 s, CLS ≤0.1, TBT 0 ms, no binary audit failures, `long-tasks` empty or <50 ms.
- Field: PSI/CrUX p75 LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1 on 28-day window.
