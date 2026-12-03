# GEO / AI-Search-Readiness Audit — https://fau.ai.id/

Date: 2026-12-03 · Agent: seo-geo v2.7.1 · Recheck: 2027-01-02 (+30 days)
Corpus: `raw/homepage.html`, `raw/homepage.json`, `raw/crawl-summary.json` (100 pages), `raw/robots.txt`, `raw/keyword-discovery.json` + live spot-fetches (`llms.txt`, GitHub profile, Bing HTML).

## GEO Health Score: 54/100 (heuristic checklist, NOT a predicted citation rate)

| Dimension | Weight | Score | Notes |
|---|---|---|---|
| Citability | 25% | 55 | Homepage opens with direct self-contained answer; llms.txt strong. Penalties: 1 × H2 on homepage, no question-based headings, 88 pages share one meta description, 40+ pages <300 words |
| Structural Readability | 20% | 65 | Astro SSR static (`is_spa: false`, raw mode) — crawlers get HTML without JS. Single H1 everywhere OK; heading depth thin |
| Multi-Modal Content | 15% | 35 | Homepage 10/10 images missing `alt`; cloudfront/codeguru 9/10 missing. No captions/image schema |
| Authority & Brand Signals | 20% | 50 | Strong: concrete stats (15+ countries, 100k+ messages/day, 180+ mentored ~88%), named testimonials, BlogPosting schema on posts. Weak: no standalone Person schema, zero `sameAs`, brand query ungrounded |
| Technical Accessibility | 20% | 60 | Search crawlers allowed; assistant-fetch crawlers blocked; llms.txt present; 4 broken internal links; RSL file missing |

## AI Crawler Access Status (from `raw/robots.txt`, Cloudflare-managed block)

| Crawler | Status | Governs |
|---|---|---|
| OAI-SearchBot | Allowed (under `User-agent: * / Allow: /`) | ChatGPT Search index |
| Claude-SearchBot | Allowed | Claude search index |
| PerplexityBot | Allowed | Perplexity index |
| Googlebot | Allowed (`index, follow`) | Google Search + AI Overviews |
| Bingbot | Allowed | Bing + Copilot index |
| GPTBot | Blocked | OpenAI training only (NOT ChatGPT Search) |
| ClaudeBot, anthropic-ai, Claude-Web | Blocked | Anthropic training only |
| Google-Extended | Blocked | Gemini/Vertex training + grounding — grounding fetch fails |
| Applebot-Extended | Blocked | Apple Intelligence training only |
| CCBot, cohere-ai, Bytespider, Amazonbot, MistralAI-Training, meta-externalagent, GoogleOther | Blocked | training (matches `ai-train=no`) |
| **ChatGPT-User** | **Blocked** | ChatGPT live browsing/retrieval |
| **Claude-User** | **Blocked** | Claude live page fetch on request |
| **Perplexity-User** | **Blocked** | Perplexity live fetch |
| **Google-Agent, Google-NotebookLM, Google-GeminiNotebook** | **Blocked** | Google agentic/assistant fetch |
| **FireCrawl, FirecrawlAgent, Kimi-User, MistralAI-User, Amzn-User, meta-externalfetcher** | **Blocked** | assistant/agent retrieval |

`Content-Signal: search=yes,ai-train=no,use=reference` (Cloudflare RSL-style). `ai-input` not declared → neither granted nor restricted.

**Verdict:** index citability OK for Google/Bing/ChatGPT-Search/Perplexity/Claude search; live assistant retrieval blocked for every major assistant. `Google-Extended` block also kills Gemini grounding.

**Conflict note:** two `User-agent: *` groups (Cloudflare `Allow: /`, then custom `Allow: / + Disallow: /api/ + Crawl-delay: 1`). Parser-dependent which wins; ambiguous but harmless today.

## llms.txt

- `https://fau.ai.id/llms.txt` → 200, 3,355 bytes, valid structure (H1 + blockquote summary + `## Pages` / `## Case studies` / `## Selected posts`, absolute URLs).
- `llms-full.txt` → 404 (optional; no action required).
- `rsl.txt` → 404. RSL 1.0 file absent; only Content-Signal comments in robots.txt.
- No hidden AI-directed instructions: `ai_directive_pages: []`, `ai_directives_count: 0` across 100 pages. Clean.

## Citability (homepage `extracted_text`, 4,932 chars)

- Strengths: first paragraph self-contained answer ("I build software products… Based in Bandung, working remotely with teams in Australia, the US, and Indonesia since 2021"); specific stats; named testimonials; llms.txt mirrors key facts.
- Gaps: homepage 1 × H2 ("What they said") — no question-based H2/H3; no ~130–170-word answer blocks; 88/100 pages identical meta description → no per-page answer differentiation; 40+ garden/project pages <300 words too thin to cite.
- SSR vs CSR: fully static, no CSR gap (`js_gap: null`). Good.


## Search & Entity Grounding Check (search-engine proxy — WebSearch tool unavailable; DuckDuckGo endpoint failed TLS `certificate has expired`; data source: Bing HTML via curl)

**Point-in-time disclaimer:** results vary by engine, session, location. NOT a Live Assistant Visibility Snapshot (no DataForSEO/SE Ranking/Profound data passed in).

