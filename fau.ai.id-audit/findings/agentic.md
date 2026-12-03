# Agent-Readiness Audit — https://fau.ai.id/

Checked 2026-12-03. Tools: `lighthouse_agentic.py`, `agentic_check.py`, `agent_ux_check.py` (claude-seo 2.7.1).

## Summary

- **Lighthouse Agentic Browsing: 3/3 (mobile), 3/3 (desktop)** — Lighthouse 13.5.0, local run, HeadlessChrome 158, 2026-12-03.
- PSI path failed: HTTP 429, `Queries per day` quota of `pagespeedonline.googleapis.com` exceeded (consumer `project_number:583797351490`). Fell back to `--local` (pinned `lighthouse@13.5.0`). Configure a Google API key (`/seo google setup`) for PSI runs.
- **Agent-UX heuristic: 100/100, status `complete`** (separate from the Lighthouse fraction). 418 tree nodes, 35 interactive nodes, 0 unnamed interactive.
- P0 failures: **0** of 3 testable. One P0 (`waf-ua-matrix`) **not tested** — no authorization for agent-UA probing.
- What most limits agents today: user-triggered agent tokens blocked at root (`Claude-User`, `ChatGPT-User`, `Perplexity-User`, `Google-Agent` → `Disallow: /`), plus the contact email only exists behind Cloudflare's JS obfuscation, which resolves to a 404 for fetchers.

## Lighthouse Agentic Browsing — per-audit status

| Audit | Status | Counted | Evidence |
|---|---|---|---|
| `agent-accessibility-tree` | pass | yes | 0 of 33 axe rules failed |
| `cumulative-layout-shift` | pass | yes | CLS 0 (score 1) |
| `llms-txt` | pass | yes | `/llms.txt` 200, H1 + links + >50 chars, 0 issues |
| `webmcp-form-coverage` | N/A | no | no forms / no WebMCP in testing browser |
| `webmcp-registered-tools` | N/A | no (always informative) | 0 tools |
| `webmcp-schema-validity` | N/A | no | no tools, no issues |
| `ard-schema` | N/A | no | no catalog signalled, `/.well-known/ai-catalog.json` 404 |

Fraction math: N = 3 (tree + CLS + llms.txt); informative/N/A audits drop out; `webmcp-registered-tools` never counts. Maximum N is 6.

**Path that would add a counted audit (option, not goal):** publish a valid `/.well-known/ai-catalog.json` — only if real agent resources exist (MCP server, A2A agent, skills). An invalid catalog would add a counted *failure* instead. Nothing on this site currently qualifies → absence is an opportunity, not a defect.

## Findings by priority

### P0 — all testable pass

1. `server-rendered` **pass** — 981 words without JS, no JS shell marker. Agents that skip JS get full content.
2. `robots-reachable` **pass** — 200, 47 groups.
3. `robots-ai-groups` **pass** — deliberate named groups (GPTBot, ClaudeBot, Google-Extended, CCBot, Applebot-Extended, …), no search crawler blocked at root, no nonstandard UA lines.
4. `waf-ua-matrix` **not tested** — no authorization to send AI-agent user-agent tokens. Not a failure; does not block the rest of the report. WAF treatment toward *unverified* traffic remains unknown.

### P1

5. **Content-Signal missing inside named groups** — `content-signal` **warn**. `Content-Signal: search=yes,ai-train=no,use=reference` sits only in the `User-agent: *` block; `named_groups_without_signal` = [GPTBot, ChatGPT-User, ClaudeBot, Claude-User, Perplexity-User, Google-Extended, Google-Agent, Applebot-Extended, CCBot]. A crawler matching a named group reads only that group (RFC 9309); no normative text says Content-Signal escapes that rule. **Fix:** repeat the identical `Content-Signal:` line inside every named group (never touch Allow/Disallow). **Effort:** low. **Surface:** `robots.txt`. **Verify:** rerun `agentic_check.py` → `content-signal` status `pass`, `named_groups_without_signal` empty.

6. **User-triggered agents blocked at root** — `robots-user-agents` **info**. `Disallow: /` for `ChatGPT-User`, `Claude-User`, `Perplexity-User`, `Google-Agent` (plus MistralAI-User, Kimi-User, Amzn-User, meta-externalfetcher, FireCrawl). Documented robots.txt behaviour: Claude-User honours; ChatGPT-User may not apply; Perplexity-User and Google-Agent generally ignore. Effect: agents acting *for a visiting user* are told to leave a fully public site; agents that ignore robots.txt read it anyway → policy inconsistent in practice. **Fix:** decide intent. If the site should be readable by user-browsing agents, remove `Disallow: /` from the user-triggered group and keep training groups blocked. Protect anything private with authentication, not robots.txt. **Effort:** low. **Surface:** `robots.txt`. **Verify:** rerun `agentic_check.py` → `robots-user-agents` evidence `blocked_at_root` shrinks to intended list.
7. **Contact email unreachable for fetchers** — homepage, `/hire`, `/s3-object-lambda`, `/test-automation-at-scale` link to `/cdn-cgi/l/email-protection#…` → **404** (confirmed: `https://fau.ai.id/cdn-cgi/l/email-protection` = 404; crawl `broken_internal_links` lists all 4). Cloudflare email obfuscation needs its JS to decode; JS-skipping fetchers see dead link, agents cannot extract the address. **Fix:** plain `mailto:` link (obfuscation optional on top). **Effort:** low. **Surface:** HTML. **Verify:** rerun crawl → `broken_internal_links` empty for that target.
8. **Markdown delivery absent** — `markdown-delivery` **info**. No `Accept: text/markdown` negotiation (`Vary: Accept` false), no `rel="alternate" type="text/markdown"`, `/index.md` 404. Optional: no consumer agent is confirmed to request Markdown (checked 2026-09-23). **Effort:** medium (Cloudflare Pages: static `.md` siblings or Functions handler). **Surface:** HTTP/HTML. **Verify:** `curl -H 'Accept: text/markdown' https://fau.ai.id/` → `text/markdown` + `Vary: Accept`, or `.md` sibling 200.
9. `llms-txt` **pass** — `/llms.txt` 200, `text/plain`, 3337 bytes, Lighthouse pass, 0 format notes, 0 errors. Sampled links (`/projects/`, `/test-automation-at-scale/`, `/projects/usedcheck/`, `/garden`) all resolve 200. `/llms-full.txt` 404 — fine, not required.
10. `http-404` **pass** — probe URL returns real 404, no catch-all 200.

