# Technical SEO Findings — https://fau.ai.id/

Agent: seo-technical (claude-seo 2.7.1). Corpus: `raw/` Stage-0. Scripts: `transport_check.py`, `page_checks.py --file` (47 checks), sitemap discovery reused.

## Data limits (honest)

- Crawl truncated at 100 pages of 192 sitemap URLs (`truncated: true`, 0 errors). Site-wide counts LOWER BOUNDS.
- PageSpeed Insights: keyless quota rate-limited — no CWV lab/field numbers. No Google API key, CrUX, GSC, Moz/Bing/DataForSEO. CWV from source inspection only.
- `orphans_verified: false`.
- Homepage mode `raw` (SSR), `sandbox: null` — no sandbox warning triggered.

## Score: 82/100

| Category | Status |
|---|---|
| 1. Crawlability | PASS — robots 200, `Allow: /`, sitemap-index valid → sitemap-0.xml (192 URLs, 200), no noindex, 0 errors |
| 2. Indexability | PASS w/ issues — canonical self everywhere, 0 dup titles; 88 pages share 1 description; 40 pages <300w; www duplicate host |
| 3. Security | PASS w/ issues — TLS1.3 valid (Google Trust WE1, 89d), HSTS 1y+includeSubDomains, CSP present but weak, nosniff/XFO/referrer/permissions present |
| 4. URL structure | PASS — http→https 301 one hop, non-slash→slash 308 one hop, no chains, clean paths |
| 5. Mobile | PASS — viewport, image dimensions, lang=en-US |
| 6. Core Web Vitals | WARN — first homepage image lazy (LCP risk), fetchpriority=high on lazy imgs, PSI unavailable |
| 7. Structured data | PASS — 2 valid JSON-LD blocks: Person+WebSite, BreadcrumbList+ListItem; BlogPosting ×16; 0 invalid |
| 8. JavaScript rendering | PASS — static Astro SSR, `is_spa: false`, no JS gap |
| 9. IndexNow | ABSENT — no key in HTML/robots |

## Prioritized issues

### Medium

1. **www not consolidated** — `https://www.fau.ai.id/` 200, no 301 to apex. Canonical points to apex (mitigation). Cert SAN covers only apex. Fix: Cloudflare rule www→apex 301.
2. **88/100 pages share one meta description** (site default, 150 chars). No penalty, flat CTR. Fix: unique description per template/page.
3. **15/100 titles >60 chars** (max 98). Fix: cut `· Fauzan Fathurrahman` suffix on long titles.
4. **First homepage image lazy** — `loading="lazy"` on `/_astro/akshay.Ubjvh8yV_Z1xhPGD.webp`. LCP delay. Fix: eager + fetchpriority=high.
5. **Empty alt on content images** — 28 pages, 67 imgs (e.g. `/cloudfront/` `alt=""`). Homepage's 10 empty alts = decorative avatars (correct). Fix: descriptive alt on content images.
6. **40/100 pages <300 words** (garden notes, /blog, /cloudfront, /codeguru). Lower bound. Fix: consolidate stubs or add substance.

### Low

7. **CSP weak** — `script-src 'self' 'unsafe-inline' https:`, no `base-uri`. Fix: drop https: wildcard, nonce inline scripts, add base-uri + frame-ancestors.
8. **4 broken internal links → `/cdn-cgi/l/email-protection` (404)** — sources `/`, `/hire`, `/s3-object-lambda`, `/test-automation-at-scale`. Cloudflare email obfuscation; JS-less crawlers see 404. Fix: plain mailto: or confirm via GSC URL Inspection.
9. **No IndexNow** — Bing/Yandex/Naver push absent. Fix: key file + submit.
10. **HSTS no `preload`** — add only after all-subdomains HTTPS check + hstspreload.org submit.
11. **9 pages with 1 internal inlink** (`/emscripten`, garden entities). Fix: related-links blocks.
12. **fetchpriority="high" + loading="lazy" on same img** — contradictory. Fix: hero eager+high, below-fold lazy+auto.

### Info

13. Crawl truncated 100/192 — re-run full crawl before site-wide actions.
14. PSI/CrUX unavailable — add Google API key, re-run `pagespeed_check.py`.
15. robots.txt: duplicate `User-agent: *` groups (harmless), `Crawl-delay: 1` (Google ignores, others may slow), non-standard `Content-Signal` (no search effect). `Disallow: /api/` OK, sitemap declared OK.
16. AI crawlers blocked by design (GPTBot, ClaudeBot, Perplexity-User, Google-Agent, Google-Extended…; `search=yes,ai-train=no`). Googlebot unaffected. Reduces AI-answer citations — operator choice.
17. **Passes**: TLS valid TLSv1.3; 301/308 one-hop redirects; canonical self; sitemap valid; 0 dup/missing titles, 0 heading skips, 0 mixed content, 0 chains, 0 orphans detected; `index, follow`; SSR static, 0 console errors; JSON-LD valid.

## Verify commands

```bash
curl -sSI https://www.fau.ai.id/ | grep -iE '^HTTP/|^location'   # want 301 → https://fau.ai.id/
curl -sS -o /dev/null -w '%{http_code}\n' https://fau.ai.id/ai-role-based-insights  # want 308
curl -sS https://fau.ai.id/sitemap-index.xml | grep -c '<sitemap>'  # want 1
curl -sS -o /dev/null -w '%{http_code}\n' https://fau.ai.id/cdn-cgi/l/email-protection  # 404 — stop linking it
curl -sS -o /dev/null -w '%{http_code}\n' https://fau.ai.id/<indexnow-key>.txt  # want 200 once created
```
