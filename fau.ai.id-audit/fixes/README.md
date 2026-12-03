# Fix Kit — fau.ai.id (audit 2026-12-03)

Ready-to-paste files from the full SEO audit. Verify each against the live
site before deploying; nothing here invents facts.

## Files

| File | Deploy to | Notes |
|------|-----------|-------|
| `01-person-schema.jsonld` | Homepage `<head>` (or layout that renders on `/`) | Person/ProfilePage JSON-LD. `sameAs` = GitHub + LinkedIn (verified). |
| `02-breadcrumb-fixed-example.jsonld` | Reference for `src/components/seo/StructuredData.astro` | Corrected BreadcrumbList: single slash, trailing slash, proper `@id`. |
| `03-blogposting-schema.jsonld` | Post layout `<head>` | BlogPosting shape with `description` fed from per-post excerpt. |
| `04-titles-and-descriptions.csv` | Apply rows to `src/config.ts` + layouts | 12 priority URL rows: current vs proposed title + meta description. |

## Deployment checklist

1. Reconcile live site description vs local `src/config.ts` (deploy drift observed).
2. Paste/verify `01` JSON-LD → test in Rich Results Test.
3. Fix breadcrumb concat bug in `StructuredData.astro` (currently `siteUrl` ends
   with `/`, producing `https://fau.ai.id//experience`).
4. Wire per-post `excerpt`/description into BlogPosting `description` (03).
5. Apply `04` CSV rows → rebuild → re-crawl: `duplicate_descriptions` must drop
   from 88 toward 0 (other pages keep template fallback until templated).
6. `curl -s https://fau.ai.id/robots.txt` after UA unblock; confirm
   `ChatGPT-User`, `Claude-User`, `Perplexity-User`, `Google-Agent` no longer
   `Disallow: /` (training blocks stay).

## Verification commands

```bash
# breadcrumb double-slash gone
grep -R "//experience" dist/ | head          # expect empty
# unique descriptions
claude-seo run crawl_site.py https://fau.ai.id/ --output /tmp/c.json --json   # check duplicate_descriptions
# JSON-LD valid
python3 -c "import json;json.load(open('fixes/01-person-schema.jsonld'))"
```

## TO CONFIRM (do not ship guessed values)

- `01-person-schema.jsonld`: `jobTitle` / `worksFor` values — confirm exact strings.
- `03-blogposting-schema.jsonld`: per-post `description` — currently omitted; add only from real excerpts.
- `04-titles-and-descriptions.csv`: proposed descriptions assume local `src/config.ts`
  matches production — live description differed at audit time (deploy drift).
