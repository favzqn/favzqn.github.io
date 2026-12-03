# Full SEO Audit — fau.ai.id

**Audit date:** 2026-12-03 · **Tooling:** Claude SEO v2.7.1 (claude-seo) · **Scope:** https://fau.ai.id/

## 1. Executive Verdict

fau.ai.id is a fast, technically healthy static site (Lighthouse 98–100, valid
JSON-LD, clean sitemap, zero crawl errors) whose SEO is held back by
**on-page and entity problems, not infrastructure**: one meta description is
reused on 88 of 99 crawled pages, there is no standalone `Person` entity, and
robots.txt blocks the very assistant bots that answer questions at query time.
**SEO Health Score: 69.7 / 100** — business type: personal brand /
professional portfolio (blog + digital garden).

- **Single biggest lever:** unique, per-template meta descriptions (fixes/04 CSV)
  — it simultaneously fixes SERP snippets, keyword clustering, and the junk
  keyword signals the cluster audit found.
- **Top 3 blockers:** (1) duplicate meta descriptions sitewide; (2) assistant
  fetchers blocked in robots.txt while the brand SERP is already owned by
  LinkedIn/ZoomInfo; (3) malformed breadcrumb URLs sitewide +
  no `Person`/`sameAs` entity.

## 2. Coverage & Data Limitations

| Item | Value |
|------|-------|
| Pages crawled | 100 (0 errors) — **truncated at cap**; sitemap has 192 URLs → counts are lower bounds |
| robots.txt | reachable, `ok` (AI Content-Signal policy present) |
| Sitemap | sitemap-index → 1 child, 192 URLs, 0 duplicates/invalid |
| Live tools used | render_page, crawl_site, sitemap_discovery, keyword_discover, transport/page checks, content_quality, Lighthouse 13.5.0 (local), Brave SERP/PAA, Common Crawl, Playwright visual checks |
| Unavailable | GSC, GA4, CrUX, PSI (keyless quota), DataForSEO, Moz, Bing Webmaster, Matomo, PostHog |
| Consequence | CWV = lab estimates only; keyword volumes/difficulty = null; DA/PA = null; assistant visibility = search-engine proxy, not live scrapers |

## 3. Weighted Score Breakdown

| Category | Weight | Score | Weighted | Top takeaway |
|----------|--------|-------|----------|--------------|
| Technical SEO | 22% | 82 | 18.0 | Solid crawl/index base; www not 301'd, CSP weak, 4 dead links |
| Content Quality | 23% | 74 | 17.0 | 88 dup meta descriptions; 16/16 posts <1,500w; 4 posts <500w |
| On-Page SEO | 20% | 60 | 12.0 | PAA coverage 0/9; brand SERP lost; cannibalization on test-case-generator |
| Schema / Structured Data | 10% | 55 | 5.5 | Breadcrumb URLs double-slash sitewide; no Person entity; BlogPosting desc wrong |
| Performance (CWV) | 10% | 90 | 9.0 | Lab pass (mobile 98 / desktop 100); no field data; 345KB font = top fix |
| AI Search Readiness | 10% | 54 | 5.4 | Assistant fetchers blocked; llms.txt ✓; Agentic 3/3; grounding 0/5 |
| Images | 5% | 55 | 2.75 | 67 images missing alt; homepage first image lazy (LCP risk) |
| **Total** | **100%** | | **69.7** | |

## 4. Keyword Opportunities & PAA

### Keyword Opportunity Table

