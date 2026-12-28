// Preview while writing: `npm run dev`. Build: `npm run build`, then `npm run preview`. Run `npm ci` once before.
import { defineConfig } from 'vitepress'

const page = (text, link) => ({ text, link })
const icon = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="#2563eb"><path d="M1 9h4v6H1zM6 5h4v10H6zM11 1h4v14h-4z"/></svg>'

export default defineConfig({
  title: 'redplot',
  description: 'A charts library for the Blood language: live charts and SVG from your own records.',
  lang: 'en-GB',
  base: '/redplot/',
  cleanUrls: true,
  head: [['link', { rel: 'icon', href: `data:image/svg+xml,${encodeURIComponent(icon)}` }]],
  // The pictures are in gallery/. As files, only those of the current theme are loaded.
  vite: { server: { fs: { allow: ['..'] } }, build: { assetsInlineLimit: 0 } },
  // Shiki has no grammar for Blood. Rust's is the closest: it shares nearly all of the keywords.
  markdown: { languageAlias: { blood: 'rust' } },
  themeConfig: {
    search: { provider: 'local' },
    outline: [2, 3],
    nav: [page('Get started', '/get-started'), page('Charts', '/charts/'), page('API', '/api/redplot')],
    sidebar: [
      page('Get started', '/get-started'),
      {
        text: 'Charts',
        items: [
          page('Overview', '/charts/'), page('Bar', '/charts/bar'), page('Horizontal bar', '/charts/horizontal-bar'),
          page('Line', '/charts/line'), page('Area', '/charts/area'), page('Scatter', '/charts/scatter'), page('Combined', '/charts/combined'),
        ],
      },
      {
        text: 'Guides',
        items: [
          page('Axes and dates', '/guides/axes'), page('Missing data and warnings', '/guides/missing-data'), page('Themes', '/guides/themes'),
          page('Tooltips and clicks', '/guides/tooltips-and-clicks'), page('Keyboard', '/guides/keyboard'), page('Custom layers', '/guides/custom-layers'),
        ],
      },
      { text: 'API reference', items: [page('redplot', '/api/redplot'), page('redplot.ui', '/api/redplot-ui')] },
      page('Known limits', '/known-limits'),
    ],
  },
})
