# Keyword Opportunity & Clustering — fau.ai.id (Audit Mode)

Data sources (honest labels):
- **Corpus discovery fallback**: `raw/keyword-discovery.json` (50 n-gram keywords + 16 auto questions + 15 cannibalization candidates; on-site n-grams only, `autocomplete_status: disabled`).
- **WebSearch (Brave Search, this session)**: 9 queries — `ai test case generator`, `amazon s3 cors error fix`, `playwright fake camera webcam testing`, `test automation framework scale thousands of tests`, `"fauzan fathurrahman"`, `amazon s3 object lambda tutorial`, `automate jira test execution api`, `cara mengatasi CORS amazon S3`; `emscripten webassembly tutorial beginner` → HTTP 429, untested. Bing/DDG/Mojeek/searx blocked or AI-junk → discarded.
- No DataForSEO/GSC/Ahrefs → **search_volume, difficulty_score, current_position = null** in every row. est_difficulty/opportunity qualitative from top-10 SERP competition.
- Sitemap declares 192 URLs; crawl truncated at 100 → counts are lower bounds.

## 1. Keyword Opportunity Table (24 rows)

| # | keyword | cluster | intent | est_difficulty | opportunity | search_volume | difficulty_score | current_position | current_ranking | serp_features | recommended_action | target_url |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ai test case generator | ai-qa-testing | Commercial | High | Medium | null | null | null | not in top-10 (Brave) — SERP = CloudQA #1, TestCollab, aqua-cloud, Workik, CodeKru, Keploy, logicballs, Autify, TestGrid + Reddit | AI overview, related: `ai test case generator jira`, `ai test case generator open-source` | Reframe post: first-hand workflow + honest tool comparison + FAQ | /ai-test-case-generator |
| 2 | ai test case generation tools comparison | ai-qa-testing | Commercial | High | High (no listicle on site) | null | null | null | TestCollab "10 Best AI Test Case Generation Tools (2026)" ranks; no fau.ai.id URL | listicle SERP | New listicle: 8-10 tools, pricing table, screenshots | /blog (new post) |
| 3 | ai test case generator open source | ai-qa-testing | Commercial | Medium | Medium | null | null | null | related-query demand only | related searches | Sub-section: open-source vs SaaS with repo links | /ai-test-case-generator |
| 4 | automate jira test execution | ai-qa-testing | Informational | Medium | Medium | null | null | null | SmartBear, Atlassian (Xray), Testsigma, Atlassian Community; site absent | PAA: "Can Jira automatically generate test cycles?" | REST API step section + FAQ answering PAA | /ai-test-execution-automation |
| 5 | jira rest api test execution automation | ai-qa-testing | Informational | Medium | Medium | null | null | null | Medium (Zephyr+Rest Assured), StackOverflow, Zephyr Scale API docs | related: `jira rest api update test execution`, `xray api test execution` | Concrete API call examples | /ai-test-execution-automation |
| 6 | playwright mock webcam testing | ai-qa-testing | Informational | Medium | High | null | null | null | maddevs.io #1, Medium, StackOverflow ×3, GitHub issues, Zenn, STRICH; site absent | PAA + videos | Restructure around exact flags; target rows 7-8 | /playwright-biometric-testing |
| 7 | playwright use-file-for-fake-video-capture y4m | ai-qa-testing | Informational | Low-Medium | High | null | null | null | PAA answered by maddevs.io; site coverage unverified (post not re-fetched) | PAA: required video format (answer: Y4M) | Add flag/format reference H2 | /playwright-biometric-testing |
| 8 | does use-fake-device-for-media-stream work headless | ai-qa-testing | Informational | Low | High | null | null | null | PAA answered by maddevs.io | PAA: headless-mode question | FAQ answer with headless=False caveat | /playwright-biometric-testing |
| 9 | amazon s3 cors error fix | aws-cloud | Informational | High | Medium | null | null | null | AWS docs #1, Medium, StackOverflow ×4, AWS re:Post, dev.to, jun711; site absent | PAA, related: `aws s3 cors error localhost`, `s3 cors error presigned url` | Expand 375w stub: paste-ready JSON, ordered fixes, localhost/presigned variants | /s3-cors-error |
| 10 | s3 cors error cloudfront | aws-cloud | Informational | Medium | High (no page covers combo) | null | null | null | live PAA (logeshwaran.org); no fau.ai.id coverage | PAA: fix S3 CORS when served through CloudFront | New H2: origin request policy vs response headers policy + invalidation | /s3-cors-error |
| 11 | s3 cors configuration json example | aws-cloud | Informational | Medium | Medium | null | null | null | AWS docs, C# Corner, StackOverflow | code-rich SERP | Lead post with single paste-ready JSON rule | /s3-cors-error |
| 12 | cara mengatasi CORS amazon S3 | aws-cloud-id | Informational | Low-Medium | High | null | null | null | **own Medium post mid-SERP** (`fauzanf.medium.com/handling-amazon-s3-cors-errors…`), **fau.ai.id absent** | videos; EN results for ID query → thin ID supply | ID H1/meta/first-para on /s3-cors-error; self-canonical, noindex Medium | /s3-cors-error |
| 13 | amazon s3 object lambda tutorial | aws-cloud | Informational | High | Low-Medium | null | null | null | AWS docs #1-2 (SERP notes maintenance/retirement — TO CONFIRM), Medium ×3, intuitive.cloud | PAA, related: `s3 object lambda vs lambda` | Update post: deprecation notice + alternatives | /s3-object-lambda |
| 14 | test automation framework architecture | ai-qa-testing | Informational | High | Medium | null | null | null | augmentcode, TestUnity, Medium, Microsoft Community, Sauce Labs | PAA: framework vs tool | Pillar gets framework-vs-tool section | /test-automation-at-scale |
| 15 | scaling test automation thousands of tests | ai-qa-testing | Informational | Medium | High (exact topic, first-hand 10,000+ proof) | null | null | null | Medium, augmentcode, Cycle Labs, Abstracta (12,000-test case) | PAA: what "at scale" means | Numbers-first intro + PAA answers; title ≤60 chars | /test-automation-at-scale |
| 16 | test automation framework vs tool | ai-qa-testing | Informational | Low | High | null | null | null | PAA live on scale query | PAA | FAQ entry on pillar | /test-automation-at-scale |
| 17 | belajar aws elastic beanstalk | aws-cloud-id | Informational | Medium | Medium | null | null | null | SERP untested (budget) — corpus only | n/a | ID post (937w) exists; add ID meta keywords `tutorial`/`cara` | /beanstalk |
| 18 | cara setup cloudfront cdn | aws-cloud-id | Informational | Low-Medium | High | null | null | null | SERP untested (budget) — corpus only; post = 299w stub | n/a | Expand ≥800w hands-on config, ID keywords | /cloudfront |
| 19 | amazon codeguru code review tutorial | aws-cloud-id | Informational | Medium | Medium | null | null | null | SERP untested (budget) — corpus only; post = 242w stub | n/a | TO CONFIRM service still exists before expanding | /codeguru |
| 20 | webassembly emscripten tutorial beginner | webassembly | Informational | Medium | Medium | null | null | null | SERP untested — fetch HTTP 429 | n/a | Re-test SERP next pass; inlinks=1 → orphan risk | /emscripten |
| 21 | fauzan fathurrahman | brand | Navigational | Low (entity work) | High | null | null | null | **fau.ai.id NOT in top-10** (Brave): LinkedIn #1, LinkedIn #2, Instagram, ZoomInfo ×2, Goodreads, Dealls, YouTube, Pinterest; GitHub `favzqn.github.io` repo ranks | PAA: latest job experience | Person schema + sameAs; consistent profile links into site | / |
| 22 | fauzan fathurrahman sdet | brand | Navigational | Low | High | null | null | null | LinkedIn (`SDET at FrankieOne | AWS Community Builder`) ranks; site absent | n/a | /experience title/meta mention SDET + AWS Community Builder | /experience |
| 23 | how to build engineering mentorship program | career-mentoring | Informational | Medium | Medium | null | null | null | SERP untested (budget) — corpus only (1,433w, inlinks=2) | n/a | Retitle/meta toward query; add program structure + metrics | /mentoring-180-engineers |
| 24 | retrieval practice | garden-learning | Informational | Medium | Low | null | null | null | SERP untested — corpus only; spoke 260w, inlinks=7 | n/a | Fix spoke↔hub links before chasing rankings | /garden/books/a-mind-for-numbers/concepts/retrieval-practice |

