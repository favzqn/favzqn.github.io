#!/usr/bin/env python3
"""Render markdown tables from audit-data.json into tables_md.txt."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(BASE, "audit-data.json")))
out = []

out.append("### Keyword Opportunity Table\n")
out.append("| # | Keyword | Cluster | Intent | Difficulty | Opportunity | Volume | Current ranking (observed) | Action | Target |")
out.append("|---|---------|---------|--------|------------|-------------|--------|---------------------------|--------|--------|")
for i, k in enumerate(d["keyword_opportunities"]["items"], 1):
    out.append("| {} | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
        i, k.get("keyword", ""), k.get("cluster", ""), k.get("intent", ""),
        k.get("est_difficulty", ""), k.get("opportunity", ""),
        k.get("search_volume") if k.get("search_volume") is not None else "null",
        (k.get("current_ranking") or "").replace("|", "/")[:80],
        (k.get("recommended_action") or "").replace("|", "/")[:60],
        k.get("target_url", "")))
out.append("")
out.append(f"Data source: {d['keyword_opportunities']['data_source']}")
out.append(f"")
out.append(f"_{d['keyword_opportunities']['note']}_")
out.append("")

out.append("### PAA / Questions\n")
out.append("| Question | Source | Intent | Funnel | Answered on site? | Target |")
out.append("|----------|--------|--------|--------|--------------------|--------|")
for q in d["paa_and_questions"]["items"]:
    ans = "Yes" if q.get("answered_on_site") else "No"
    out.append("| {} | {} | {} | {} | {} | {} |".format(
        q.get("question", "").replace("|", "/"), q.get("source_type", ""),
        q.get("intent", ""), q.get("funnel_stage", ""), ans, q.get("target_url", "")))
out.append("")

out.append("### Competitor Snapshot\n")
out.append(f"Selection: {d['competitor_comparison']['selection_method']}")
out.append("")
out.append("| Competitor | Observed strength |")
out.append("|------------|-------------------|")
raw = json.load(open(os.path.join(BASE, "findings", "cluster.json")))
agg = next(x for x in raw if not x.get("title"))
for c in agg["competitor_comparison"].get("competitors", []):
    if isinstance(c, dict):
        out.append("| {} (query: {}) | {} |".format(
            c.get("domain", ""), c.get("query", ""),
            (c.get("observed", "") + " — " + json.dumps(c.get("vs_site", {}))[:180]).replace("|", "/")))
out.append("")

out.append("### Content Gap Matrix\n")
out.append("| Topic | Gap type | Funnel | Why it matters | Format | Priority | Effort |")
out.append("|-------|----------|--------|----------------|--------|----------|--------|")
for g in d["content_gaps"]:
    out.append("| {} | {} | {} | {} | {} | {} | {} |".format(
        g.get("topic", ""), g.get("gap_type", ""), g.get("funnel_stage", ""),
        (g.get("why_it_matters", "")).replace("|", "/"),
        g.get("recommended_format", ""), g.get("priority", ""), g.get("effort", "")))
out.append("")

out.append("### Assistant Visibility — Search & Entity Grounding Check (WebSearch Proxy)\n")
out.append(f"Tested: {d['assistant_visibility']['tested_date']} · Recheck: {d['assistant_visibility']['recheck_date']}")
out.append("")
out.append("| Query | Type | Appeared? | Domain cited? | Sources cited | Errors |")
out.append("|-------|------|-----------|---------------|---------------|--------|")
for q in d["assistant_visibility"]["queries"]:
    out.append("| {} | {} | {} | {} | {} | {} |".format(
        q.get("query", "").replace("|", "/"), q.get("query_type", ""),
        q.get("appeared", ""), q.get("domain_cited", ""),
        ", ".join(q.get("sources_cited", [])[:5]).replace("|", "/"),
        q.get("factual_errors", "")))
out.append("")
out.append(f"_{d['assistant_visibility']['disclaimer']}_")
out.append("")

out.append("### Off-Site Entity Consistency Matrix\n")
out.append("| Platform | URL | Links to site? | Name match | Facts status | Notes |")
out.append("|----------|-----|----------------|------------|--------------|-------|")
for p in d["offsite_entity"]["profiles"]:
    out.append("| {} | {} | {} | {} | {} | {} |".format(
        p.get("platform", ""), p.get("url", ""), p.get("links_to_site", ""),
        p.get("name_match", ""), p.get("facts_status", ""),
        (p.get("notes", "")).replace("|", "/")))
out.append("")
for c in d["offsite_entity"]["fact_contradictions"]:
    out.append(f"- Contradiction: {c}")
out.append("")

with open(os.path.join(BASE, "tables_md.txt"), "w") as f:
    f.write("\n".join(out))
print(f"wrote tables_md.txt ({len(out)} lines)")
