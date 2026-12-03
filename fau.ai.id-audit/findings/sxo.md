# SXO Audit — https://fau.ai.id/ (homepage)

Agent: seo-sxo (Claude SEO v2.7.1). Page parsed from cached `raw/homepage.html` (no re-fetch).
data_source: Brave Search HTML (`search.brave.com`), fetched during audit. Google SERP blocked (redirect/consent page). Bing SERP returned AI-mode junk (mismatched entities) — discarded. SERP observations below are **Brave-index, not Google**; labeled per query.

---

## 1. PRIMARY FINDING — Page-Type Mismatch

**Target page type:** Hybrid (Service + Content) — per taxonomy priority rule 7 (CTA "Hire Me" + educational/bio content; no tool, no price/buy, no comparison table, no local NAP/map). Confidence ~75%.

| Query | SERP dominant type | Consensus | Target type | Mismatch |
|---|---|---|---|---|
| `"fauzan fathurrahman"` (branded) | Profile/entity pages (LinkedIn, social, career dirs) | ~70% | Hybrid personal site | **MEDIUM** |
| `software engineer Bandung` | Job boards / listings (Glassdoor, Indeed, Jobstreet, Loker, freehire) | ~85% | Hybrid personal site | **HIGH** |
| `freelance backend developer Indonesia hire` | Talent marketplaces (Arc, Contra, Himalayas, Upwork, Toptal, Twine) | ~70% | Hybrid personal site | **HIGH** |