## 2. PAA / Question Queries & SERP features

`source_type`: `live_serp_paa` = observed in Brave PAA box this session; `related_searches_brave` = Brave "Related queries" strip; `inferred_question` = corpus auto-question (question-mining fallback, n-gram templates — mostly junk, listed for completeness).

| question | source_type | data_source | intent | funnel_stage | answered_on_site | target_url | serp_format |
|---|---|---|---|---|---|---|---|
| How do I fix S3 CORS errors when the files are served through CloudFront? | live_serp_paa | WebSearch (Brave) | Informational | mid | No (no combo page) | /s3-cors-error | PAA + snippet (logeshwaran.org) |
| What video file format is required for --use-file-for-fake-video-capture? | live_serp_paa | WebSearch (Brave) | Informational | mid | Unknown — add anyway (answer: Y4M) | /playwright-biometric-testing | PAA |
| What does --use-fake-device-for-media-stream do in Chrome? | live_serp_paa | WebSearch (Brave) | Informational | top | Unknown | /playwright-biometric-testing | PAA |
| Does --use-fake-device-for-media-stream work in Playwright headless mode? | live_serp_paa | WebSearch (Brave) | Informational | mid | Unknown | /playwright-biometric-testing | PAA |
| What is the difference between a test automation framework and a test automation tool? | live_serp_paa | WebSearch (Brave) | Informational | top | No | /test-automation-at-scale | PAA |
| What does "test automation at scale" actually mean? | live_serp_paa | WebSearch (Brave) | Informational | top | Partial (topic matches, wording differs) | /test-automation-at-scale | PAA |
| Can AI agents replace a test automation framework? | live_serp_paa | WebSearch (Brave) | Informational | mid | No | /test-automation-at-scale | PAA |
| Can Jira automatically generate test cycles? | live_serp_paa | WebSearch (Brave) | Informational | mid | No | /ai-test-execution-automation | PAA (Testsigma) |
| How do I create a test cycle in Jira? | live_serp_paa | WebSearch (Brave) | Informational | mid | No | /ai-test-execution-automation | PAA |
| What is a test cycle in Jira? | live_serp_paa | WebSearch (Brave) | Informational | top | No | /ai-test-execution-automation | PAA |
| What is Fauzan Fathurrahman's latest job experience? | live_serp_paa | WebSearch (Brave) | Navigational | mid | Partial (/experience exists, doesn't rank) | /experience | PAA |
| ai test case generator jira / ai test case generator open-source / test case generator using generative ai | related_searches_brave | WebSearch (Brave) | Commercial/Info | top-mid | Partial/No | /ai-test-case-generator | related searches |
| aws s3 cors error localhost / s3 cors error presigned url | related_searches_brave | WebSearch (Brave) | Informational | mid | No | /s3-cors-error | related searches |
| how to scale test automation / test automation framework architecture | related_searches_brave | WebSearch (Brave) | Informational | mid | Partial | /test-automation-at-scale | related searches |
| jira rest api update test execution / xray api test execution | related_searches_brave | WebSearch (Brave) | Informational | mid | No | /ai-test-execution-automation | related searches |
| s3 object lambda vs lambda / s3 object lambda limits | related_searches_brave | WebSearch (Brave) | Informational | mid | No | /s3-object-lambda | related searches |
| "What is fauzan fathurrahman?", "How does api to production work?" +14 more | inferred_question | question-mining fallback (corpus n-grams) | Informational | n/a | n/a | n/a | none — junk templates, discard |