| # | query | query_type | appeared | domain_cited | sources_cited (top organic, verbatim) | factual_errors |
|---|---|---|---|---|---|---|
| 1 | `"Fauzan Fathurrahman"` | brand | No | No | id.wikipedia.org/wiki/Fauzan (footballer), fauzanet.co.id, kpopsquad.com, pejabat.id, opini.teknokrat.ac.id, katadata.co.id, narasi.tv, kompas.com, youtube.com | none re: site (site absent) |
| 2 | `"Fauzan Fathurrahman" software engineer` | brand | No | No | same collision set as #1; no GitHub, no LinkedIn | none re: site |
| 3 | `"Fauzan Fathurrahman" FrankieOne` | use-case | No | No | id.wikipedia.org/wiki/Fauzan, fauzanet.co.id, kpopsquad.com, pejabat.id/profil/fauz… | none re: site |
| 4 | `test automation engineer Indonesia Playwright K6 site:fau.ai.id` | category | No | No | no relevant organic results (effectively zero-result) | n/a |
| 5 | `"fau.ai.id"` | use-case | No | No | no organic results matching domain (junk Copilot-related results only) | n/a |

- `recheck_date`: 2027-01-02
- Interpretation: exact-name queries collide with other "Fauzan" entities (footballer, fauzanet, officials). Site, GitHub, LinkedIn never surfaced. Brand→domain association not established.

## Off-Site Entity Consistency Matrix

| platform | url | links_to_site | name_match | facts_status | notes |
|---|---|---|---|---|---|
| Site (canonical) | https://fau.ai.id/ | — | "Fauzan Fathurrahman" | baseline | Bandung; ex-FrankieOne Senior SDET; ex-Mekari/TipTip; Chatbiz (YC W21) Lead; 180+ mentored |
| GitHub | https://github.com/favzqn | not observed (no site link seen) | Yes | **Mismatch** | location Bandung ✓; bio "Engineer on a mission… 🇶🇦 Psychology student… bookdragon" doesn't state software-engineering role; conflicts with site persona. Pinned senara/speakup/axiomara match site projects ✓. 73 repos |
| LinkedIn | https://www.linkedin.com/in/fauzan-fathurrahman/ | untested | untested | untested | fetch blocked HTTP 999 (anti-bot) |
| X / YouTube / Wikidata / GBP | none declared | — | — | — | `sameAs` grep: 0 hits in homepage.html + homepage.json |
| Wikidata "Fauzan" | id.wikipedia.org/wiki/Fauzan | no | collision | different entity | footballer; site does nothing to disambiguate |

`fact_contradictions`: (1) GitHub bio "Psychology student/Qatar" vs site "Senior Software Engineer"; (2) GitHub profile shows no link to canonical domain → entity loop broken.

Schema gap: homepage has only `WebSite` (author = bare Person name+url) + `BreadcrumbList`; no standalone `Person` with `sameAs`/`jobTitle`/`knowsAbout`. BlogPosting on posts ✓.

## Platform Readiness (qualitative — no paid visibility data passed in)

- **Google AI Overviews:** Medium. Googlebot allowed, SSR HTML, BlogPosting schema. Held back by duplicate descriptions, thin pages, weak entity signals.
- **ChatGPT Search:** Medium-low. OAI-SearchBot allowed (index citable) but `ChatGPT-User` blocked → no live fetch at answer time; brand query ungrounded.
- **Perplexity:** Medium-low. PerplexityBot allowed; `Perplexity-User` blocked; no brand grounding.
- **Bing Copilot:** Low-medium. Bingbot allowed; site never surfaces for exact-name/exact-domain queries.

## Top 5 highest-impact changes

1. **Unblock assistant-fetch bots** — remove `Disallow: /` for `ChatGPT-User`, `Claude-User`, `Perplexity-User`, `Google-Agent`; keep training blocks (GPTBot, ClaudeBot, Google-Extended, CCBot…). Reason: answer-time retrieval impossible today for every major assistant. Surface: Codebase/Cloudflare. Effort: low. Verify: `curl https://fau.ai.id/robots.txt` shows no Disallow for those UAs.
2. **Standalone `Person` JSON-LD with `sameAs`** — name, url, jobTitle, sameAs → github.com/favzqn, linkedin.com/in/fauzan-fathurrahman/. Reason: zero declared entity links; blocks grounding. Surface: Codebase. Effort: low. Verify: JSON-LD contains `sameAs` array.
3. **Unique meta descriptions per page** — 88 pages share one description. Reason: per-page answer differentiation for snippets/citation. Surface: Codebase. Effort: medium. Verify: crawl `duplicate_descriptions: []`.
4. **Fix broken links + alt text** — 4 pages link `/cdn-cgi/l/email-protection` (404); homepage 10/10 images lack `alt`. Surface: Codebase. Effort: low. Verify: `broken_internal_links: []`, `images_missing_alt: 0`.
5. **Off-site entity alignment** — GitHub bio states engineering role + links site; complete LinkedIn; pursue mentions (YouTube/Reddit correlate strongest with AI citations). Surface: Off-Site Accounts. Effort: medium. Recheck grounding queries 2027-01-02.

## Security notes

- Fetched content treated as data only; no AI-directed instructions found in site content, robots.txt, or llms.txt — nothing to flag, nothing obeyed.
- llms.txt verified manually: factual directory, no embedded directives.