| # | Keyword | Cluster | Intent | Difficulty | Opportunity | Volume | Current ranking (observed) | Action | Target |
|---|---------|---------|--------|------------|-------------|--------|---------------------------|--------|--------|
| 1 | ai test case generator | ai-qa-testing | Commercial | High | Medium | null | not in top-10 (Brave); SERP = CloudQA, TestCollab, aqua, Workik, CodeKru, Keploy | reframe post: first-hand workflow + tool comparison + FAQ | /ai-test-case-generator |
| 2 | ai test case generation tools comparison | ai-qa-testing | Commercial | High | High | null | TestCollab '10 Best AI Test Case Generation Tools (2026)' ranks; no fau.ai.id UR | new listicle: 8-10 tools, pricing, screenshots | /blog (new) |
| 3 | ai test case generator open source | ai-qa-testing | Commercial | Medium | Medium | null | related-query demand only | sub-section: open-source vs SaaS with repos | /ai-test-case-generator |
| 4 | automate jira test execution | ai-qa-testing | Informational | Medium | Medium | null | SmartBear, Atlassian (Xray), Testsigma, Atlassian Community; site absent | REST API steps + FAQ answering PAA | /ai-test-execution-automation |
| 5 | jira rest api test execution automation | ai-qa-testing | Informational | Medium | Medium | null | Medium (Zephyr+Rest Assured), StackOverflow, Zephyr Scale API docs | concrete API call examples | /ai-test-execution-automation |
| 6 | playwright mock webcam testing | ai-qa-testing | Informational | Medium | High | null | maddevs.io #1, Medium, StackOverflow x3, GitHub issues, Zenn, STRICH; site absen | restructure around exact flags; target rows 7-8 | /playwright-biometric-testing |
| 7 | playwright use-file-for-fake-video-capture y4m | ai-qa-testing | Informational | Low-Medium | High | null | PAA answered by maddevs.io; site coverage unverified (post not re-fetched) | add flag/format reference H2 | /playwright-biometric-testing |
| 8 | does use-fake-device-for-media-stream work headless | ai-qa-testing | Informational | Low | High | null | PAA answered by maddevs.io | FAQ answer with headless=False caveat | /playwright-biometric-testing |
| 9 | amazon s3 cors error fix | aws-cloud | Informational | High | Medium | null | AWS docs #1, Medium, StackOverflow x4, AWS re:Post, dev.to, jun711; site absent | expand 375w stub: JSON, ordered fixes, localhost/presigned | /s3-cors-error |
| 10 | s3 cors error cloudfront | aws-cloud | Informational | Medium | High | null | live PAA (logeshwaran.org); no fau.ai.id coverage | new H2: origin request policy vs response headers policy + i | /s3-cors-error |
| 11 | s3 cors configuration json example | aws-cloud | Informational | Medium | Medium | null | AWS docs, C# Corner, StackOverflow | lead post with paste-ready JSON rule | /s3-cors-error |
| 12 | cara mengatasi CORS amazon S3 | aws-cloud-id | Informational | Low-Medium | High | null | own fauzanf.medium.com post mid-SERP; fau.ai.id ABSENT; EN results for ID query | ID H1/meta/first-para; self-canonical, noindex Medium | /s3-cors-error |
| 13 | amazon s3 object lambda tutorial | aws-cloud | Informational | High | Low-Medium | null | AWS docs #1-2 (maintenance/retirement note — TO CONFIRM), Medium x3, intuitive.c | update post: deprecation notice + alternatives | /s3-object-lambda |
| 14 | test automation framework architecture | ai-qa-testing | Informational | High | Medium | null | augmentcode, TestUnity, Medium, Microsoft Community, Sauce Labs | pillar framework-vs-tool section | /test-automation-at-scale |
| 15 | scaling test automation thousands of tests | ai-qa-testing | Informational | Medium | High | null | Medium, augmentcode, Cycle Labs, Abstracta (12,000-test case); exact post topic | numbers-first intro + PAA answers; title <=60 chars | /test-automation-at-scale |
| 16 | test automation framework vs tool | ai-qa-testing | Informational | Low | High | null | PAA live on scale query | FAQ entry on pillar | /test-automation-at-scale |
| 17 | belajar aws elastic beanstalk | aws-cloud-id | Informational | Medium | Medium | null | SERP untested (budget) — corpus only; post 937w | add ID meta keywords tutorial/cara | /beanstalk |
| 18 | cara setup cloudfront cdn | aws-cloud-id | Informational | Low-Medium | High | null | SERP untested (budget) — corpus only; post 299w stub | expand >=800w hands-on config, ID keywords | /cloudfront |
| 19 | amazon codeguru code review tutorial | aws-cloud-id | Informational | Medium | Medium | null | SERP untested (budget) — corpus only; post 242w stub | TO CONFIRM service still exists before expanding | /codeguru |
| 20 | webassembly emscripten tutorial beginner | webassembly | Informational | Medium | Medium | null | SERP untested — fetch HTTP 429; inlinks=1 orphan risk | internal links; re-test SERP next pass | /emscripten |
| 21 | fauzan fathurrahman | brand | Navigational | Low (entity work) | High | null | fau.ai.id NOT in top-10: LinkedIn #1, Instagram, ZoomInfo x2, Goodreads, Dealls, | Person schema + sameAs; profile cross-links | / |
| 22 | fauzan fathurrahman sdet | brand | Navigational | Low | High | null | LinkedIn (SDET at FrankieOne / AWS Community Builder) ranks; site absent | /experience title/meta mention SDET + AWS Community Builder | /experience |
| 23 | how to build engineering mentorship program | career-mentoring | Informational | Medium | Medium | null | SERP untested (budget) — corpus only; post 1,433w inlinks=2 | retitle/meta toward query; add program structure + metrics | /mentoring-180-engineers |
| 24 | retrieval practice | garden-learning | Informational | Medium | Low | null | SERP untested — corpus only; spoke 260w inlinks=7 | fix spoke↔hub links before chasing rankings | /garden/books/a-mind-for-numbers/concepts/retrieval-practice |