## 3. Competitor Snapshot (3)

`selection_method`: top organic results on category queries, Brave, fetched this session.

### A. TestCollab (testcollab.com) — vs /ai-test-case-generator
Query `ai test case generator`; result "10 Best AI Test Case Generation Tools (2026 Comparison)".
- **Landing pages**: blog path + feature pages; site has 1 narrative post, no hub/listicle.
- **Depth**: 10-vendor comparison, screenshots, update timestamps.
- **Proof**: vendor-authored with review citations; site has stronger first-hand "hours→minutes" story, under-packaged.
- **Schema**: BlogPosting + likely FAQ (unverified, not fetched).
- **Tools/assets**: free tool pages, CSV export hooks; site: none.
- **Pricing clarity**: per-vendor pricing rows; site: none.
**Verdict**: format gap (listicle/comparison), not experience gap.

### B. maddevs.io — vs /playwright-biometric-testing
Query `playwright fake camera webcam testing`; result #1 "Playwright Fake Audio & Video Input for Web App Testing".
- **Landing pages**: single deep write-up; site post (1,437w) absent from SERP.
- **Depth**: exact Chrome flags, WAV vs **Y4M** table, Python+PyTest code.
- **Proof**: runnable code; site: first-hand biometric story (code-block coverage unverified — post not re-fetched).
- **Schema**: unverified.
- **Tools/assets**: GitHub test repos; site: none observed.
- **Pricing clarity**: n/a (informational).
**Verdict**: wins on flag/format/code specificity + PAA-shaped H2s.

