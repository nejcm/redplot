import DefaultTheme from 'vitepress/theme'
import Chart from './Chart.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp: ({ app }) => { app.component('Chart', Chart) },
}
