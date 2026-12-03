# Schema / Structured Data Audit — fau.ai.id

Corpus: `fau.ai.id-audit/raw/` (100 crawled pages, homepage.html, live spot-checks via `render_page.py --mode never`).
Repo source: `src/components/seo/StructuredData.astro` (sole JSON-LD emitter).

## Detection

- Format: JSON-LD only. No Microdata (`itemscope`/`itemprop`) or RDFa detected on homepage.
- Homepage live: 2 blocks — `WebSite` (nested `Person` author) + `BreadcrumbList` (Home only). Parses valid, `@context` = `https://schema.org`.
- 16 blog pages: `WebSite` + `BreadcrumbList` + `BlogPosting`.
- 83 other pages: `WebSite` + `BreadcrumbList` only.
- 1 URL without schema: `https://fau.ai.id/cdn-cgi/l/email-protection` (Cloudflare artifact, ignore).
- Type counts across 100 pages: `BreadcrumbList` 99, `WebSite` 99, `BlogPosting` 16, standalone `Person` 0.
- Deprecated types present: none (no HowTo, FAQPage, SpecialAnnouncement).

## Validation

| Block | Result | Notes |
|---|---|---|
| WebSite (all pages) | PASS | absolute URLs, valid types. `image` changes per page (page OG image) while `url` stays homepage — inconsistent, low harm. |
| BreadcrumbList (99 pages) | **FAIL** | `item` URLs malformed: `https://fau.ai.id//<segment>` (double slash, missing trailing slash). Live-confirmed on `/experience` and `/ai-role-based-insights`. Canonical is `https://fau.ai.id/experience/`. 195 of 408 JSON-LD blocks in `dist/` affected. Root cause: `StructuredData.astro` L71–79 — `currentPath = siteUrl` (ends `/`) then `currentPath += '/' + segment`. Names built from slug, poor casing (`Ai role based insights` vs page title). |
| BlogPosting (16 pages) | **FAIL (content)** | Structure OK (headline, image, ISO dates, author, publisher, mainEntityOfPage all present, absolute, canonical-matching `@id`). `description` = site-wide description on every post — wrong content + duplicate. Also `dateModified` always equals `datePublished` (L44 fallback). |
| Person / ProfilePage | MISSING | Person exists only nested inside `WebSite.author`. No standalone entity node on any page. |

## Fixes written (`fixes/`)

- `01-person-schema.jsonld` — `ProfilePage` + `Person` with `sameAs` (GitHub, LinkedIn — verified homepage links) and `knowsAbout` (stack — verified homepage copy). Paste into homepage `<head>`. Generated with `schema_generate.py profile`.
- `02-breadcrumb-fixed-example.jsonld` — corrected breadcrumb for `/experience` (single slash, trailing slash matches canonical). Reference shape for the code fix.
- `03-blogposting-schema.jsonld` — corrected `BlogPosting` for `ai-role-based-insights` (verified facts only; `description` omitted pending per-post excerpt).

## Code fixes required (root cause, not paste-only)

1. `src/components/seo/StructuredData.astro` L71–79 — build breadcrumb URLs with `new URL(path, siteUrl)` (or strip trailing slash from `siteUrl` before concat) so `item` matches canonical `https://fau.ai.id/<slug>/`.
2. Same file L77 — breadcrumb `name` should come from page title prop, not slug transform.
3. Same file L42 — `BlogPosting.description` must receive per-post excerpt, not fall back to site description (caller currently passes site description / omits).
4. Same file L29–34 — pin `WebSite.image` to one site-level image (e.g. `/open-graph/home.png`) on all pages.

## TO CONFIRM (omitted from .jsonld files)

- `jobTitle` — homepage says "open to full-time roles"; last title "Senior Software Engineer in Test at FrankieOne" (past). Omitted.
- `worksFor` / current employer — none current per homepage copy. Omitted.
- Person `image` portrait — no verified portrait URL. Omitted.
- Per-post `BlogPosting.description` — no verified excerpt data in corpus. Omitted (fix #3 supplies at build time).
- Testimonial `Review`/`AggregateRating` — reviewer identities and ratings unconfirmed from corpus; Google review rich results restricted to limited types anyway. Not emitted.
- Config drift: local `src/config.ts` description ("7 years across quality engineering…") differs from live JSON-LD/meta ("Product-minded software engineer…"). Deployed build ≠ local checkout — confirm deploy source before applying code fixes.

## Data limits

- No Google Rich Results Test / Search Console / validator API credentials — validation is spec-level (types, required props, URL/date format), not Google-render-predicted.
- Crawl truncated at 100 pages of 192 sitemap URLs; schema pattern (WebSite+Breadcrumb on all, BlogPosting on posts) consistent, but pages beyond 100 not inspected.