Data source: mixed: rows 1-16 = WebSearch (Brave, this session); rows 17-24 = corpus discovery fallback (raw/keyword-discovery.json). autocomplete_status=disabled.

_No DataForSEO/GSC/Ahrefs. search_volume, difficulty_score, current_position null in ALL rows. est_difficulty/opportunity qualitative from top-10 SERP competition. No volumes invented._

### PAA / Questions

| Question | Source | Intent | Funnel | Answered on site? | Target |
|----------|--------|--------|--------|--------------------|--------|
| How do I fix S3 CORS errors when the files are served through CloudFront? | live_serp_paa | Informational | MOFU | No | /s3-cors-error |
| What video file format is required for --use-file-for-fake-video-capture? | live_serp_paa | Informational | MOFU | Yes | /playwright-biometric-testing |
| What does --use-fake-device-for-media-stream do in Chrome? | live_serp_paa | Informational | MOFU | Yes | /playwright-biometric-testing |
| Does --use-fake-device-for-media-stream work in Playwright headless mode? | live_serp_paa | Informational | MOFU | Yes | /playwright-biometric-testing |
| What is the difference between a test automation framework and a test automation tool? | live_serp_paa | Informational | MOFU | No | /test-automation-at-scale |
| What does "test automation at scale" actually mean? | live_serp_paa | Informational | MOFU | Yes | /test-automation-at-scale |
| Can AI agents replace a test automation framework? | live_serp_paa | Informational | MOFU | No | /test-automation-at-scale |
| Can Jira automatically generate test cycles? | live_serp_paa | Informational | MOFU | No | /ai-test-execution-automation |
| How do I create a test cycle in Jira? | live_serp_paa | Informational | MOFU | No | /ai-test-execution-automation |
| What is a test cycle in Jira? | live_serp_paa | Informational | MOFU | No | /ai-test-execution-automation |
| What is Fauzan Fathurrahman's latest job experience? | live_serp_paa | Navigational | MOFU | Yes | /experience |
| ai test case generator jira | autocomplete_or_forum | Commercial | MOFU | Yes | /ai-test-case-generator |
| ai test case generator open-source | autocomplete_or_forum | Commercial | MOFU | No | /ai-test-case-generator |
| aws s3 cors error localhost / s3 cors error presigned url | autocomplete_or_forum | Informational | MOFU | No | /s3-cors-error |
| how to scale test automation / test automation framework architecture | autocomplete_or_forum | Informational | MOFU | Yes | /test-automation-at-scale |
| jira rest api update test execution / xray api test execution | autocomplete_or_forum | Informational | MOFU | No | /ai-test-execution-automation |
| s3 object lambda vs lambda / s3 object lambda limits | autocomplete_or_forum | Informational | MOFU | No | /s3-object-lambda |

### Competitor Snapshot

Selection: top organic results on category queries, WebSearch (Brave, this session); competitors observed not fetched (budget/security)