### C. logeshwaran.org — vs /s3-cors-error
Query `amazon s3 cors error fix`; PAA answer + "S3 CORS Error: The Exact JSON and Every Fix, in Order".
- **Landing pages**: one ordered-fix post; site: 375w stub.
- **Depth**: paste-ready JSON per scenario (read-only, upload, presigned, CloudFront).
- **Proof**: curl verification steps; site: none observed.
- **Schema**: unverified.
- **Tools/assets**: copy buttons, CLI variants; site: none.
- **Pricing clarity**: n/a.
**Verdict**: depth + code-asset gap on winnable long-tail.

Observed-but-untested: AWS docs, augmentcode.com, Medium, Atlassian — listed from SERP, not fetched (budget + security).

## 4. Content Gap Matrix (prioritized)

| topic | gap_type | funnel_stage | why_it_matters | recommended_format | priority | effort |
|---|---|---|---|---|---|---|
| Brand entity "fauzan fathurrahman" | entity/landing gap | navigational | site absent from own-brand top-10; LinkedIn+ZoomInfo own SERP; kills branded CTR + AI-citation trust | Person schema + sameAs + profile cross-links | P0 | Low |
| AI test case tools comparison | format gap | commercial | only commercial cluster where site has relevant URL; vendors+Reddit own it, no personal listicle exists | new listicle (8-10 tools, pricing, screenshots) | P0 | Medium |
| S3 CORS fix library | depth gap | mid | live PAA (CloudFront combo); ID query serves Medium not site; 375w vs code-rich rival | rewrite ≥800w: JSON-first, ordered fixes, CloudFront section, ID intro | P0 | Medium |
| Playwright fake-media reference | PAA coverage gap | mid | #1 rival ranks via flag/format H2s; site nowhere | add flag reference + Y4M + headless FAQ | P1 | Low |
| Jira test-execution API steps | depth gap | mid | Atlassian/Testsigma own "test cycle" PAA ×3; post 629w narrative | REST API walkthrough + FAQ | P1 | Medium |
| AWS ID cluster (beanstalk/cloudfront/codeguru) | thin + untested | top | 242-937w, inlinks 1-3, SERP untested; `cara`/`tutorial` ID queries likely low-competition | expand ≥800w, ID meta keywords; TO CONFIRM CodeGuru still exists | P1 | High |
| WebAssembly/Emscripten | orphan risk | top | inlinks=1, SERP fetch 429, no cluster neighbors | internal links from projects/home; re-test SERP | P2 | Low |
| Garden book hubs | internal-link gap | top | 60+ concept pages 240-400w, inlinks 1-7, bare titles | hub strengthening, spoke↔hub bidirectional links, titles add book context | P2 | Medium |
| Mentorship program query | intent framing | mid | 1,433w first-hand post titled "From 0 to 180+ Mentees…" — no query match | retitle/meta toward "build an engineering mentorship program" | P2 | Low |
| Syndicated Medium outranks domain | canonical/duplication | mid | `fauzanf.medium.com` ranks for ID S3 query, fau.ai.id doesn't | self-canonical/noindex Medium, promote own URL | P1 | Low |

