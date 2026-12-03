---
title: "Senara"
kind: 'Interactive story platform'
description: "Free interactive story platform teaching life skills through visual novels"
image: "senara-home.png"
tech: ["Astro", "TypeScript", "Tailwind CSS", "i18n"]
live: "https://senara.fau.ai.id"
github: "https://github.com/favzqn/senara"
featured: false
priority: 22
role: 'Side project'
metrics:
  - { value: '2', label: 'story worlds' }
  - { value: '2', label: 'languages' }
  - { value: '0', label: 'servers needed' }
---

<video src="/projects/senara-brag.mp4" poster="/projects/senara-brag.jpg" controls muted playsinline preload="metadata" width="1920" height="1080"></video>

## The Problem

Life skills education (mental health, financial literacy, communication) is usually delivered through lectures, textbooks, or boring compliance modules. Nobody remembers them. Young people in Indonesia needed something engaging that doesn't feel like school.

## What I Built

A free, nonprofit interactive story platform that teaches life skills through visual novel-style stories. Users make choices that shape the narrative, learning by living through scenarios instead of being told what to do.

**Core features:**
- **2 story worlds shipped**: a voice-acted mental health story (5 chapters) and an inclusion story told through Indonesian Sign Language, with a contribution format for educators to write more
- **Interactive story engine** with branching narratives and voice acting
- **2 languages** (Indonesian, English) with full translation system
- **Story browser** with filters, search, and difficulty levels
- **Dark mode** with system preference detection
- **Offline support** via service worker

### Screenshots

![Homepage](/projects/senara-home.png)

![Stories collection](/projects/senara-stories.png)

![VN player in action](/projects/senara-vn-playing.png)

```mermaid
flowchart LR
    C["Story content<br/>2 story worlds"] --> A["Astro<br/>static build"]
    A --> I["Custom i18n<br/>id · en"]
    I --> H["Cloudflare Pages<br/>no server, no database"]
    H --> U["Readers<br/>VN player + choices"]
    U -.->|service worker| H
```

## Technical Decisions

![Story collection with filters and search](/projects/senara-collection.jpg)



- **Astro** (static output, fast loads, no server needed)
- **Custom i18n system** (data-attribute approach for 2 languages without runtime overhead)
- **Tailwind CSS** (rapid styling with consistent design tokens)
- **Cloudflare Pages** (global CDN, CI deploys from GitHub Actions, zero config)
- **No database** (all content static, deployable anywhere)

## Result

<mark>Live at senara.fau.ai.id: 2 stories in 2 languages, free and open source, served as pure static files from Cloudflare Pages</mark>. Contribution guidelines let educators and writers add new stories.

**Shows:** Astro, custom i18n, static content architecture, open-source maintenance