### P2

11. **No WebMCP tools** — `webmcp-tools` **info** (0 `registerTool(` call sites, 0 forms), `webmcp-entry-point` **na**. W3C Community Group draft, not a standard (WebKit opposes, Mozilla neutral; checked 2026-09-23). Site has no forms/transactions → opportunity only. Skip until a real form (booking, checkout, lead) exists. **Effort:** n/a today. **Verify:** `lighthouse_agentic.py --local` → `webmcp-registered-tools` lists tools.
12. `well-known:api-catalog`, `oauth-*` **na** — 404s correct; no APIs operated.

### P3

13. `ard-catalog`, `well-known:agent-card.json`, `well-known:ucp`, `webmcp-form-annotations` **na** — correct absences. Publish ai-catalog.json only with real agent resources; UCP only if commerce runs.

### Cross-reference (other agents' surface)

- Crawl: ~90 pages share one identical `meta_description` (homepage boilerplate) — hurts snippet quality in AI search results; belongs to the page/meta agent, listed here for completeness. Crawl also: 99×200 / 1×404 (the email-protection URL), 92 thin pages <300w (mostly garden concepts).

## Access policy (three lines, never merged)

- **Training:** `Content-Signal: … ai-train=no` + named training crawlers (GPTBot, ClaudeBot, CCBot, Bytespider, Google-Extended, Applebot-Extended, Amazonbot, …) `Disallow: /` at root.
- **Search:** `Content-Signal: search=yes` + `Allow: /` for `*`; no search crawler blocked at root.
- **User-triggered:** `ChatGPT-User`, `Claude-User`, `Perplexity-User`, `Google-Agent` (+ MistralAI-User, Kimi-User, Amzn-User, meta-externalfetcher, FireCrawl) `Disallow: /`. Several of these vendors do not treat robots.txt as binding → blocked-in-paper-only for them.

## Standards status (dates)

| Item | Status | Checked |
|---|---|---|
| Content-Signal | Cloudflare CC0 policy + IETF individual draft **expired 2026-04-04**; preference only, not enforcement; Google says it does not act on it | 2026-09-23 |
| WebMCP | W3C Community Group **draft**, not a standard; WebKit opposes, Mozilla neutral; Chrome origin trial M149–M156, no ship milestone | 2026-09-23 |
| ai-catalog.json (ARD) | ARD spec **1.0**, community/spec stage; checked by Lighthouse 13.5 `ard-schema` | 2026-09-23 |
| Web Bot Auth | `draft-ietf-webbotauth-httpsig-protocol-00` (2026-09-01), **individual draft** | 2026-09-23 |
| llms.txt | llmstxt.org community proposal (v2), **not ratified**; Google Search ignores it | 2026-09-23 |
| Lighthouse agentic category | Lighthouse 13.5.0, category labelled "still under development" | 2026-12-03 (run) / 2026-09-23 (source verify) |

**Staleness warning:** `references/vendor-matrix.md` last full check 2026-09-23 = 71 days old (>60-day limit). Rows above carry that date; run `/seo agentic refresh` before quoting any vendor row as current.

## Recommendations (ordered)

1. Repeat `Content-Signal: search=yes,ai-train=no,use=reference` inside every named robots.txt group — evidence: `named_groups_without_signal` 9 groups. Unblocks: consistent signal for group-matched crawlers. Confirm: `agentic_check.py` → `content-signal` pass.
2. Decide user-triggered policy: allow `Claude-User`/`ChatGPT-User`/etc. at root or document intentional block — evidence: `robots-user-agents` `blocked_at_root`. Unblocks: user-browsing agents can fetch public pages. Confirm: rerun same check.
3. Replace `/cdn-cgi/l/email-protection#…` links with `mailto:` — evidence: 4× broken internal links + live 404. Unblocks: contact address readable by fetchers. Confirm: crawl `broken_internal_links` empty.
4. Optional: Markdown delivery; optional ai-catalog.json only if agent resources appear. Neither is a defect today.
5. Configure Google API key (`/seo google setup`) to restore PSI runs and cross-check the local fraction.

## Evidence files

- `raw/lighthouse_local.json` (mobile 3/3), `raw/lighthouse_local_desktop.json` (desktop 3/3), Lighthouse 13.5.0
- `raw/lighthouse_agentic.json` (PSI 429 errors)
- `raw/agentic_check.json`, `raw/agent_ux_check.json`
- `raw/crawl-summary.json`, `raw/robots.txt`, `raw/homepage.html`

Browser-sandbox note: no `sandbox: false` flag and no sandbox warning appeared in any run output — nothing to disclose here.

