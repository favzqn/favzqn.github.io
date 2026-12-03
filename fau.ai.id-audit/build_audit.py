#!/usr/bin/env python3
"""Assemble audit-data.json from specialist findings (claude-seo v2.7.1 envelope)."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))

def load(name):
    with open(os.path.join(BASE, "findings", name)) as f:
        return json.load(f)

def finding_list(d):
    if isinstance(d, dict):
        return d.get("findings", [])
    return [x for x in d if x.get("title")]

technical = finding_list(load("technical.json"))
sitemap = finding_list(load("sitemap.json"))
content = finding_list(load("content.json"))
sxo = finding_list(load("sxo.json"))
schema = finding_list(load("schema.json"))
performance = finding_list(load("performance.json"))
geo = load("geo.json")
agentic = finding_list(load("agentic.json"))
visual = finding_list(load("visual.json"))
backlinks = finding_list(load("backlinks.json"))
cluster_raw = load("cluster.json")
cluster_findings = [x for x in cluster_raw if x.get("title")]
agg = next(x for x in cluster_raw if not x.get("title"))

scores = {
    "Technical SEO": 82,
    "Content Quality": 74,
    "On-Page SEO": 60,
    "Schema / Structured Data": 55,
    "Performance (CWV)": 90,
    "AI Search Readiness": geo.get("geo_health_score", 54),
    "Images": 55,
}
weights = {
    "Technical SEO": 22,
    "Content Quality": 23,
    "On-Page SEO": 20,
    "Schema / Structured Data": 10,
    "Performance (CWV)": 10,
    "AI Search Readiness": 10,
    "Images": 5,
}

what_works = {
    "Technical SEO": [
        "TLS 1.3 valid; redirects one-hop (301/308); canonical self-referencing on all crawled pages",
        "sitemap-index valid: 192 URLs, 0 duplicates, 0 invalid locs; robots.txt reachable (status ok)",
        "Static SSR Astro, index,follow, 0 duplicate titles, 0 crawl errors (100 pages)",
    ],
    "Content Quality": [
        "0 filler/AI-pattern phrases; content_quality.py: /experience 94, /hire 77",
        "Distinct topical depth on test-automation pillar; strong first-hand experience signals",
    ],
    "On-Page SEO": [
        "H1 present above fold on homepage at all viewports; nav consistent sitewide",
        "Live PAA questions discoverable for 3 target posts (cluster audit)",
    ],
    "Schema / Structured Data": [
        "Valid JSON-LD on homepage (WebSite, BreadcrumbList) and 16 BlogPosting posts; no deprecated types",
    ],
    "Performance (CWV)": [
        "Lighthouse mobile 98 / desktop 100 on homepage; CLS 0, TBT 0; TTFB 70-140ms",
        "Images WebP+srcset+lazy+dims; fonts preload+swap+immutable; 3rd parties async",
    ],
    "AI Search Readiness": [
        "llms.txt present (200, 3.3KB, well-formed); SSR static; ai_directives_count 0 sitewide (no hidden AI instructions)",
        "Lighthouse Agentic Browsing 3/3 mobile + 3/3 desktop; agent-UX heuristic 100/100",
        "Indexer bots allowed (Googlebot, OAI-SearchBot, Claude-SearchBot, PerplexityBot, Bingbot)",
    ],
    "Images": [
        "All crawled images have width/height (CLS-safe); WebP with srcset; console error-free",
    ],
}

categories = [
    {"name": "Technical SEO", "score": scores["Technical SEO"], "weight": weights["Technical SEO"],
     "what_works": what_works["Technical SEO"], "findings": technical + sitemap},
    {"name": "Content Quality", "score": scores["Content Quality"], "weight": weights["Content Quality"],
     "what_works": what_works["Content Quality"], "findings": content},
    {"name": "On-Page SEO", "score": scores["On-Page SEO"], "weight": weights["On-Page SEO"],
     "what_works": what_works["On-Page SEO"], "findings": sxo + cluster_findings},
    {"name": "Schema / Structured Data", "score": scores["Schema / Structured Data"],
     "weight": weights["Schema / Structured Data"],
     "what_works": what_works["Schema / Structured Data"], "findings": schema},
    {"name": "Performance (CWV)", "score": scores["Performance (CWV)"], "weight": weights["Performance (CWV)"],
     "what_works": what_works["Performance (CWV)"], "findings": performance},
    {"name": "AI Search Readiness", "score": scores["AI Search Readiness"], "weight": weights["AI Search Readiness"],
     "what_works": what_works["AI Search Readiness"], "findings": geo["findings"] + agentic},
    {"name": "Images", "score": scores["Images"], "weight": weights["Images"],
     "what_works": what_works["Images"], "findings": visual},
]

health = round(sum(scores[k] * weights[k] / 100 for k in weights), 1)
if abs(health - round(health)) < 0.05:
    health = int(round(health))

# keyword / paa / competitors / gaps
kw = agg["keyword_opportunities"]
paa = agg["paa_and_questions"]

def norm_funnel(s):
    s = str(s).lower()
    if s == "tofu":
        return "TOFU"
    if s == "bofu":
        return "BOFU"
    return "MOFU"

paa_items = []
for q in paa.get("live_serp_paa", []) + paa.get("related_searches", []):
    src = q.get("source_type", "inferred_question")
    label = q.get("question") or q.get("query") or ""
    if src == "related_searches_brave":
        src_final = "autocomplete_or_forum"
    elif src in ("live_serp_paa", "autocomplete_or_forum", "inferred_question"):
        src_final = src
    else:
        src_final = "inferred_question"
    paa_items.append({
        "question": label,
        "source_type": src_final,
        "intent": q.get("intent", "Informational"),
        "funnel_stage": norm_funnel(q.get("funnel_stage", "mid")),
        "answered_on_site": bool(q.get("answered_on_site", False)),
        "target_url": q.get("target_url", ""),
        "serp_format": q.get("serp_format", ""),
    })

comp = agg["competitor_comparison"]
competitors = [c["domain"] if isinstance(c, dict) else c for c in comp.get("competitors", [])]
dimensions = []
for c in comp.get("competitors", []):
    if isinstance(c, dict):
        for dim_key, dim_label in (("landing_pages", "Commercial landing pages"), ("depth", "Content depth"),
                                   ("proof", "Proof / first-hand evidence"), ("schema", "Schema coverage")):
            vs = (c.get("vs_site") or {}).get(dim_key)
            if vs:
                dimensions.append({"dimension": f"{dim_label} vs {c['domain']}",
                                   "your_site": "see audit findings", "competitors": vs, "winner": "See detail"})

ai_readiness = {
    "summary": (f"GEO health {geo.get('geo_health_score')}/100 (heuristic). Indexers allowed but user-triggered "
                "assistant fetchers (ChatGPT-User, Claude-User, Perplexity-User, Google-Agent) disallowed at root; "
                "no standalone Person entity/sameAs; llms.txt present. Lighthouse Agentic Browsing 3/3."),
    "score": geo.get("geo_health_score", 54),
    "citability_score": (geo.get("score_breakdown") or {}).get("citability", {}).get("score", 55),
    "agentic_fraction": "3/3 mobile, 3/3 desktop (Lighthouse Agentic Browsing; PSI quota exceeded, local run)",
    "llms_txt": "Present",
    "crawlers": {
        "allowed": ["Googlebot", "Bingbot", "OAI-SearchBot", "Claude-SearchBot", "PerplexityBot"],
        "blocked": ["ChatGPT-User", "Claude-User", "Perplexity-User", "Google-Agent", "Google-Extended",
                    "GPTBot", "ClaudeBot", "AI2Bot"],
        "note": "Training blocked consistently with ai-train=no; user-triggered live fetchers blocked at root",
    },
}

assistant_visibility = geo.get("assistant_visibility", {})
offsite = geo.get("offsite_entity", {})

fix_files = [
    ("01-person-schema.jsonld", "jsonld", "Person / ProfilePage JSON-LD with verified sameAs", "Homepage <head>", "High", "Low", True),
    ("02-breadcrumb-fixed-example.jsonld", "jsonld", "Corrected BreadcrumbList example (fixes double-slash item URLs)", "StructuredData.astro", "High", "Low", True),
    ("03-blogposting-schema.jsonld", "jsonld", "BlogPosting with per-post description (excerpt prop)", "Post layout <head>", "Medium", "Low", True),
    ("04-titles-and-descriptions.csv", "csv", "Unique titles + meta descriptions (12 priority rows)", "src/config.ts + layouts", "High", "Medium", False),
]
unconfirmed = [
    "TO CONFIRM: Person jobTitle / worksFor values in 01-person-schema.jsonld",
    "TO CONFIRM: per-post excerpt/description for BlogPosting (03) — omitted, not invented",
    "TO CONFIRM: live site description differs from local src/config.ts (deploy drift) — reconcile before deploying 04",
]

meta = {
    "domain": "fau.ai.id",
    "url": "https://fau.ai.id/",
    "audit_date": "2026-12-03",
    "pages_crawled": 100,
    "html_pages": 100,
    "sitemap_urls": 192,
    "data_sources": ["render_page", "crawl_site", "sitemap_discovery", "keyword_discover", "transport_check",
                     "page_checks", "content_quality", "Lighthouse 13.5.0 (local)", "Brave Search HTML (SERP/PAA)",
                     "Common Crawl Web Graph", "playwright visual checks"],
    "unavailable": ["GSC", "GA4", "CrUX", "PSI (keyless quota)", "Moz",
                    "Bing Webmaster", "Matomo", "PostHog"],
}

summary = {
    "health_score": health,
    "business_type": "Personal brand / professional portfolio (individual engineer, blog + digital garden)",
    "top_findings": [
        "CRITICAL: meta description identical on 88/99 crawled pages — kills SERP differentiation and keyword clustering",
        "HIGH: robots.txt blocks user-triggered assistant fetchers (ChatGPT-User, Claude-User, Perplexity-User, Google-Agent) and Google-Extended",
        "HIGH: no standalone Person JSON-LD / sameAs; brand SERP 'fauzan fathurrahman' absent from top-10 (Brave), wrong entity (ZoomInfo) poisons PAA",
        "HIGH: breadcrumb item URLs malformed sitewide (double slash) in StructuredData.astro",
        "HIGH: 16/16 blog posts under 1,500 words; 4 <500 words; 4 dead /cdn-cgi/l/email-protection links (404) incl. /hire",
    ],
    "quick_wins": [
        "Ship unique meta descriptions per page type (fixes/04 CSV)",
        "Unblock 4 assistant fetcher UAs in robots.txt (preserve training blocks)",
        "Add Person+sameAs JSON-LD (fixes/01)",
        "Fix breadcrumb URL concat in src/components/seo/StructuredData.astro (fixes/02)",
        "Replace Cloudflare email-obfuscated mailto with plain address or fixed link",
        "Add redirect rule www.fau.ai.id → fau.ai.id (Cloudflare)",
    ],
}

action_plan = {
    "phases": [
        {"name": "Phase 1: Critical Fixes", "timeframe": "Week 1", "items": [
            "Unique meta descriptions per template (88 dup → 0) — fixes/04 CSV; verify: crawl duplicate_descriptions == 0",
            "Unblock ChatGPT-User/Claude-User/Perplexity-User/Google-Agent in robots.txt (keep training blocks); verify: robots fetch + live UA probe",
            "Fix breadcrumb item URL concat (double slash) in StructuredData.astro; verify: Rich Results Test + grep dist for '//experience'",
            "Fix 4 dead /cdn-cgi/l/email-protection links; verify: curl each returns not-404",
            "www → apex 301 (Cloudflare); verify: curl -I https://www.fau.ai.id/ == 301 to apex",
        ]},
        {"name": "Phase 2: High-Impact Improvements", "timeframe": "Weeks 2-3", "items": [
            "Person/ProfilePage JSON-LD with verified sameAs (fixes/01); verify: Rich Results Test",
            "Per-post BlogPosting descriptions from real excerpts; verify: 16/16 unique descriptions",
            "Homepage hero CTA above fold (mobile y<844); verify: screenshot check",
            "Fix focus-ring contrast to 3:1 (WCAG 1.4.11); verify: devtools contrast check",
            "Subset Inter.woff2 (345KB → woff2 slices); verify: Lighthouse byte report",
        ]},
        {"name": "Phase 3: Content & Authority", "timeframe": "Month 2", "items": [
            "Rewrite 4 posts <500w and enrich 40 thin pages; verify: word_count >= 500 on targeted URLs",
            "Commercial listicle for 'ai test case generator' (SERP = 10 vendor pages); verify: indexed + Brave top-20 check",
            "AWS ID-language pillar /aws/ + hub-spoke links; verify: inlinks >= 3 on cluster pages",
            "GitHub bio + profile link to fau.ai.id (off-site entity fix); verify: offsite matrix links_to_site = true",
            "Add lastmod to sitemap generation; verify: sitemap XML contains real lastmod values",
        ]},
        {"name": "Phase 4: Monitoring & Iteration", "timeframe": "Ongoing", "items": [
            "30-day recheck: 5-6 brand/entity queries (see ACTION-PLAN); target: fau.ai.id in top-10 for name",
            "Configure GSC + GA4 (+ optional Moz) for field CWV, indexation, backlinks; verify: claude-seo doctor tier > 0",
            "Rich Results Test on all templates after schema deploy",
        ]},
    ],
}

envelope = {
    "meta": meta,
    "summary": summary,
    "categories": categories,
    "keyword_opportunities": {
        "data_source": kw.get("data_source", ""),
        "note": kw.get("numeric_disclaimer", ""),
        "items": kw.get("rows", []),
    },
    "paa_and_questions": {
        "data_source": "SERP PAA + related searches (Brave, this session); live Google PAA box not directly queried",
        "items": paa_items,
    },
    "competitor_comparison": {
        "selection_method": comp.get("selection_method", ""),
        "competitors": competitors,
        "dimensions": dimensions,
    },
    "content_gaps": agg.get("content_gaps", []),
    "ai_readiness": ai_readiness,
    "assistant_visibility": {
        "tested_date": "2026-12-03",
        "recheck_date": assistant_visibility.get("recheck_date", "2027-01-02"),
        "method": "Search & Entity Grounding Check (WebSearch Proxy)",
        "disclaimer": assistant_visibility.get(
            "disclaimer",
            "Point-in-time directional snapshot; LLM answers vary by model, session, and location."),
        "queries": assistant_visibility.get("queries", []),
    },
    "offsite_entity": {
        "canonical_name": "Fauzan Fathurrahman",
        "alternate_names": ["Fauzan", "fauzan fathurrahman"],
        "profiles": offsite.get("matrix", []),
        "fact_contradictions": offsite.get("fact_contradictions", []),
    },
    "fix_kit": {
        "fixes_dir": "fixes/",
        "unconfirmed_facts": unconfirmed,
        "files": [
            {"filename": f, "type": t, "title": ti, "target": tg, "impact": im, "effort": ef, "ready_to_paste": rp}
            for (f, t, ti, tg, im, ef, rp) in fix_files
        ],
    },
    "supplementary": {
        "backlinks": {
            "data_source": "Common Crawl Web Graph (cc-main-2026-sep-oct-nov) + local outbound parse",
            "note": "tier 0; Moz/Bing absent; domain absent from CC sample = not crawled, not low authority; DA/PA/spam null",
            "findings": backlinks,
        },
        "sxo": {"gap_score": 55, "findings": sxo},
        "visual_mobile": {"findings": visual, "screenshots_dir": "screenshots/"},
    },
    "limitations": [
        "Crawl truncated at 100 pages (sitemap has 192 URLs) — site-wide counts are lower bounds",
        "No GSC/GA4/CrUX/PSI credentials — no field Core Web Vitals, indexation or traffic data; CWV are lab estimates",
        "No DataForSEO/Moz — keyword volumes/difficulty and DA/PA left null",
        "Assistant visibility via search-engine proxy only (not live assistant scrapers)",
        "robots.txt AI Content-Signal policy: Content-Signal missing inside 9 named agent groups (RFC 9309 gap)",
    ],
    "recheck": {
        "target_date": "2027-01-02",
        "checks": [
            "Re-run 5-6 brand/entity queries; target fau.ai.id in Brave top-10 for 'fauzan fathurrahman'",
            "Re-crawl: duplicate_descriptions == 0, breadcrumb URLs single-slash, 0 broken internal links",
            "Validate Person + BlogPosting JSON-LD in Rich Results Test",
            "Re-run Lighthouse Agentic Browsing (expect 3/3 + assistant UAs unblocked)",
            "Configure GSC and re-run for indexation + field CWV",
        ],
    },
    "action_plan": action_plan,
    "artifacts": {"findings_dir": "findings/", "screenshots_dir": "screenshots/", "fixes_dir": "fixes/"},
    "psi": {},
    "crux": {},
    "crux_history": {},
    "gsc": {},
    "inspection": {},
}
for k in ("psi", "crux", "crux_history", "gsc", "inspection"):
    if not envelope[k]:
        del envelope[k]

out = os.path.join(BASE, "audit-data.json")
with open(out, "w") as f:
    json.dump(envelope, f, indent=2, ensure_ascii=False)
print(f"wrote {out} | health={health} | categories={len(categories)} "
      f"| kw={len(kw.get('rows', []))} | paa={len(paa_items)}")