## 5. Hub-and-Spoke Architecture (blog + garden signals confirmed)

**Cluster 1 — AI QA & Test Automation** (strongest commercial cluster)
- Pillar: `/test-automation-at-scale` (1,235w)
- Spokes: `/ai-test-case-generator`, `/ai-test-execution-automation`, `/playwright-biometric-testing`, `/ai-role-based-insights`, `/projects/ai-test-generator` (supporting)
- Links: spoke↔pillar bidirectional mandatory; spoke↔spoke recommended (test-case ↔ test-execution ↔ playwright). New listicle (gap row 2) joins as commercial spoke.

**Cluster 2 — AWS Engineering (Indonesian)**
- Pillar: **missing** — no AWS hub. Create `/aws/` category page (or promote AWS section on /experience); hub lists 5 spokes.
- Spokes: `/s3-cors-error`, `/s3-object-lambda`, `/cloudfront`, `/beanstalk`, `/codeguru`
- All thin (242-489w except beanstalk 937w), inlinks 1-6 → expand + interlink first.

**Cluster 3 — WebAssembly/Performance**: `/emscripten` alone (inlinks=1, near-orphan). Future spokes: wasm performance, build-size posts.

**Cluster 4 — Learning science garden**
- Pillar: `/garden/books/a-mind-for-numbers`
- Spokes: 8 concept notes (chunking, retrieval-practice, interleaving, memory-palace, sleep-and-learning, illusion-of-competence, focused-and-diffuse, procrastination-zombie)

**Cluster 5 — Persuasion & Communication garden**
- Pillar: `/influence-spectrum` (1,337w, inlinks=20 — de facto hub)
- Spokes: `exactly-what-to-say` (10 notes), `conversationally-speaking` (10 notes), `how-to-win-every-argument` (9 notes)
- Optional cross-cluster: Cluster 5 → `/hire`.

**Cluster 6 — Career/Mentoring**: pillar `/mentoring-180-engineers`; spokes `/experience`, `/hire`, `/attention-stack`, `/desire-happiness-inverse`.

Brand pillar: `/` targets `fauzan fathurrahman` (row 21) — entity/schema fix first.

Link matrix: mandatory = spoke→pillar + pillar→spoke; recommended = spoke↔spoke within cluster; optional = cross-cluster.

## 6. Cannibalization check

1. **`test case generator`**: `/ai-test-case-generator` (blog) vs `/projects/ai-test-generator` (project) — both titles/H1 carry it. Fix: blog owns query intent; project page = tool name + "open-source project"; unique metas.
2. **`fat loss forever`**: book hub vs `the-fat-loss-forever-pyramid` spoke. Fix: hub = book notes, spoke = pyramid framework.
3. **`amazon s3`**: `/s3-cors-error` vs `/s3-object-lambda` — different intents, acceptable; differentiate meta.
4. **88/99 duplicate meta descriptions** — worst corpus signal: every page advertises same keywords ("api to production", "product minded software engineer"), kills cluster differentiation + inflates n-gram noise (top-16 discovery keywords all garbage from this). Fix: unique description per URL (findings/content.md). Blocks all clustering work.
5. False positives discarded: "fallacies fauzan", "conversation fauzan" = brand suffix in title template, not overlap.
6. Primary-keyword uniqueness across 24 rows: verified — no two rows claim same primary keyword; rows 4/5 and 7/8 share posts as sections, not separate posts.

## Validation checklist (Audit Mode)
- [x] WebSearches: 9 attempted / 8 successful (Brave) — within 8-12 cap; Bing/DDG junk discarded, 429 noted
- [x] No fabricated volumes — all volume/difficulty/position fields null
- [x] PAA fallback labeled: `live_serp_paa` vs `inferred_question` (corpus junk marked discard)
- [x] No two posts share same primary keyword (§6 fixes stated)
- [x] Word-count floors framed as topical coverage, not ranking targets
- [x] Hub/spoke: 6 clusters, link matrix stated, cannibalization checked