| Competitor | Observed strength |
|------------|-------------------|
| testcollab.com (query: ai test case generator) | 10 Best AI Test Case Generation Tools (2026 Comparison) — {"landing_pages": "blog hub + feature pages; site has 1 narrative post, no listicle", "depth": "10-vendor comparison, screenshots, timestamps", "proof": "vendor-authored with revie |
| maddevs.io (query: playwright fake camera webcam testing) | Playwright Fake Audio & Video Input for Web App Testing (#1) — {"landing_pages": "single deep write-up; site post (1,437w) absent from SERP", "depth": "exact Chrome flags, WAV vs Y4M table, Python+PyTest code", "proof": "runnable code; site fi |
| logeshwaran.org (query: amazon s3 cors error fix) | S3 CORS Error: The Exact JSON and Every Fix, in Order (PAA answer) — {"landing_pages": "one ordered-fix post; site /s3-cors-error = 375w stub", "depth": "paste-ready JSON per scenario incl. CloudFront", "proof": "curl verification steps; site: none  |

### Content Gap Matrix

| Topic | Gap type | Funnel | Why it matters | Format | Priority | Effort |
|-------|----------|--------|----------------|--------|----------|--------|
| Brand entity fauzan fathurrahman | entity/landing | navigational | site absent from own-brand top-10; LinkedIn+ZoomInfo own SERP | Person schema + sameAs + profile cross-links | P0 | Low |
| AI test case tools comparison | format | commercial | only commercial cluster with relevant URL; vendors+Reddit own SERP | new listicle 8-10 tools with pricing | P0 | Medium |
| S3 CORS fix library | depth | mid | live CloudFront PAA uncovered; ID query serves Medium not site | rewrite >=800w JSON-first + ID intro | P0 | Medium |
| Playwright fake-media reference | paa_coverage | mid | rival ranks via flag/format H2s | flag reference + Y4M + headless FAQ | P1 | Low |
| Jira test-execution API steps | depth | mid | 3 live test-cycle PAAs unanswered | REST API walkthrough + FAQ | P1 | Medium |
| AWS ID cluster (beanstalk/cloudfront/codeguru) | thin_untested | top | 242-937w, inlinks 1-3, SERP untested | expand >=800w, ID meta keywords | P1 | High |
| Syndicated Medium outranks domain | canonical_duplication | mid | fauzanf.medium.com ranks for ID S3 query, site doesn't | self-canonical/noindex Medium | P1 | Low |
| WebAssembly/Emscripten | orphan_risk | top | inlinks=1, SERP 429 untested | internal links; re-test SERP | P2 | Low |
| Garden book hubs | internal_links | top | 60+ pages 240-400w, inlinks 1-7, bare titles | hub strengthening + bidirectional links + contextual titles | P2 | Medium |
| Mentorship program query | intent_framing | mid | 1,433w first-hand post, query-shaped title absent | retitle/meta toward 'build engineering mentorship program' | P2 | Low |

### Assistant Visibility — Search & Entity Grounding Check (WebSearch Proxy)

Tested: 2026-12-03 · Recheck: 2027-01-02

| Query | Type | Appeared? | Domain cited? | Sources cited | Errors |
|-------|------|-----------|---------------|---------------|--------|
| "Fauzan Fathurrahman" | brand | No | No | id.wikipedia.org/wiki/Fauzan, fauzanet.co.id, kpopsquad.com, pejabat.id, opini.teknokrat.ac.id | none re: site (site absent) |
| "Fauzan Fathurrahman" software engineer | brand | No | No | id.wikipedia.org/wiki/Fauzan, fauzanet.co.id, kpopsquad.com, pejabat.id | none re: site |
| "Fauzan Fathurrahman" FrankieOne | use-case | No | No | id.wikipedia.org/wiki/Fauzan, fauzanet.co.id, kpopsquad.com, pejabat.id/profil/fauz | none re: site |
| test automation engineer Indonesia Playwright K6 site:fau.ai.id | category | No | No |  | n/a |
| "fau.ai.id" | use-case | No | No |  | n/a |

_Point-in-time: answers vary by engine, session, and location. Not a Live Assistant Visibility Snapshot._

### Off-Site Entity Consistency Matrix

| Platform | URL | Links to site? | Name match | Facts status | Notes |
|----------|-----|----------------|------------|--------------|-------|
| Site | https://fau.ai.id/ | True | True | baseline | Bandung; ex-FrankieOne Senior SDET; Chatbiz YC W21; 180+ mentored |
| GitHub | https://github.com/favzqn | False | True | mismatch | location Bandung matches; bio states Psychology student/Qatar, no engineering role, no site link; pinned repos match site projects |
| LinkedIn | https://www.linkedin.com/in/fauzan-fathurrahman/ | untested | untested | untested | fetch blocked HTTP 999 |
| X/YouTube/Wikidata/GBP | None | False | False | absent | no sameAs declared anywhere |
| Wikidata Fauzan | https://id.wikipedia.org/wiki/Fauzan | False | collision | different entity | footballer; no disambiguation from site |

- Contradiction: GitHub bio 'Psychology student/Qatar' vs site senior software engineer persona
- Contradiction: GitHub profile lacks link to canonical domain fau.ai.id


## 5. AI / Agentic Readiness

- **GEO health: 54/100** (heuristic). **Agentic fraction: 3/3 mobile, 3/3 desktop**
  (Lighthouse Agentic Browsing, local run; PSI quota exceeded). Agent-UX heuristic: 100/100.
- **Crawler matrix:** indexers allowed (Googlebot, OAI-SearchBot, Claude-SearchBot,
  PerplexityBot, Bingbot) — but **user-triggered agents blocked at root**
  (`ChatGPT-User`, `Claude-User`, `Perplexity-User`, `Google-Agent`), plus
  `Google-Extended` (kills Gemini grounding). Training blocks are consistent
  with the site's `ai-train=no` policy.
- **llms.txt:** present (200, 3.3 KB, well-formed). No hidden AI instructions
  anywhere (`ai_directives_count: 0` sitewide) — good integrity posture.
- **Standards gap:** `Content-Signal` declared only under `User-agent: *`,
  missing inside the 9 named agent groups (RFC 9309 group-selection gap).
- **No Markdown delivery, no WebMCP** — opportunities, not failures.

## 6. Top Inline Copy-Paste Fixes

1. **Unique meta descriptions** — 12 priority rows in `fixes/04-titles-and-descriptions.csv`
   (current vs proposed + rationale). Deploy target: `src/config.ts` + layouts.
2. **Person JSON-LD** — paste `fixes/01-person-schema.jsonld` into homepage `<head>`;
   verified `sameAs` = GitHub + LinkedIn only. TO CONFIRM: jobTitle/worksFor strings.
3. **Breadcrumb fix** — `src/components/seo/StructuredData.astro` L71–79 concats onto
   `siteUrl` ending in `/` → `https://fau.ai.id//experience`. Reference shape:
   `fixes/02-breadcrumb-fixed-example.jsonld`. Verify: `grep -R "//experience" dist/` empty.
4. **robots.txt assistant unblock** — remove `Disallow: /` for `ChatGPT-User`,
   `Claude-User`, `Perplexity-User`, `Google-Agent`; keep training blocks
   (`GPTBot`, `ClaudeBot`, `Google-Extended` etc.) per site policy.
5. **Dead contact links** — 4 pages link to `/cdn-cgi/l/email-protection` (404),
   including `/hire`. Replace Cloudflare-obfuscated mailto with plain address
   or a working link.

Full checklist: `fixes/README.md`.

## 7. Category Findings (summary)

Detailed evidence: `findings/*.md` + `findings/*.json` (105 findings total).

### Technical SEO (82) — `findings/technical.md`, `findings/sitemap.md`
Passes: TLS 1.3, one-hop redirects, self-canonicals, valid 192-URL sitemap-index,
static SSR, `index,follow`, 0 dup titles, 0 crawl errors.
Issues: `www.fau.ai.id` serves 200 (no 301); CSP `unsafe-inline` + blanket `https:`
+ no `base-uri`; 4 links → 404 email-protection; no lastmod on any sitemap URL;
9 pages with 1 inlink; HSTS without preload; no IndexNow.

### Content Quality (74) — `findings/content.md`
E-E-A-T 74/100, zero filler/AI patterns, strong first-hand experience.
Issues: **88/99 identical meta descriptions** (Critical); 16/16 posts <1,500w
(4 <500w); 15 titles >60 chars (max 98) all carrying brand suffix; 4 Indonesian
titles on `lang=en-US`; homepage `publication_date: 2026-01-01` placeholder;
FrankieOne date contradiction (homepage "previously" vs experience
Sep 2024–Nov 2026); live description ≠ local `src/config.ts` (deploy drift).

### On-Page SEO (60) — `findings/sxo.md`, `findings/cluster.md`
SXO gap 55/100. Page-type mismatch on job/intent queries (SERP = job boards /
marketplaces). PAA coverage 0/9. Brand SERP: `fauzan fathurrahman` → fau.ai.id
absent from Brave top-10 (LinkedIn #1, ZoomInfo wrong entity). Cannibalization:
`/ai-test-case-generator` vs `/projects/ai-test-generator`. 6 hub-spoke clusters;
AWS ID-language pillar missing. 24-row keyword table above.

### Schema (55) — `findings/schema.md`
Valid JSON-LD only (no Microdata). **Breadcrumb item URLs malformed sitewide**
(double slash, no trailing slash; 195/408 dist blocks). All 16 `BlogPosting.description`
= site-wide description. No top-level `Person`. `WebSite.image` per-page while
`url` stays homepage; `dateModified` falls back to `datePublished`.

### Performance (90) — `findings/performance.md`
Lab: Lighthouse mobile 98 / desktop 100 (homepage), article 99; CLS 0, TBT 0,
TTFB 70–140 ms. **No field data (no CrUX/PSI).** Fixes: subset 345KB `Inter.woff2`;
defer 33KB inline script (80 ms long task mobile); optional edge HTML cache.

### AI Search Readiness (54) — `findings/geo.md`, `findings/agentic.md`
See §5. Grounding check: 0/5 queries surfaced the site (name collision with
footballer/wiki pages unresolved). Off-site: GitHub bio says "Psychology
student/Qatar", no engineering role, no link to fau.ai.id; LinkedIn fetch blocked (HTTP 999).

### Images (55) — `findings/visual.md`
67 images missing alt (28 pages); homepage first image `loading="lazy"` (LCP risk).
Visual/a11y extras: hero CTA below fold (mobile y=1920), focus ring 1.78:1
(fails WCAG 1.4.11 3:1), base font 15px, small touch targets.
Screenshots: `screenshots/fau_ai_id_*` (desktop/mobile/320 ATF captures).

### Supplementary
- **Backlinks (tier 0):** `findings/backlinks.md` — domain absent from Common Crawl
  sample (≠ low authority, just not crawled); DA/PA/spam null; 16 external outbound
  links parsed, 0 nofollow. Health: INSUFFICIENT DATA (needs Moz/DataForSEO).
- **SXO:** `findings/sxo.md` — 5 user stories, 6 persona scores, 3 SERPs analyzed.
- **Cluster:** `findings/cluster.md` — 24 keyword rows, 17 questions, 3 competitors,
  10 content gaps, 6 clusters, 5 cannibalization pairs.

## 8. Artifacts

| Path | Contents |
|------|----------|
| `FULL-AUDIT-REPORT.md` | This report |
| `ACTION-PLAN.md` | Quick wins vs strategic investments + 30-day recheck |
| `audit-data.json` | Structured envelope (validator PASS, 7 checks) |
| `fixes/` | Ready-to-paste kit + README (TO CONFIRM list) |
| `findings/` | 11 specialist `.md` + `.json` findings |
| `screenshots/` | Desktop/mobile/320px ATF captures |
| `perf/` | Raw Lighthouse LHRs + runner |
| `SEO-Audit-Report-fau.ai.id-full.pdf` / `.html` / `.xlsx` | Executive PDF, interactive workbench, multi-sheet XLSX |

**Recheck date: 2027-01-02** (protocol in `ACTION-PLAN.md`).