**Lead insight:** generic keywords unwinnable with current page type — SERP rewards job boards and vetting marketplaces, not personal homepages. Homepage must stop treating generic head terms as targets; capture them via blog/job-seeker content instead. Branded query is the real homepage battleground — and `fau.ai.id` does **not appear in Brave top 20** for exact-match `"fauzan fathurrahman"` (LinkedIn profile #1, GitHub repo ~#16).

## 2. SERP Intent

- **Branded:** identity verification — "who is this person, current role, are they legitimate". PAA polluted by wrong entity (ZoomInfo/Changshin "Fauzan Fathurrahman").
- **`software engineer Bandung`:** job-seeking. PAA = "top jobs", "companies hiring", "top cities". Related: `gaji software engineer`, `it consultant bandung`, `website software house`.
- **`freelance backend developer Indonesia hire`:** hire-decision. PAA = onboarding process, Indonesian data-regulation experience (Contra). Related: `how to hire backend developer`, `salary backend developer`.

## 3. SERP Features & Question Signals

| Feature | Branded (Brave) | software engineer Bandung | freelance backend…hire |
|---|---|---|---|
| AI Overview | not shown (Brave has no AIO) | not shown | not shown |
| Featured Snippet | none observed | none observed | none observed |
| People Also Ask | **YES — 3 Qs** | **YES — 3 Qs** | **YES — 3 Qs** |
| Video / Image pack | none | none | none |
| Local Pack | none | none | none |
| Discussions/Forums | none | none | none |
| Related searches | none shown | **YES** (gaji/software house/it consultant) | **YES** (how to hire/salary/lowongan) |
| Ads | none observed | none observed | none observed |

PAA questions (live box, Brave — not question-mining fallback):
1. Branded: "What is Fauzan Fathurrahman's latest job experience?" / "Who are Fauzan Fathurrahman's peers at other companies?" / "What is Fauzan Fathurrahman's role in Changshin?" ← **wrong entity (ZoomInfo)**
2. Bandung: "What are the top jobs in Bandung, West Java?" / "What companies are hiring in Bandung, West Java?" / "What are the top cities near Bandung…"
3. Hire: "How can I ensure smooth onboarding for a backend engineer in Indonesia?" / "How can I check if a backend engineer is experienced with Indonesian data regulations?" / "What tools can help in managing the work of a freelance backend engineer?"

Question coverage on homepage: **0/9 answered**. No FAQ, no question-form headings, no `FAQPage` schema.

## 4. User Stories (signal-cited)

1. **Awareness (branded):** As a recruiter who heard the name, I want to confirm current role + work samples, because shortlisting depends on it, but blocked by **entity confusion** — PAA resolves to ZoomInfo/Changshin, other "Fauzan Fathurrahman" LinkedIn profiles rank, fau.ai.id absent from top 20. *(Signals: PAA Q1–Q3, LinkedIn #1, ZoomInfo results)*
2. **Consideration (job intent):** As a hiring manager searching `software engineer Bandung`, I want a candidate dossier, because job boards flood the SERP with vacancies not people, but blocked by homepage **not structured as candidate profile** (no dates/titles/location block). *(Signals: job-board consensus 85%, PAA "companies hiring")*
3. **Decision (hire):** As a startup founder hiring freelance backend dev in Indonesia, I want rates, engagement model, availability, because marketplaces set those expectations, but blocked by **no pricing/process/availability on homepage** — PAA asks onboarding + regulation questions, page answers neither. *(Signals: marketplace consensus 70%, Contra PAA, related "salary backend developer")*
4. **Awareness (informational):** As a searcher asking `gaji software engineer bandung`, I want salary data, because compensation drives the query, but blocked by **zero informational answer content** on homepage. *(Signals: related searches bandung SERP)*
5. **Decision (mentee):** As an engineer considering mentoring, I want proof + a path, because 180+ mentored claim needs verification, but blocked by **no mentoring CTA** (only prose mention; Dealls profile owns that intent). *(Signals: Dealls result #7 branded SERP, homepage prose "180+ mentored, ~88%")*

Journey stages covered: awareness (1,4), consideration (2), decision (3,5).

## 5. Gap Analysis — SXO Gap Score: 55/100

| Dimension | Score | Evidence |
|---|---|---|
| Page Type | 9/15 | Hybrid OK for branded; HIGH mismatch vs job boards + marketplaces for generic queries |
| Content Depth | 8/15 | 951 words, but 1× H2 total, prose wall, no FAQ, no structured sections answering PAA |
| UX Signals | 10/15 | Clear nav + repeated "Hire Me"; but 10-testimonial wall pushes projects/experience below fold; heading outline = H1 + 1 H2 |
| Schema | 7/15 | WebSite + BreadcrumbList only; Person exists **only nested in WebSite.author** — no standalone Person with `sameAs`, no ProfilePage, no FAQPage, no datePublished/dateModified |
| Media | 6/15 | 10 avatars all `alt=""`; no portrait, no project screenshots on homepage |
| Authority | 9/15 | Strong bio (FrankieOne, YC W21 Chatbiz, 10 LinkedIn-linked testimonials) — but entity signals weak: absent from branded SERP top 20, no knowledge-panel-grade Person markup |
| Freshness | 6/10 | No dates anywhere in markup; content reads current ("Currently exploring…") but unverifiable |

## 6. Persona Scores

| Persona | Rel | Clarity | Trust | Action | Total | Rating |
|---|---|---|---|---|---|---|
| Recruiter verifying identity (branded PAA) | 20 | 17 | 21 | 22 | **80** | Excellent |
| Eng manager hiring full-time SDET/backend (job SERP) | 16 | 13 | 18 | 19 | **66** | Good |
| Peer dev / OSS collaborator (GitHub #16 branded) | 14 | 14 | 15 | 16 | **59** | Needs Work |
| Mentee (Dealls #7 branded) | 15 | 13 | 16 | 11 | **55** | Needs Work |
| Startup founder hiring freelance (marketplace SERP) | 12 | 11 | 15 | 13 | **51** | Needs Work |
| Informational reader (gaji/how-to related searches) | 6 | 8 | 10 | 12 | **36** | Critical Mismatch |

**Weakest persona: Informational reader (36/100)** — homepage cannot serve question queries; blog must catch them.
**Lowest commercial-value weakness: Founder (51/100)** — decision-stage dead end; biggest conversion loss.

### Systemic issues
- **Clarity:** persona-relevant answers buried in prose; no question-form headings matching PAA.
- **Trust:** founder persona lacks freelance-client proof, rates, engagement model.
- **Action:** single generic "Hire me" path; no stage-matched CTAs (see rates / book call / resume above fold for decision stage).

### Priority actions (weakest → next)
1. Founder path: /hire + homepage — add availability, engagement models, rate band, 2× case-study metrics; answer Contra PAA pair (onboarding, ID-data-regulation experience) in FAQ.
2. Question blocks: FAQ section (6–9 Q&As from PAA + related searches) + `FAQPage` schema; standalone `Person` JSON-LD with `sameAs` (LinkedIn, GitHub, Dealls, Goodreads) to fight entity confusion.
3. Branded entity: get fau.ai.id into top 10 for `"fauzan fathurrahman"` — consistent name+role facts block (current role, location Bandung, employers), reduce ZoomInfo-style entity bleed.
4. Recruiter clarity: above-fold structured block — Role · Location · Availability · Resume link.
5. Media: descriptive alt on avatars ("Fauzan with X, FrankieOne teammate"), add portrait.
6. Informational: blog posts for `gaji software engineer bandung`, `how to hire backend developer indonesia` — homepage stays Hybrid, blog captures volume.

## 7. Limitations

- **Google SERP not accessible** (redirect/consent). All SERP data = Brave Search index. Google PAA/AIO/Snippet states unverified.
- Bing returned AI-mode junk (entity mismatch) — excluded.
- Keyword volumes unmeasured (`keyword-discovery.json`: `data_source: unmeasured_discovery`, on-site n-grams only).
- PAA boxes captured live from Brave; Google PAA still unobserved (no question-mining fallback needed for Brave, unavailable for Google).
- Freshness based on markup absence, not crawl-date deltas.
- Rendered-DOM check reused cached `raw/homepage.html` (Stage-0 corpus); no second render, no sandbox warning encountered.
