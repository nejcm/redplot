import { h } from 'vue'
import { withBase } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import Chart from './Chart.vue'
import './logo.css'

const logo = (theme, alt) => h('img', { class: ['home-logo', theme], src: withBase(`/redplot-${theme}.png`), alt, width: 1200, height: 287 })

export default {
  extends: DefaultTheme,
  Layout: () => h(DefaultTheme.Layout, null, { 'home-hero-info-before': () => [logo('light', 'redplot'), logo('dark', 'redplot')] }),
  enhanceApp: ({ app }) => { app.component('Chart', Chart) },
}
