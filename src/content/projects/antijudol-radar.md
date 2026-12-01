---
title: 'AntiJudol Radar'
kind: 'OSINT pipeline · Hackathon'
description: 'Find, verify, dedupe and package evidence against illegal Indonesian gambling and loan-shark sites, built for the IMPHNEN Berantas Web Ilegal hackathon under passive-recon-only rules'
image: 'antijudol-dashboard.png'
tech:
  ['Python', 'Playwright', 'SQLite', 'Certificate Transparency', 'RDAP', 'LLM classification', 'GitHub Actions', 'ruff']
github: 'https://github.com/favzqn/antijudol-radar'
featured: true
priority: 4
year: '2026'
role: 'Hackathon entry (IMPHNEN Berantas Web Ilegal, 5–10 Dec 2026) · pipeline + ops UI'
metrics:
  - { value: '4', label: 'discovery sources' }
  - { value: '8', label: 'artifacts per evidence pack' }
  - { value: '5', label: 'workflow states, human-gated' }
  - { value: '0', label: 'active recon actions' }
---

## The Problem

Komdigi (Indonesia's Ministry of Communication and Digital) receives thousands of reports about illegal sites. Most arrive duplicated or unverified. The hackathon (IMPHNEN, Berantas Web Ilegal, 5–10 Dec 2026) scores one point per valid, non-duplicate report, so volume alone loses. Manual discovery is slow, and every submitted report needs evidence a reviewer can check: screenshot, DNS and TLS records, an archive link, a hash manifest.

Two hard constraints shape everything. First, contest rules allow passive recon only. No scanning, no exploitation, no auth bypass. Second, nothing may auto-submit. A human approves every report before it counts.

## What I Built

A pipeline with four stages and a human gate between verification and submission.

```mermaid
flowchart LR
    S1["crt.sh CT logs<br/>30-day window"] --> D[Discover]
    S2["urlhaus host feed"] --> D
    S3["openphish feed"] --> D
    S4["redirect-chain scanner"] --> D
    D --> SC["Keyword score 0–10<br/>gacor, maxwin, pinjol, slot"]
    SC --> DB[("SQLite<br/>identity = normalized URL")]
    DB -->|duplicate| X[Skip, reason logged]
    DB -->|new| V["Verify<br/>fetch + LLM + screenshot + RDAP"]
    V -->|confidence ≥0.55<br/>and not legit| Q[Queue]
    V -->|weak| W[Heuristic tier only]
    Q --> H{"Human approve<br/>or reject"}
    H -->|approve| P["Evidence pack<br/>Bahasa report"]
    H -->|reject| R[Logged for tuning]
    P --> SUB[Team submits to Komdigi]
```

**Discover.** Four passive sources. Certificate-transparency queries on crt.sh filtered to a 30-day window, the urlhaus host feed, the openphish feed, and a redirect-chain scanner that catches compromised legitimate sites funneling traffic to gambling domains. Discovery keywords live in a committed `keywords.txt` with per-term weights (`maxwin88=5`), editable by the team without a restart.

**Score.** Keyword and regex heuristics (gacor, maxwin, zeus, slot, deposit pulsa, pinjol, TLD and brand patterns) produce a 0–10 score before anything expensive runs.

**Dedupe.** SQLite stores findings keyed by normalized URL, so paths and subdomains stay distinct while host-level duplicates collapse. Evidence rows carry SHA-256 hashes. The lifecycle runs `new → queued → approved → reported`, with `rejected` as the other exit.

**Verify.** For each queued URL: SSRF-guarded fetch, Playwright screenshot, RDAP domain-age lookup, and LLM classification through a local cascade. Fast model first (`xmtp/mimo-v2.6-flash` via 9router); when confidence drops below 0.85 the pro model retries; with no router configured the keyword heuristic takes over and marks the finding weak. The model returns a category (`judol | pinjol | scam | legit | uncertain`), a confidence, and quoted evidence.

Auto-queue happens at confidence ≥0.55 when the category is not `legit`. Everything else waits for a human.

## Fetch Safety

The pipeline talks to hostile URLs, so the fetcher assumes the worst:

| Guard | Behavior |
|---|---|
| Schemes | http/https only; private, loopback, link-local and reserved IPs blocked (SSRF) |
| Redirects | scheme + IP revalidated every hop, max 10 hops |
| Response cap | 2 MB per body |
| robots.txt | checked per origin, 1-hour cache, disallowed URLs skipped with the reason recorded |
| Politeness | 2 s between requests to one origin, 5-minute feed cooldown after 429/5xx |
| Execution | no form submission, no auth, no file execution; Playwright runs an isolated profile |
| Prompt injection | page text reaches the LLM as untrusted data in a split system/user prompt; instructions inside the page are never obeyed |

Contest rules stay enforceable in code: GET requests and screenshots only.

## Evidence Pack

Each approved finding writes `reports/<host-path>/`:

```
report.md             Bahasa report text for the reviewer
screenshot.png        Playwright capture of the landing page
page.txt / html.txt   page text and raw HTML as ground truth
dns.txt               A/AAAA/NS/MX records
tls.txt               certificate PEM, issuer, validity
archive.url           web.archive.org save link
manifest.sha256       hashes of every artifact above
page-<slug>.{txt,png} up to 3 inner captures (deposit, register, login…)
```

A reviewer can verify every claim without re-fetching the site.

## Ops UI

`python main.py serve` starts a Jira-style Kanban board on localhost for the team:

![AntiJudol Radar ops dashboard with demo findings: KPI tiles, funnel strip, four-column Kanban with assignees and evidence tiers](/projects/antijudol-dashboard.png)

Four columns (Baru, Terverifikasi, Proses laporan, Selesai) with drag-and-drop transitions. Teammates get assignment badges, a markdown report editor with live preview, image captions, optimistic-locking conflict warnings, search, a "my tasks" filter, and 2-second polling so everyone sees updates.

The review API has no authentication beyond a display name, so the server binds localhost only. For LAN demos the README documents three options: SSH tunnel, tailnet, or reverse proxy with basic auth. A `--token` flag makes every mutating call require a bearer secret.

## Human Gates

Nothing reaches Komdigi without a person:

1. LLM confidence ≥0.55 and category ≠ `legit` to enter the queue
2. `review approve <id> --by <name>` to count the finding
3. `review reported <id>` after the team actually submits

Rejections log category and confidence, which feeds back into keyword weights.

## CI and Evaluation

GitHub Actions runs on every push: `compileall` syntax gate, `ruff` lint, Playwright browser install, and `python -m tests.test_selfcheck`, which covers failure scenarios too. An eval harness (`eval/run_eval.py` against `eval/dataset.jsonl`) scores classification metrics, documented in `RUNBOOK.md`.

## Limits

Live discovery yield has run near zero new domains per day. The PRD tracks that as a source-yield problem in issue #53, separate from pipeline health. Without an LLM key the verify stage degrades to the keyword heuristic and marks findings weak-tier. We wrote both gaps down instead of papering over them.

## Links

- **Source**: [github.com/favzqn/antijudol-radar](https://github.com/favzqn/antijudol-radar)
- **Hackathon**: IMPHNEN Berantas Web Ilegal, 5–10 Dec 2026
- **Docs in repo**: `PRD.md` (spec), `WRITEUP.md` (top-3 submission), `RUNBOOK.md` (eval), `README_COLLABORATIVE.md` (ops UI)
