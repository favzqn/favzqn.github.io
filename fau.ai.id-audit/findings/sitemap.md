# Sitemap Audit — https://fau.ai.id/

Source: Stage-0 `raw/sitemap-discovery.json`, `raw/sitemap-expand.json`, `raw/sitemap-0.xml`, `raw/crawl-summary.json` + direct fetches. No Google Search Console credentials.

## Structure

| Item | Result |
|------|--------|
| robots.txt declares sitemap | PASS — `Sitemap: https://fau.ai.id/sitemap-index.xml` |
| Index reachable, valid XML | PASS — 200, `sitemapindex`, 180 bytes, 1 child |
| Child file valid | PASS — `https://fau.ai.id/sitemap-0.xml`, 200, `urlset`, 17,896 bytes |
| Nested index | PASS — child is urlset, not index |
| URL count | PASS — 192 URLs / 192 unique (limit 50,000) |
| File size | PASS — 17.9 KB (limit 50 MB) |
| Duplicates (within/across) | PASS — 0 / 0 |
| Invalid `<loc>` | PASS — 0 |
| Cross-host URLs | PASS — 0 |
| Tokens/session IDs in URLs | PASS — 0 |
| `priority` / `changefreq` (deprecated) | PASS — 0 occurrences |
| `lastmod` present | FAIL — 0 of 192 URLs have `<lastmod>` |
| URL style | PASS — trailing-slash URLs match page canonicals |

## Coverage vs crawl

- Crawl truncated at 100-page cap (`truncated: true`); sitemap has 192 URLs.
- Crawled 200-pages in sitemap: 99 / 99 — **0 missing pages** (every crawled indexable URL is listed).
- Sitemap URLs not crawled: 93 (all accounted in `uncrawled_sitemap_urls`, 0 unaccounted).
- Status checks: 20 / 20 `sample_urls` → 200. Spot-check of 6 uncrawled URLs → 200. Total verified 26 / 192 (13.5%); remaining 93 unverified — data limit, no failures observed.
- Sitemap URL returning 404/redirect: none observed in verified subset.
- Crawl 404 `https://fau.ai.id/cdn-cgi/l/email-protection` — not in sitemap (correct), but linked from 4 pages (Cloudflare email obfuscation artifact).

## Quality gates

- Location pages: 0 → thresholds N/A.
- Thin pages in sitemap: 40 URLs under 300 words (mostly `/garden/` concept+entity pages) — below-threshold content listed for indexing.
- 88 crawled pages share one boilerplate meta description (content finding; weakens sitemap-listed page differentiation).

## Data limits

- No GSC → no `lastmod`-indexing or discovered-not-in-sitemap signal from Google.
- Status verified for 26 / 192 URLs only (crawl cap + per-run curl budget); lower bounds only.
