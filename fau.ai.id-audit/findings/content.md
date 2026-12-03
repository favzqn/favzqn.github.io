# Content Quality / E-E-A-T / Metadata — fau.ai.id

Data: Stage-0 corpus (crawl 100 pages, 0 errors, **truncated** → counts are lower bounds). Deterministic runs: `content_quality.py`, `metadata_template.py`. Extra fetches: `/experience`, `/hire` via `render_page.py --mode never`. No GSC/DataForSEO/Ahrefs → volume, positions, backlinks **unmeasured**.

## Deterministic metrics

| Check | Result |
|---|---|
| `content_quality.py` homepage | overall **76**, filler 0, ai_patterns 0, info_density 0.148 → flag `low-density`, repetition 7, 813 tokens |
| `content_quality.py` /experience | overall **94**, no flags, density 1.0 |
| `content_quality.py` /hire | overall **77**, no flags, density 0.364 |
| `metadata_template.py` (99 pairs) | `site_risk: low`, `templated_ratio: 0.0`, no shared CTA |
| crawl `duplicate_descriptions` | **88/99 pages identical** description — script heuristic checks title-echo/CTA shape, misses cross-page identity; crawl result is the real signal |
| titles | 0 missing, 0 duplicate; **98/99** end with `· Fauzan Fathurrahman`; **15** >60 chars, **10** >70 (max 98) |

`content_quality.py` is advisory, not an AI-detector verdict. Zero filler/AI-pattern hits on sampled pages.

## Content minimums

- Homepage 951w ✓ (floor 500).
- **All 16 `BlogPosting` pages under 1,500w floor**: codeguru 242, cloudfront 299, s3-cors-error 375, emscripten 486, s3-object-lambda 489, ai-test-execution-automation 629, beanstalk 937, nas-stb 1131, ai-test-case-generator 1144, test-automation-at-scale 1235, attention-stack 1332, desire-happiness-inverse 1333, influence-spectrum 1337, mentoring-180-engineers 1433, playwright-biometric-testing 1437, ai-role-based-insights 1479.
- 40 pages <300w (mostly `/garden/books/**/concepts|entities/**` + 4 project stubs: axiomara, chatbiz-chatbots, senara, speakup).

## E-E-A-T breakdown (skill's internal weights, not Google's)

| Factor | Score | Evidence |
|---|---|---|
| Experience (20%) | 17/20 | First-hand specificity: 15+ countries OCR views, ~80% regression cut, 900+ PRs/2yr, 30+ chatbots @100k+ msgs/day, K6 latency ~30%, 2023 Engineering Unsung Hero Award. Two named testimonials with concrete detail. |
| Expertise (25%) | 21/25 | AWS Certified Developer–Associate, AWS Community Builder 2022–23, S.Kom. Widyatama; skills table with per-skill proof links. |
| Authoritativeness (25%) | 18/25 | YC W21 employer, 26k+ LinkedIn, 180+ mentored (~88% placed, 4.9/5). External citations unmeasurable (no backlink tool). |
| Trustworthiness (30%) | 18/30 | Transparent metrics, testimonials, contact present — **but** email links 404 on 4 pages, no `Person` schema, no dates, 88 duplicate descriptions, homepage `publication_date: 2026-01-01` placeholder. |
| **Total** | **74/100** | Composite: ~74 (deterministic 76/94/77 + thin-blog + metadata drag). |

## Cross-page fact consistency (`fact_contradictions`)

1. **FrankieOne status conflict** — homepage: "I was **previously** a Senior Software Engineer in Test at FrankieOne"; `/experience`: "Sep 2024 – **Nov 2026**" (ongoing). TO CONFIRM, align tense/dates.
2. **Deploy drift** — live meta description = "Product-minded software engineer with a strong quality and reliability background…" but `src/config.ts:9` + `dist/index.html` = "Software engineer who builds products… 7 years across quality engineering…". Live ≠ local HEAD. TO CONFIRM Cloudflare Pages source.
3. Consistent: 180+ mentored/~88% (home=experience), 30+ chatbots/100k+ msgs (home=experience=hire), "7 years" (Radya Jan 2019→now), 15+ countries, ~80% regression cut (experience=hire). No price/feature-count conflicts.

## E-E-A-T / structured data gaps

- Schema union across 99 pages: `BreadcrumbList` 99, `WebSite` 99, `BlogPosting` 16. **No standalone `Person`/`ProfilePage`**, no `sameAs` (LinkedIn/GitHub), no `datePublished`/`dateModified` on homepage (grep=0).
- Broken contact: `/cdn-cgi/l/email-protection` 404 from `/`, `/hire`, `/s3-object-lambda`, `/test-automation-at-scale`. Kills primary trust action on hire page.
- 67 images missing `alt` across 28 pages (homepage 10/10).
- Freshness: homepage `publication_date` 2026-01-01 → future placeholder.

