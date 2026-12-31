// Preview while writing: `npm run dev`. Build: `npm run build`, then `npm run preview`. Run `npm ci` once before.
import { defineConfig } from 'vitepress'

const page = (text, link) => ({ text, link })

export default defineConfig({
  title: 'redplot',
  description: 'A charts library for the Blood language: live charts and SVG from your own records.',
  lang: 'en-GB',
  base: '/redplot/',
  cleanUrls: true,
  head: [
    ['link', { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' }],
    ['link', { rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap' }],
    ['link', { rel: 'icon', href: '/redplot/redplot-icon.svg' }],
    ['meta', { property: 'og:image', content: 'https://nejcm.github.io/redplot/redplot-social.png' }],
    ['meta', { name: 'theme-color', content: '#0b0710' }],
  ],
  // The pictures and interactive charts are in gallery/. As files, only those of the current theme are loaded.
  vite: { publicDir: '../logo', server: { fs: { allow: ['..'] } }, build: { assetsInlineLimit: 0 } },
  // Shiki has no grammar for Blood. Rust's is the closest: it shares nearly all of the keywords.
  markdown: { languageAlias: { blood: 'rust' } },
  themeConfig: {
    logo: '/redplot-icon.svg',
    search: { provider: 'local' },
    outline: [2, 3],
    nav: [page('Get started', '/get-started'), page('Charts', '/charts/'), page('Guides', '/guides/themes'), page('API', '/api/redplot')],
    socialLinks: [{ icon: 'github', link: 'https://github.com/nejcm/redplot' }],
    footer: { message: 'Released under the MIT licence.', copyright: 'Copyright © nejcm' },
    sidebar: [
      page('Get started', '/get-started'),
      {
        text: 'Charts',
        items: [
          page('Overview', '/charts/'), page('Which chart?', '/guides/choosing-a-chart'), page('Bar', '/charts/bar'), page('Horizontal bar', '/charts/horizontal-bar'), page('Range bar', '/charts/range-bar'),
          page('Line', '/charts/line'), page('Area', '/charts/area'), page('Range band', '/charts/range-band'),
          page('Scatter', '/charts/scatter'), page('Error bars', '/charts/error-bars'), page('Bubble', '/charts/bubble'), page('Heatmap', '/charts/heatmap'), page('Pie and donut', '/charts/pie'), page('Histogram', '/charts/histogram'), page('Box plot', '/charts/box-plot'),
          page('Combined', '/charts/combined'),
        ],
      },
      {
        text: 'Guides',
        items: [
          page('Publish as SVG or HTML', '/guides/publishing-svg'), page('Axes and dates', '/guides/axes'), page('Sorting and "Other"', '/guides/sorting-and-other'), page('Sparklines', '/guides/sparklines'), page('Reference lines', '/guides/reference-lines'), page('Missing data and warnings', '/guides/missing-data'), page('Themes', '/guides/themes'),
          page('Tooltips and clicks', '/guides/tooltips-and-clicks'), page('Keyboard', '/guides/keyboard'), page('Custom layers', '/guides/custom-layers'),
        ],
      },
      { text: 'API reference', items: [page('redplot', '/api/redplot'), page('redplot.ui', '/api/redplot-ui')] },
      page('Performance', '/performance'),
      page('Known limits', '/known-limits'),
    ],
  },
})
