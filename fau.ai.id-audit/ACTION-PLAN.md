# Action Plan — fau.ai.id (audit 2026-12-03)

Every task tagged: **Priority** · **Surface** (`Codebase/CMS` | `Off-Site Accounts` | `Hosting/DNS`)
· **Effort** (`Low`/`Medium`/`High`) · **Unblocks/Depends On** · **Verify/Falsify** · **Leading Indicator**.

## Quick Wins (Days 1–7)

| # | Task | Priority | Surface | Effort | Depends on | Verify / Falsify | Leading indicator |
|---|------|----------|---------|--------|------------|------------------|-------------------|
| 1 | Unique meta descriptions per template from `fixes/04-titles-and-descriptions.csv` (88 dup → 0) | Critical | Codebase/CMS | Medium | Reconcile live vs local `src/config.ts` drift | Re-crawl: `duplicate_descriptions == 0` | CTR on long-tail pages; distinct snippets in SERP |
| 2 | Unblock `ChatGPT-User`, `Claude-User`, `Perplexity-User`, `Google-Agent` in robots.txt (keep training blocks + Content-Signal policy; add Content-Signal inside the 9 named groups) | High | Hosting/DNS | Low | — | `curl -sI -A "ChatGPT-User" https://fau.ai.id/` not disallowed; robots fetch shows no root `Disallow` for those UAs | Assistant answers start citing fetched content |
| 3 | Fix breadcrumb URL concat in `src/components/seo/StructuredData.astro` (L71–79) per `fixes/02-breadcrumb-fixed-example.jsonld` | High | Codebase/CMS | Low | — | `grep -R "//experience" dist/` empty; Rich Results Test clean | Valid BreadcrumbList in URL Inspection |
| 4 | Replace 4 dead `/cdn-cgi/l/email-protection` links (incl. `/hire`) with plain mailto or working link | High | Codebase/CMS | Low | — | `curl` each target ≠ 404 | Contact conversions from `/hire` |
| 5 | `www.fau.ai.id` → apex 301 (Cloudflare redirect rule) | High | Hosting/DNS | Low | — | `curl -sI https://www.fau.ai.id/` = 301 → `https://fau.ai.id/` | Single canonical host in GSC |
| 6 | Homepage first image: `loading="eager"` + `fetchpriority="high"`; drop conflicting `fetchpriority` on lazy images | Medium | Codebase/CMS | Low | — | Lighthouse LCP element no longer lazy | Mobile LCP < 1.5s in lab |
| 7 | Add `lastmod` to Astro sitemap generation | Low | Codebase/CMS | Low | — | Sitemap XML contains real per-page dates | Freshness signals in crawling reports |

## Strategic Investments (Weeks 2–8)

| # | Task | Priority | Surface | Effort | Depends on | Verify / Falsify | Leading indicator |
|---|------|----------|---------|--------|------------|------------------|-------------------|
| 8 | Person/ProfilePage JSON-LD (`fixes/01`) with verified sameAs; confirm jobTitle/worksFor | High | Codebase/CMS | Low | TO CONFIRM facts | Rich Results Test passes; entity appears in Knowledge panels over time | Brand SERP shows fau.ai.id |
| 9 | Per-post `BlogPosting.description` from real excerpts (all 16 posts) | High | Codebase/CMS | Medium | Task 1 patterns | 16/16 unique descriptions in crawl | Rich snippet previews match posts |
| 10 | Rewrite 4 posts <500w (codeguru 242, cloudfront 299, s3-cors 375, s3-lambda 489) to ≥800w; enrich remaining ~36 thin pages | High | Codebase/CMS | High | Task 1 | `word_count >= 500` on targets in re-crawl | Rankings for `cara setup cloudfront cdn` etc. |
| 11 | New listicle: "AI test case generation tools comparison" (SERP = 10 vendor pages, no site presence) | High | Codebase/CMS | High | Task 1 | Indexed; Brave top-20 for `ai test case generation tools comparison` | Commercial-intent clicks |
| 12 | Fix cannibalization: differentiate `/ai-test-case-generator` vs `/projects/ai-test-generator` (canonical + copy) | High | Codebase/CMS | Medium | Task 1 | Only one URL ranks per query | Single URL in SERP per keyword |
| 13 | Homepage hero CTA above fold (mobile y<844) + focus-ring contrast ≥3:1 (WCAG 1.4.11) + 16px base font | Medium | Codebase/CMS | Medium | — | Screenshot check + devtools contrast | Lower bounce on homepage |
| 14 | Subset `Inter.woff2` (345KB variable → sliced woff2) | Medium | Codebase/CMS | Medium | — | Lighthouse byte report shows smaller font payload | Faster FCP on mobile |
| 15 | Off-site entity: GitHub bio → engineering role + link to fau.ai.id; consistent name across profiles | High | Off-Site Accounts | Low | — | `offsite_entity.matrix` links_to_site = true for GitHub | Brand SERP gains site + GitHub |
| 16 | AWS ID-language pillar `/aws/` + hub-spoke internal links (cluster audit: pillar missing) | Medium | Codebase/CMS | Medium | Task 10 | `inlinks >= 3` on AWS cluster pages | ID-language query coverage |
| 17 | Configure GSC + GA4 (+ optional Moz/DataForSEO) for field CWV, indexation, backlinks | High | Off-Site Accounts | Medium | Google/Moz accounts | `claude-seo doctor` reports tier > 0 | Field CWV + real keyword volumes |
| 18 | S3 CORS post: self-canonical, noindex the Medium syndication, EN+ID H1/meta for `cara mengatasi CORS amazon S3` | Medium | Off-Site Accounts | Low | Task 10 | Own domain ranks for ID query | ID SERP presence |

## 30-Day Recheck Protocol — **2027-01-02**

1. **Re-run brand/entity queries** (same engine as audit, Brave):
   `"fauzan fathurrahman"`, `"fauzan fathurrahman" software engineer`,
   `fauzan fathurrahman sdet`, `fauzan fathurrahman Bandung`,
   `site:fau.ai.id` — **success threshold:** fau.ai.id in top-10 for name queries.
2. **Re-crawl** with `claude-seo run crawl_site.py` — thresholds:
   `duplicate_descriptions == 0`, 0 links to `/cdn-cgi/l/email-protection`,
   breadcrumb URLs single-slash.
3. **Rich Results Test** on homepage + one blog post — Person, WebSite, BreadcrumbList, BlogPosting all valid.
4. **robots/transport recheck** — assistant UAs unblocked; `www` 301s; TLS + redirect chain unchanged.
5. **Re-run Lighthouse Agentic Browsing** — expect 3/3 held with assistant UAs unblocked.
6. **If GSC connected:** inspect coverage + core web vitals; replace lab estimates with field p75.

Falsification note: if brand SERP is unchanged after tasks 8 + 15 ship, the
entity problem is off-site authority, not markup — escalate to profile
cross-linking and mentions, not more schema.