## Keyword / readability / AI citation readiness

- N-grams polluted by boilerplate: "api to production", "product minded software", "engineer with strong" freq 88 = description duplication artifact, not topic signal. Brand freq 99 expected. Volume/difficulty/position: **unmeasured**.
- Language mismatch: 4 titles Indonesian (`Tentang AWS Elastic Beanstalk`, `Serve Files Lebih Cepat dengan CloudFront CDN`, `Automate Code Review dengan Amazon CodeGuru`, `Transform Data dengan Amazon S3 Object Lambda`) on `lang=en-US`.
- AI citation readiness: **75/100**. Plus: `llms.txt`, RSS/Atom/garden feed, hard numbers, clear entity, named testimonials. Minus: dup descriptions, no Person schema, no dates, broken email.
- Readability: active voice, short paragraphs, scannable tables. No filler/AI-pattern hits.

## Candidate metadata rows (full CSV → `fixes/04-titles-and-descriptions.csv`)

| url | current_title | proposed_title | proposed_description |
|---|---|---|---|
| https://fau.ai.id/ | Fauzan Fathurrahman — Software Engineer · Products, Backend Systems & Developer Tools (85) | Fauzan Fathurrahman — Software Engineer · Backend & Dev Tools | 7-year engineer building products, backend systems & dev tools. TypeScript, Go, Python on AWS. Ex-FrankieOne SDET. Bandung, remote. |
| https://fau.ai.id/experience | Experience · Fauzan Fathurrahman (ok) | same | 7 years across quality & product engineering: FrankieOne, TipTip, Chatbiz, Mekari. Roles, metrics, and proof of work. |
| https://fau.ai.id/hire | Work With Me · Fauzan Fathurrahman (ok) | same | MVP development, CI/CD & test automation, internal AI tools. Clear scope, reply within 24 hours. See examples and availability. |
| https://fau.ai.id/projects | Projects · Fauzan Fathurrahman (ok) | same | Selected projects: multi-tenant platforms, chatbot infrastructure, browser extensions, offline-first apps — stack and outcomes each. |
| https://fau.ai.id/blog | Blog · Fauzan Fathurrahman (ok) | same | Articles on test automation at scale, AI-assisted QA, backend engineering, and lessons from shipping production systems. |
| https://fau.ai.id/test-automation-at-scale | Building a Test Automation Framework That Scales: Lessons from 10,000+ Tests · Fauzan Fathurrahman (98) | Test Automation at Scale: Lessons from 10,000+ Tests | How a test framework stayed reliable past 10,000 tests: suite architecture, flake control, CI cost, reporting teams trust. |
| https://fau.ai.id/ai-role-based-insights | Breaking Down Silos: The Day My Tickets Started Speaking Everyone's Language · Fauzan Fathurrahman (98) | Role-Based AI Insights That Broke Down Silos | Turning Jira tickets into role-based summaries so PM, QA, and devs read the same context. Architecture, prompts, lessons. |
| https://fau.ai.id/mentoring-180-engineers | Mentoring 180+ Engineers: … · Fauzan Fathurrahman (95) | Mentoring 180+ Engineers: What Actually Worked | What coaching 180+ engineers (4.9/5, ~88% placed) taught about portfolios, interview prep, and feedback loops. |
| https://fau.ai.id/ai-test-execution-automation | I Got Tired of Creating Jira Test Executions Manually, So I Automated It · Fauzan Fathurrahman (94) | Automating Jira Test Executions · Fauzan Fathurrahman | Replacing manual Jira test-execution setup with automation: Jira API, scheduling, reporting. Numbers from production use. |
| https://fau.ai.id/cloudfront | Serve Files Lebih Cepat dengan CloudFront CDN · Fauzan Fathurrahman (67) | Serve Files Faster with CloudFront CDN · Fauzan Fathurrahman | CloudFront CDN basics: origin setup, cache invalidation, speed gains on real traffic. Indonesian-language post. |
| https://fau.ai.id/codeguru | Automate Code Review dengan Amazon CodeGuru · Fauzan Fathurrahman (65) | Automate Code Review with Amazon CodeGuru | What Amazon CodeGuru reviewer catches, what it misses, how to wire it into CI. Honest limits included. |
| https://fau.ai.id/beanstalk | Tentang AWS Elastic Beanstalk · Fauzan Fathurrahman (51) | AWS Elastic Beanstalk Explained · Fauzan Fathurrahman | How Elastic Beanstalk deploys, scales, configures — when to use it vs raw ECS. From hands-on projects. |

## Data limits (honest)

- Crawl truncated 100/192 sitemap URLs → thin/dup counts lower bounds; 92 pages unseen.
- No Google/Moz/Bing/DataForSEO credentials: no volume, difficulty, position, backlink data. Authoritativeness from on-site evidence only.
- `metadata_template.py` misses cross-page identical descriptions; crawl `duplicate_descriptions` used as authoritative.
