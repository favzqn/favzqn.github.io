# Backlink profile audit — https://fau.ai.id/

**Tier 0 only** (Common Crawl + verify crawler). Moz/Bing/Keywords Everywhere not configured → DA/PA, spam score, anchor distribution, follow/nofollow, link velocity, geo: **not measured** (left null, never invented).
**Backlink Health Score: INSUFFICIENT DATA** — 0/7 scoring factors have data (need ≥4 for numeric score). No misleading number emitted.

## Source coverage

| Source | Status | Data | Label |
|---|---|---|---|
| Common Crawl web graph | Ran OK | `fau.ai.id` absent: `in_crawl=false`, `in_rankings=false`, all metrics null | CC domain-level (confidence: 0.50) |
| Common Crawl (origin check) | Ran OK | `favzqn.github.io` also absent, all null | CC domain-level (confidence: 0.50) |
| Verify crawler | Skipped | No known inbound link list provided → nothing to verify | not-assessed |
| Moz API | Unavailable | No `MOZ_API_KEY` | not-assessed |
| Bing Webmaster | Unavailable | No `BING_WEBMASTER_API_KEY` | not-assessed |
| Keywords Everywhere | Unavailable | No key | not-assessed |

Freshness: CC release `cc-main-2026-sep-oct-nov` (3 crawl months; script picks newest listed release, source https://commoncrawl.org/web-graphs).

## Authority (Common Crawl domain-level, confidence: 0.50)

| Metric | Value | Rating |
|---|---|---|
| in_crawl | false | warn |
| in_rankings | false | warn |
| PageRank / rank | null / null | n/a |
| Harmonic centrality / rank | null / null | n/a |

Validator rule (validate_backlink_report.py): domain absent from CC ≠ low authority → means CC has not crawled/indexed it yet. Could be new, niche, geo-specific (`.id`), or simply unlinked. Do not report as authority failure.

## Anchor text / toxicity / velocity / geo

| Factor | Data | Source |
|---|---|---|
| Referring domain count | null | not-assessed (CC gives none directly) |
| Domain quality distribution | null | not-assessed |
| Anchor text naturalness | null | not-assessed |
| Toxic link ratio | null | not-assessed |
| Link velocity trend | null | not-assessed |
| Follow/nofollow ratio | null | not-assessed |
| Geographic relevance | null | not-assessed |

## Verification

No inbound candidates. `verify_backlinks.py` needs a known-links file (from Moz/DataForSEO/GSC export). Re-run when list exists.

## Outbound consistency (cached `raw/homepage.html`, parsed)

- 33 `<a>` total, **16 external** (0 `nofollow`; rel set = `noopener noreferrer` only). Manual check: homepage outbound count matches observed parse.
- Targets: 2 marketplace (Tokopedia, Shopee), 12 LinkedIn profiles, GitHub (`favzqn`), Astro, Chiri theme. Editorial → fine as-is, no nofollow needed.
- Reciprocal check: impossible (no verified inbound set) — skipped.

## Platform detection (observed HTML)

Static Astro build: `astro` marker present, no `wp-content`, no `shopify`. Cached Stage-0 `raw/homepage.html` reused, no re-fetch, no browser render → no sandbox caveat.

## Findings

1. **High — No measurable backlink profile at any configured source.** Tier 0 gives presence-only signals; 0/7 score factors. Blind to DA/PA, spam, anchors, velocity. *Fix:* free Moz API key (2,500 rows/mo, https://moz.com/products/api) → `moz_api.py metrics/domains/anchors`, or DataForSEO extension `./extensions/dataforseo/install.sh`. *Verify:* `backlinks_auth.py --check --json` shows `moz.available: true`, then metrics return non-null DA.
2. **Medium — No inbound links to verify.** Verify crawler idle without candidate list. *Fix:* export referring URLs (Moz/GSC), save to file, run `verify_backlinks.py --target https://fau.ai.id/ --links <file> --json`. *Verify:* results array non-empty with `status` per link.
3. **Low — `fau.ai.id` absent from CC web graph** (`in_crawl=false`, release `cc-main-2026-sep-oct-nov`). Not authority proof; may be crawl lag for new/small/geo site. *Fix:* earn crawl-worthy mentions (profiles, directories, guest posts) — same work fixes #1. *Verify:* re-run `commoncrawl_graph.py fau.ai.id --json` → `in_crawl: true`.
4. **Low — Origin `favzqn.github.io` also absent from CC graph.** Whole entity (apex + origin) unmeasured in CC. *Fix:* same as #3. *Verify:* `commoncrawl_graph.py favzqn.github.io --json` → `in_crawl: true`.
5. **Low — Outbound links carry equity with zero nofollow.** 16 external follow links (LinkedIn/GitHub/marketplace). Editorial, low risk; no action required unless paid/affiliate links added later. *Fix:* none now; mark future affiliate links `rel="nofollow sponsored"`. *Verify:* `grep -o 'nofollow' raw/homepage.html | wc -l` baseline = 0.

## Pre-delivery

- `validate_backlink_report.py --report raw/backlink_report_data.json --json` → **PASS** (1 info: CC-absent interpretation guard).
- Every claim source-labeled; nulls stay null; no numeric health score.
