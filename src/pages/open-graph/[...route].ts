import { getCollection } from 'astro:content'
import { OGImageRoute } from 'astro-og-canvas'
import { themeConfig } from '../../config'

const posts = await getCollection('posts')
const projects = await getCollection('projects')
const notes = await getCollection('notes')

// Map posts
const postPages = Object.fromEntries(
  posts.map(({ id, data }) => [id.replace(/\.(md|mdx)$/, ''), data])
)

// Map projects
const projectPages = Object.fromEntries(
  projects.map(({ id, data }) => [`projects/${id}`, data])
)

// Map garden notes (published only — matches getPublishedNotes)
const notePages = Object.fromEntries(
  notes
    .filter(
      (n) =>
        !n.data.draft &&
        !n.id.startsWith('_') &&
        !!n.data.status &&
        ['evergreen', 'mature'].includes(n.data.status) &&
        n.data.type !== 'meta' &&
        n.data.type !== 'overview'
    )
    .map(({ id, data }) => [
      `garden/${id}`,
      { title: data.title, description: data.description || `${data.title} · Garden note` }
    ])
)

// Map top-level pages (unique titles + personal OG images)
const staticPages = {
  home: {
    title: `${themeConfig.site.title} · Software Engineer & SDET`,
    description: themeConfig.site.description
  },
  hire: {
    title: `Work With Me · ${themeConfig.site.title}`,
    description:
      'Work with Fauzan Fathurrahman: full-stack development, test automation systems, and SDET consulting — services, process, and availability.'
  },
  experience: {
    title: `Experience · ${themeConfig.site.title}`,
    description:
      '7 years across test automation and product engineering — FrankieOne, TipTip, Mekari, Chatbiz: roles, stacks, and measurable impact.'
  },
  projects: {
    title: `Projects · ${themeConfig.site.title}`,
    description:
      'Case studies with problem/solution/result structure: offline-first apps, reconciliation platforms, chatbot systems, and AI tooling.'
  },
  blog: {
    title: `Blog · ${themeConfig.site.title}`,
    description:
      'Essays on software engineering, test automation, building products, technology, and the occasional rabbit hole.'
  },
  garden: {
    title: `Garden · ${themeConfig.site.title}`,
    description: 'Notes, book summaries, and working knowledge from the digital garden.'
  }
}

// Combine
const pages = { ...postPages, ...projectPages, ...notePages, ...staticPages }

export const { getStaticPaths, GET } = OGImageRoute({
  param: 'route',
  pages,
  getImageOptions: (_path, page) => ({
    title: page.title,
    description: page.description || themeConfig.site.title,
    logo: {
      path: 'public/og/og-logo.png',
      size: [80, 80]
    },
    bgGradient: [[255, 255, 255]],
    bgImage: {
      path: 'public/og/og-bg.png',
      fit: 'fill'
    },
    padding: 64,
    font: {
      title: {
        color: [28, 28, 28],
        size: 68,
        weight: 'SemiBold',
        families: ['Inter']
      },
      description: {
        color: [180, 180, 180],
        size: 40,
        weight: 'Medium',
        families: ['Inter']
      }
    },
    fonts: [
      'https://cdn.jsdelivr.net/npm/@fontsource/inter@5.0.16/files/inter-latin-600-normal.woff2',
      'https://cdn.jsdelivr.net/npm/@fontsource/inter@5.0.16/files/inter-latin-400-normal.woff2',
    ]
  })
})