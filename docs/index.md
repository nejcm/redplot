---
layout: home
title: redplot — Charts for the Blood language
titleTemplate: false
description: Native charts for the Blood language with zero core dependencies. Plot your own records as standalone SVG, interactive HTML with tooltips, or live Blood UI windows.
markdownStyles: false
pageClass: rp-landing-page
---

<div class="rp-landing">

  <section id="top" class="rp-section rp-hero">
    <div class="rp-badge"><i class="rp-badge-dot" aria-hidden="true"></i>v{{ version }} · MIT · Blood {{ toolchain }} · 0 deps</div>
    <h1>Charts for the <span>Blood</span> language.</h1>
    <p class="rp-lead">Build charts straight from your own records — no intermediate table. Export crisp SVGs, interactive HTML with tooltips, or live Blood UI windows in light, dark or neon.</p>
    <div class="rp-actions">
      <a class="rp-button rp-button-primary" :href="withBase('/get-started')">Get started</a>
      <a class="rp-button rp-button-secondary" :href="withBase('/charts/')">See all charts</a>
      <a class="rp-button rp-button-secondary" :href="withBase('/api/redplot')">API reference</a>
    </div>
    <div class="rp-capabilities">
      <span v-for="item in capabilities" :key="item.name">
        <i aria-hidden="true"></i><strong>{{ item.name }}</strong>{{ item.detail }}
      </span>
    </div>
    <nav class="rp-section-links" aria-label="On this page">
      <a href="#showcase">showcase</a>
      <a href="#install">quick start</a>
      <a href="#charts">charts</a>
      <a href="#docs">docs</a>
    </nav>
  </section>

  <section id="showcase" class="rp-section rp-stage-section">
    <div class="rp-frame rp-stage-frame">
      <div class="rp-frame-heading">
        <div class="rp-stage-title">
          <span class="rp-status-dot" :class="`is-${look}`" aria-hidden="true"></span>
          <span>{{ look === 'neon' ? 'redplot.neon() · phosphor svg' : `redplot.${look}() · interactive html` }}</span>
        </div>
        <div class="rp-frame-toggles">
          <div class="rp-toggle-group" role="group" aria-label="Chart example">
            <button
              v-for="item in showcaseCharts"
              :key="item.id"
              type="button"
              :class="{ active: selectedChart === item.id }"
              :aria-pressed="selectedChart === item.id"
              @click="selectedChart = item.id"
            >{{ item.label }}</button>
          </div>
          <div class="rp-toggle-group rp-toggle-look" role="group" aria-label="Chart style">
            <button
              v-for="mode in looks"
              :key="mode"
              type="button"
              :class="{ active: look === mode }"
              :aria-pressed="look === mode"
              @click="look = mode"
            >{{ mode }}</button>
          </div>
        </div>
      </div>
      <div class="rp-stage" :class="`is-${look}`">
        <div class="rp-screen" :class="`is-${look}`">
          <div class="rp-screen-viewport" ref="stageBox">
            <img
              v-if="look === 'neon'"
              class="rp-chart-img"
              :src="activeChart.neon"
              :alt="activeChart.alt"
              width="640"
              height="320"
            >
            <div v-else-if="interactiveHtml" class="rp-chart-live" v-html="interactiveHtml" />
            <img
              v-else
              class="rp-chart-img"
              :src="look === 'dark' ? activeChart.darkSvg : activeChart.lightSvg"
              :alt="activeChart.alt"
              width="640"
              height="320"
            >
          </div>
        </div>
        <p class="rp-stage-caption" v-if="look === 'neon'">
          Rendered by <code>redplot.neon()</code> — phosphor glow and scanlines built into SVG and Blood UI. Switch to
          <button type="button" class="rp-inline-switch" @click="look = 'dark'">dark</button> or
          <button type="button" class="rp-inline-switch" @click="look = 'light'">light</button>
          for live hover tooltips and arrow-key navigation.
        </p>
        <p class="rp-stage-caption" v-else>
          Live <code>Chart.html()</code> fragment with <code>redplot.script()</code> — move the pointer over marks or press Tab and arrow keys to inspect values.
          <a :href="activeChart.href">Open the {{ activeChart.label }} page →</a>
        </p>
      </div>
    </div>
  </section>

  <section class="rp-section rp-features">
    <div class="rp-grid rp-feature-grid">
      <div v-for="feature in features" :key="feature.title" class="rp-feature">
        <div class="rp-accent">{{ feature.title }}</div>
        <div v-html="feature.body"></div>
      </div>
    </div>
  </section>

  <section id="install" class="rp-section rp-content-section">
    <h2 class="rp-eyebrow">quick start</h2>
    <div class="rp-frame">
      <div class="rp-tabs" role="tablist" aria-label="Quick start examples">
        <button
          v-for="(label, index) in installTabs"
          :id="`rp-tab-${index}`"
          :key="label"
          ref="tabButtons"
          type="button"
          role="tab"
          :class="{ active: tab === index }"
          :aria-selected="tab === index"
          :aria-controls="`rp-pane-${index}`"
          :tabindex="tab === index ? 0 : -1"
          @click="tab = index"
          @keydown="onTabKey"
        >{{ label }}</button>
      </div>
      <div class="rp-code-pane">
        <div v-show="tab === 0" id="rp-pane-0" role="tabpanel" aria-labelledby="rp-tab-0">
          <pre><span><span class="rp-code-comment">// package.blood — omit the last two lines for SVG / HTML alone</span></span><span><mark>Package</mark> {</span><span>    name: <b>"charts"</b></span><span>    entry: <b>"charts.main"</b></span><span>    toolchain: <b>"{{ toolchain }}"</b></span><span>    deps: [</span><span>        <mark>Dep</mark> { name: <b>"redplot"</b>, source: .<mark>Git</mark> { url: <b>"https://github.com/nejcm/redplot.git"</b>, tag: <b>"v{{ version }}"</b>, path: <b>"core"</b> } }</span><span>        <span class="rp-code-comment">// Only for live Blood UI charts:</span></span><span>        <mark>Dep</mark> { name: <b>"redplot.ui"</b>, source: .<mark>Git</mark> { url: <b>"https://github.com/nejcm/redplot.git"</b>, tag: <b>"v{{ version }}"</b>, path: <b>"ui"</b> }, allow_ffi: <em>true</em> }</span><span>        <mark>Dep</mark> { name: <b>"ui"</b>, source: .<mark>Blood</mark>, allow_ffi: <em>true</em>, allow_callbacks: [<b>"blood_ui_live_relayout_cb"</b>] }</span><span>    ]</span><span>}</span><span>&nbsp;</span><span><b>$ </b>blood pkg lock</span></pre>
        </div>
        <div v-show="tab === 1" id="rp-pane-1" role="tabpanel" aria-labelledby="rp-tab-1">
          <pre v-pre><span><em>struct</em> <mark>Month</mark> { name: str, revenue: f64, goal: f64 }</span><span>&nbsp;</span><span><em>fn</em> chart(months: Vec&lt;<mark>Month</mark>&gt;) -&gt; redplot.<mark>Chart</mark> {</span><span>    redplot.new()</span><span>        .bar(months, { r =&gt; r.name.clone() }, { r =&gt; r.revenue }, name: <b>"Revenue"</b>)</span><span>        .line(months, { r =&gt; r.name.clone() }, { r =&gt; r.goal }, name: <b>"Goal"</b>)</span><span>        .title(<b>"Revenue against goal"</b>)</span><span>}</span><span>&nbsp;</span><span class="rp-code-comment">// Pick light(), dark(), neon(), or light() with dark: .Some(redplot.dark())</span><span><em>pub fn</em> main() <em>needs</em> { std.sys.<mark>Stdio</mark> } <em>fails</em> { std.sys.<mark>IoError</mark> } {</span><span>    std.sys.<mark>Stdio</mark>.write_out(chart(months).svg(640.0, 320.0, redplot.neon()))?</span><span>}</span></pre>
        </div>
        <div v-show="tab === 2" id="rp-pane-2" role="tabpanel" aria-labelledby="rp-tab-2">
          <pre v-pre><span class="rp-code-comment">// Emit an interactive &lt;redplot-chart&gt; fragment with precomputed hit tables</span><span><em>let</em> fragment = chart.html(640.0, 320.0, redplot.dark())</span><span>&nbsp;</span><span class="rp-code-comment">// Write the tiny helper script once per site</span><span><em>let</em> helper = redplot.script()</span><span>&nbsp;</span><span class="rp-code-comment">&lt;!-- Drop both into any static page — pointer, touch and arrow keys work --&gt;</span><span>&lt;script type=<b>"module"</b> src=<b>"redplot.js"</b>&gt;&lt;/script&gt;</span></pre>
        </div>
        <div v-show="tab === 3" id="rp-pane-3" role="tabpanel" aria-labelledby="rp-tab-3">
          <pre v-pre><span class="rp-code-comment">// Lay out once when data or size changes; hovering never re-runs layout</span><span><em>let</em> live = redplot.ui.prepare(chart, 800.0, 400.0, redplot.neon(), redplot.ui.fonts(window))</span><span>&nbsp;</span><span><em>fn</em> draw(s: <mark>State</mark>, <em>mut</em> v: ui.<mark>View</mark>&lt;<mark>Msg</mark>&gt;) {</span><span>    redplot.ui.show(s.chart, <em>mut</em> v, <b>"chart"</b>, s.hover, { e =&gt; <mark>Msg</mark>.Chart(e) },</span><span>        w: v.width().to_f64(), h: v.height().to_f64(), highlight: <em>true</em>)</span><span>}</span><span>&nbsp;</span><span class="rp-code-comment">// Handle .Hover(sel), .Click(sel) and .Resized { w, h } in your update loop</span></pre>
        </div>
      </div>
    </div>
  </section>

  <section id="charts" class="rp-section rp-content-section">
    <div class="rp-section-heading">
      <h2 class="rp-eyebrow">built-in chart types</h2>
      <p>Every layer starts with <code>redplot.new()</code> and composes on the same axes.</p>
    </div>
    <div class="rp-grid rp-chart-grid">
      <a v-for="chart in chartCards" :key="chart.id" :href="chart.href" class="rp-chart-card">
        <div class="rp-accent">{{ chart.title }}</div>
        <div>{{ chart.body }}</div>
        <small>docs →</small>
      </a>
    </div>
    <div class="rp-grid rp-extra-grid">
      <a v-for="extra in extras" :key="extra.name" :href="extra.href" class="rp-extra-cell">
        <div>{{ extra.name }}</div>
        <small>{{ extra.body }}</small>
      </a>
    </div>
  </section>

  <section id="outputs" class="rp-section rp-content-section">
    <h2 class="rp-eyebrow">one chart, three outputs</h2>
    <div class="rp-grid rp-pipeline-grid">
      <div v-for="step in outputs" :key="step.call" class="rp-pipe-step">
        <div class="rp-pipe-cmd">{{ step.call }}</div>
        <div class="rp-pipe-title">{{ step.title }}</div>
        <div class="rp-pipe-body">{{ step.body }}</div>
      </div>
    </div>
  </section>

  <section id="themes" class="rp-section rp-content-section">
    <h2 class="rp-eyebrow">themes &amp; custom layers</h2>
    <div class="rp-grid rp-write-grid">
      <div class="rp-write-code">
        <pre v-pre><span class="rp-code-comment">// Start from light, dark or neon and tune only what you need.</span><span class="rp-code-comment">// Works identically from Blood or parsed from JSON.</span><span><em>let</em> style = redplot.<mark>Theme</mark> {</span><span>    base: .<mark>Neon</mark></span><span>    glow: .<mark>Some</mark>(0.65)</span><span>    scanlines: .<mark>Some</mark>(0.10)</span><span>    bar_radius: .<mark>Some</mark>(4.0)</span><span>    line_width: .<mark>Some</mark>(2.5)</span><span>}.style()</span><span>&nbsp;</span><span class="rp-code-comment">// Or let one SVG follow the reader's system theme:</span><span><em>let</em> svg = chart.svg(640.0, 320.0, redplot.light(),</span><span>    dark: .<mark>Some</mark>(redplot.neon()), resize: <em>true</em>)</span></pre>
      </div>
      <div class="rp-write-notes">
        <div>
          <strong>neon &amp; scanlines</strong>
          <p><code>glow</code> and <code>scanlines</code> run from <code>0.0</code> to <code>1.0</code> on any base theme — subtle phosphor warmth or full CRT bloom.</p>
        </div>
        <div>
          <strong>blood or json</strong>
          <p>Serialise <code>redplot.Theme</code> to JSON and pass it to <code>Chart.svg</code>, <code>Chart.html</code> or <code>Live.restyle</code> at runtime.</p>
        </div>
        <div>
          <strong>custom layers</strong>
          <p>Build chart types redplot does not ship using public <code>Mark</code>, <code>Pos</code> and <code>Target</code> primitives. The repo's <code>candle/</code> package proves it from outside.</p>
        </div>
        <div class="rp-rule-note">
          <strong>designed never to panic</strong>
          <p>Bad numbers, empty series and narrow viewports never throw — redplot skips invalid values and lists every issue in <code>scene.warnings</code>.</p>
        </div>
      </div>
    </div>
  </section>

  <section id="docs" class="rp-section rp-content-section">
    <h2 class="rp-eyebrow">documentation</h2>
    <div class="rp-doc-list">
      <a v-for="doc in documents" :key="doc.name" :href="doc.href">
        <span>{{ doc.name }}</span>
        <p>{{ doc.body }}</p>
      </a>
      <div class="rp-doc-note">Every chart page includes interactive light and dark previews, compiled Blood code, option defaults and independent maths checks.</div>
    </div>
  </section>

  <section class="rp-section rp-cta-section">
    <div class="rp-cta">
      <h2>Plot your own records, without the boilerplate.</h2>
      <code><span>tag: </span>"v{{ version }}" · <span>toolchain: </span>"{{ toolchain }}"</code>
      <div class="rp-actions">
        <a class="rp-button rp-button-primary" :href="withBase('/get-started')">Get started</a>
        <a class="rp-button rp-button-secondary" :href="withBase('/guides/choosing-a-chart')">Which chart?</a>
      </div>
    </div>
  </section>

</div>

<script setup>
import { withBase } from 'vitepress'
import { computed, nextTick, onMounted, onUnmounted, ref, useTemplateRef, watch } from 'vue'
import corePackageRaw from '../core/package.blood?raw'
import workspaceRaw from '../workspace.blood?raw'

const version = corePackageRaw.match(/version:\s*"([^"]+)"/)?.[1] ?? '1.0.0'
const toolchain = workspaceRaw.match(/toolchain:\s*"([^"]+)"/)?.[1] ?? '0.0.27'

const galleryAssets = import.meta.glob('../gallery/*.{svg,html}', { query: '?url', import: 'default', eager: true })
const asset = (name) => {
  const url = galleryAssets[`../gallery/${name}`]
  if (!url) throw new Error(`gallery/${name} does not exist`)
  return url
}

const showcaseCharts = [
  {
    id: 'bar-stacked',
    label: 'stacked',
    neon: asset('neon-bar.svg'),
    darkSvg: asset('bar-stacked-dark.svg'),
    lightSvg: asset('bar-stacked.svg'),
    darkHtml: asset('bar-stacked-dark.html'),
    lightHtml: asset('bar-stacked.html'),
    alt: 'Monthly revenue stacked by shop, with a line for the plan',
    href: withBase('/charts/bar#stacked'),
  },
  {
    id: 'line',
    label: 'line',
    neon: asset('neon-line.svg'),
    darkSvg: asset('line-dark.svg'),
    lightSvg: asset('line.svg'),
    darkHtml: asset('line-dark.html'),
    lightHtml: asset('line.html'),
    alt: 'Two lines showing visitors and members per day',
    href: withBase('/charts/line'),
  },
  {
    id: 'donut',
    label: 'donut',
    neon: asset('neon-pie.svg'),
    darkSvg: asset('donut-dark.svg'),
    lightSvg: asset('donut.svg'),
    darkHtml: asset('donut-dark.html'),
    lightHtml: asset('donut.html'),
    alt: 'Monthly costs as a donut chart with total in the centre',
    href: withBase('/charts/pie'),
  },
  {
    id: 'range-band',
    label: 'range band',
    neon: asset('neon-range-band.svg'),
    darkSvg: asset('range-band-dark.svg'),
    lightSvg: asset('range-band.svg'),
    darkHtml: asset('range-band-dark.html'),
    lightHtml: asset('range-band.html'),
    alt: 'Forecast line with a shaded uncertainty band over ten months',
    href: withBase('/charts/range-band'),
  },
  {
    id: 'heatmap',
    label: 'heatmap',
    neon: asset('neon-heatmap.svg'),
    darkSvg: asset('heatmap-dark.svg'),
    lightSvg: asset('heatmap.svg'),
    darkHtml: asset('heatmap-dark.html'),
    lightHtml: asset('heatmap.html'),
    alt: 'Heatmap of orders by day of the week and time of day',
    href: withBase('/charts/heatmap'),
  },
  {
    id: 'bubble',
    label: 'bubble',
    neon: asset('neon-bubble.svg'),
    darkSvg: asset('bubble-dark.svg'),
    lightSvg: asset('bubble.svg'),
    darkHtml: asset('bubble-dark.html'),
    lightHtml: asset('bubble.html'),
    alt: 'Bubble chart of income against life expectancy sized by population',
    href: withBase('/charts/bubble'),
  },
]

const looks = ['light', 'dark', 'neon']
const selectedChart = ref('bar-stacked')
const look = ref('light')
const activeChart = computed(() => showcaseCharts.find((c) => c.id === selectedChart.value) ?? showcaseCharts[0])

const stageBox = useTemplateRef('stageBox')
const interactiveHtml = ref('')
let abort

async function loadInteractive() {
  abort?.abort()
  interactiveHtml.value = ''
  if (look.value === 'neon') return
  const current = activeChart.value
  const url = look.value === 'dark' ? current.darkHtml : current.lightHtml
  const { signal } = (abort = new AbortController())
  try {
    const [, text] = await Promise.all([
      import('../gallery/redplot.js'),
      fetch(url, { signal }).then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`)
        return r.text()
      }),
    ])
    if (signal.aborted || !text.includes('<script ')) return
    interactiveHtml.value = text
    await nextTick()
    const el = stageBox.value?.querySelector('redplot-chart')
    if (el) el.setAttribute('aria-label', `${current.alt}. Arrow keys read the values.`)
  } catch {
    // Fall back silently to static SVG image.
  }
}

onMounted(() => {
  watch([selectedChart, look], () => { loadInteractive() }, { immediate: true })
})
onUnmounted(() => { abort?.abort() })

const tab = ref(0)
const tabButtons = useTemplateRef('tabButtons')
const installTabs = ['package.blood', 'svg', 'web html', 'live ui']

function onTabKey(event) {
  const last = installTabs.length - 1
  let next
  if (event.key === 'ArrowRight') next = tab.value === last ? 0 : tab.value + 1
  else if (event.key === 'ArrowLeft') next = tab.value === 0 ? last : tab.value - 1
  else if (event.key === 'Home') next = 0
  else if (event.key === 'End') next = last
  else return
  event.preventDefault()
  tab.value = next
  tabButtons.value?.[next]?.focus()
}

const capabilities = [
  { name: '0 core deps', detail: 'caps: []' },
  { name: '15 chart pages', detail: 'bars to box plots' },
  { name: '3 outputs', detail: 'SVG · HTML · Blood UI' },
  { name: '3 built-in styles', detail: 'light · dark · neon' },
]

const features = [
  { title: 'zero core dependencies', body: '<span>core</span> declares <span>caps: []</span> with no external packages — no files, clock, network or stdio.' },
  { title: 'your own records', body: 'Pass closures for x and y directly over your structs. No intermediate dataframe or table builder.' },
  { title: 'layers share one chart', body: 'Stack bars, lines, areas, dots, error bars and reference bands on the same axes.' },
  { title: 'never fails on bad data', body: 'NaNs, infinities and missing values are skipped cleanly and collected in <span>scene.warnings</span>.' },
  { title: 'default or crt neon', body: 'Pick <span>light()</span>, <span>dark()</span>, <span>neon()</span>, adaptive SVGs or tune colours, glow and scanlines in JSON.' },
  { title: 'accessible by default', body: 'Distinct dashes and markers, colour-blind-safe heatmap scales, ARIA descriptions and arrow keys.' },
]

const chartCards = [
  { id: 'bar', title: 'bar & waterfall', href: withBase('/charts/bar'), body: 'Vertical, horizontal, grouped, stacked, 100% share, range and waterfall bars with optional on-bar value labels.' },
  { id: 'line', title: 'line & step', href: withBase('/charts/line'), body: 'Linear or stepped paths across numbers, categories or dates with distinct dashes and clean missing-value gaps.' },
  { id: 'area', title: 'area', href: withBase('/charts/area'), body: 'Plain areas that fade to zero, plus stacked and 100% share areas with optional step edges.' },
  { id: 'range-band', title: 'range band', href: withBase('/charts/range-band'), body: 'Shaded envelopes between two y values, standalone or paired under one legend entry with a forecast line.' },
  { id: 'scatter', title: 'scatter & bubble', href: withBase('/charts/scatter'), body: 'Distinct point markers for two variables, or area-scaled circles with an automatic size legend for a third.' },
  { id: 'heatmap', title: 'heatmap', href: withBase('/charts/heatmap'), body: 'Named grid cells with one-way and two-way colour-blind-safe scales, cell values and a colour strip.' },
  { id: 'pie', title: 'pie & donut', href: withBase('/charts/pie'), body: 'Proportional slices with smart thin-slice gaps, optional centre hole with total and legend shares.' },
  { id: 'histogram', title: 'histogram', href: withBase('/charts/histogram'), body: 'Automatic or fixed-width bins over continuous data, tracking every contributing row in each hover target.' },
  { id: 'box-plot', title: 'box plot', href: withBase('/charts/box-plot'), body: 'Quartiles, median, Tukey whiskers and outliers — grouped with by or laid out horizontally.' },
]

const extras = [
  { name: 'combined layers', href: withBase('/charts/combined'), body: 'mix layers and split one table with by' },
  { name: 'error bars', href: withBase('/charts/error-bars'), body: 'low/high intervals on bars, lines, areas and dots' },
  { name: 'sparklines', href: withBase('/guides/sparklines'), body: 'compact charts sized for tables and dashboards' },
  { name: 'custom layers', href: withBase('/guides/custom-layers'), body: 'build your own marks — proven by candle/' },
]

const outputs = [
  {
    call: 'Chart.svg(...)',
    title: 'Static & adaptive SVG',
    body: 'Pure text output with zero system capabilities. Pass dark: .Some(...) for one SVG that follows the reader’s light or dark setting.',
  },
  {
    call: 'Chart.html(...)',
    title: 'Interactive web HTML',
    body: 'Self-contained <redplot-chart> markup with precomputed hit tables and a tiny redplot.script() helper for pointer, touch and arrow keys.',
  },
  {
    call: 'redplot.ui.show(...)',
    title: 'Live Blood UI window',
    body: 'Lay out once with prepare, then hover, fade other series with highlight: true, click back to original rows and update live.',
  },
]

const documents = [
  { name: 'get-started', href: withBase('/get-started'), body: 'Install redplot, write your first SVG chart and open a live Blood UI window.' },
  { name: 'charts/', href: withBase('/charts/'), body: 'All chart types with interactive light/dark previews, compiled examples and layout rules.' },
  { name: 'guides/themes', href: withBase('/guides/themes'), body: 'Light, dark, neon, glow and scanline controls, adaptive SVGs and JSON theme files.' },
  { name: 'guides/publishing-svg', href: withBase('/guides/publishing-svg'), body: 'Responsive SVGs, interactive HTML fragments, redplot.script() and file sizes.' },
  { name: 'guides/axes', href: withBase('/guides/axes'), body: 'Number, category, time and log scales, strftime date patterns and custom number marks.' },
  { name: 'guides/tooltips-and-clicks', href: withBase('/guides/tooltips-and-clicks'), body: 'Hover events, series highlighting, mapping clicks back to rows and live updates.' },
  { name: 'guides/custom-layers', href: withBase('/guides/custom-layers'), body: 'Public Mark, Pos and Target primitives, custom renderers and the candlestick package.' },
  { name: 'api/redplot & redplot-ui', href: withBase('/api/redplot'), body: 'Complete public API reference checked directly against core/ and ui/ on every build.' },
  { name: 'performance & known-limits', href: withBase('/performance'), body: 'Benchmarks for 10,000-point charts, HTML export sizes and every documented limit.' },
]
</script>

<style>
.rp-landing-page {
  --vp-nav-height: 56px;
  --vp-nav-bg-color: rgba(11, 7, 16, 0.84);
  --vp-c-bg: #0b0710;
  --vp-c-bg-alt: #120c18;
  --vp-c-bg-elv: #160f1d;
  --vp-c-bg-soft: #160f1d;
  --vp-c-text-1: #f4ede1;
  --vp-c-text-2: #a8947a;
  --vp-c-text-3: #7d6d5f;
  --vp-c-divider: rgba(255, 238, 201, 0.10);
  --vp-c-gutter: rgba(255, 238, 201, 0.10);
  --vp-c-border: rgba(255, 238, 201, 0.14);
  --vp-c-brand-1: #ffae0c;
  --vp-c-brand-2: #ffbe3b;
  --vp-c-brand-3: #e09600;
  --vp-c-brand-soft: rgba(255, 174, 12, 0.14);
}

.rp-landing-page .VPNavBarAppearance,
.rp-landing-page .VPNavScreenAppearance {
  display: none;
}

body:has(.rp-landing-page) {
  overflow-x: clip;
  background-color: #0b0710;
}

.rp-landing-page .VPNav {
  position: fixed !important;
  top: 0;
  left: 0;
  width: 100%;
}

.rp-landing-page .VPContent {
  padding-top: var(--vp-nav-height) !important;
}

.rp-landing-page .VPNavBar {
  border-bottom: 1px solid var(--vp-c-divider);
  background-color: var(--vp-nav-bg-color);
  backdrop-filter: blur(10px);
}

.rp-landing-page .VPNavBar .divider,
.rp-landing-page .VPNavBarSocialLinks::before {
  display: none;
}

.rp-landing-page .VPNavBar .wrapper {
  padding: 0 20px;
}

.rp-landing-page .VPNavBar .container,
.rp-landing-page .VPFooter .container {
  max-width: 1240px;
}

.rp-landing-page .VPNavBar .social-links {
  border-left: 0;
}

.rp-landing-page .VPNavBarTitle .title {
  font-family: "IBM Plex Mono", var(--vp-font-family-mono);
  font-size: 14.5px;
  font-weight: 600;
  color: #ffeec9;
}

.rp-landing-page .VPNavBarTitle .logo {
  height: 20px;
  margin-right: 9px;
}

.rp-landing-page .VPNavBarMenu {
  height: var(--vp-nav-height);
}

.rp-landing-page .VPNavBarMenuLink {
  padding: 0 18px;
  border-right: 1px solid var(--vp-c-divider);
  font-family: "IBM Plex Mono", var(--vp-font-family-mono);
  font-size: 12.5px;
  font-weight: 400;
  text-transform: lowercase;
  transition: color 0.15s, background-color 0.15s;
}

.rp-landing-page .VPNavBarMenuLink:hover,
.rp-landing-page .VPNavBarMenuLink.active {
  background: rgba(255, 238, 201, 0.04);
}

.rp-landing-page .VPNavBarSocialLinks {
  padding-left: 16px;
  margin-left: 4px;
  border-left: 1px solid var(--vp-c-divider);
}

.rp-landing-page .VPNavBarExtra .menu .group:first-of-type {
  display: none;
}

.rp-landing-page .DocSearch-Button {
  background-color: rgba(255, 238, 201, 0.04);
  border: 1px solid var(--vp-c-divider);
}

.rp-landing-page .DocSearch-Button:hover {
  border-color: rgba(255, 174, 12, 0.45);
}

.rp-landing-page .VPFooter {
  border-top: 1px solid var(--vp-c-divider);
  background: #0b0710;
}

.rp-landing-page .VPFooter .container {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  text-align: left;
}

.rp-landing-page .VPFooter .message,
.rp-landing-page .VPFooter .copyright {
  font-family: "IBM Plex Mono", var(--vp-font-family-mono);
  font-size: 12.5px;
  line-height: normal;
  color: #7d6d5f;
}

.rp-landing-page .VPHome {
  margin-bottom: 0 !important;
  padding-bottom: 64px;
}

.rp-landing {
  --page-bg: #0b0710;
  --page-surface: rgba(255, 238, 201, 0.018);
  --page-fg: #f4ede1;
  --page-phosphor: #ffeec9;
  --page-accent: #ffae0c;
  --page-accent-hover: #ffc23d;
  --page-pink: #ff1770;
  --page-cyan: #5ccfe6;
  --page-muted: #a8947a;
  --page-copy: #9a8976;
  --page-dim: #7d6d5f;
  --page-line: rgba(255, 238, 201, 0.10);
  width: 100vw;
  min-height: 100vh;
  margin-left: calc(50% - 50vw);
  background-color: var(--page-bg);
  background-image:
    radial-gradient(ellipse 70% 42% at 22% 0%, rgba(255, 174, 12, 0.055), transparent 62%),
    radial-gradient(rgba(255, 238, 201, 0.045) 1px, transparent 1px);
  background-size: 100% 100%, 26px 26px;
  color: var(--page-fg);
  font-family: "IBM Plex Mono", var(--vp-font-family-mono);
  -webkit-font-smoothing: antialiased;
}

.rp-landing *,
.rp-landing *::before,
.rp-landing *::after {
  box-sizing: border-box;
}

.rp-landing a {
  color: var(--page-fg);
  text-decoration: none;
}

.rp-landing a:hover {
  color: var(--page-accent);
}

.rp-landing ::selection {
  background: var(--page-accent);
  color: var(--page-bg);
}

.rp-section {
  max-width: 1240px;
  margin: 0 auto;
  padding-inline: 20px;
}

.rp-hero {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 22px;
  padding-top: 72px;
  padding-bottom: 44px;
}

.rp-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 5px 11px;
  border: 1px solid rgba(255, 174, 12, 0.34);
  background: rgba(255, 174, 12, 0.045);
  color: var(--page-accent);
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}

.rp-badge-dot {
  display: block;
  width: 6px;
  height: 6px;
  background: var(--page-accent);
  box-shadow: 0 0 8px rgba(255, 174, 12, 0.65);
}

.rp-hero h1,
.rp-cta h2 {
  padding: 0;
  border: 0;
  margin: 0;
  font-family: "IBM Plex Sans", sans-serif;
  font-weight: 600;
  color: var(--page-phosphor);
  text-wrap: balance;
}

.rp-hero h1 {
  max-width: 18ch;
  font-size: clamp(36px, 6vw, 64px);
  line-height: 0.99;
  letter-spacing: -0.045em;
}

.rp-hero h1 span {
  color: var(--page-accent);
  text-shadow: 0 0 24px rgba(255, 174, 12, 0.26);
}

.rp-accent {
  color: var(--page-accent);
}

.rp-lead {
  max-width: 54ch;
  margin: 0;
  color: var(--page-muted);
  font-family: "IBM Plex Sans", sans-serif;
  font-size: clamp(15.5px, 2.2vw, 18px);
  line-height: 1.62;
  text-wrap: pretty;
}

.rp-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 2px;
  font-family: "IBM Plex Sans", sans-serif;
}

.rp-landing .rp-button {
  padding: 12px 22px;
  font-size: 15px;
  font-weight: 600;
  transition: background-color 0.15s, border-color 0.15s, box-shadow 0.15s;
}

.rp-landing .rp-button-primary {
  background: var(--page-accent);
  color: var(--page-bg);
  box-shadow: 0 0 20px rgba(255, 174, 12, 0.18);
}

.rp-landing .rp-button-primary:hover {
  background: var(--page-accent-hover);
  color: var(--page-bg);
  box-shadow: 0 0 26px rgba(255, 174, 12, 0.28);
}

.rp-landing .rp-button-secondary {
  border: 1px solid rgba(255, 238, 201, 0.18);
  color: var(--page-phosphor);
  font-weight: 500;
}

.rp-landing .rp-button-secondary:hover {
  border-color: var(--page-accent);
  color: var(--page-phosphor);
}

.rp-capabilities {
  display: flex;
  width: 100%;
  flex-wrap: wrap;
  gap: 12px 26px;
  margin-top: 10px;
  color: var(--page-dim);
  font-size: 12.5px;
}

.rp-capabilities > span {
  display: flex;
  align-items: center;
  gap: 9px;
}

.rp-capabilities i {
  display: block;
  width: 5px;
  height: 5px;
  background: var(--page-accent);
  box-shadow: 0 0 6px rgba(255, 174, 12, 0.5);
}

.rp-capabilities strong {
  color: #cbbba6;
  font-weight: 500;
}

.rp-section-links {
  display: flex;
  flex-wrap: wrap;
  border: 1px solid var(--page-line);
  margin-top: 4px;
}

.rp-section-links a {
  padding: 8px 13px;
  border-inline-end: 1px solid var(--page-line);
  color: var(--page-muted);
  font-size: 12px;
  transition: background-color 0.15s, color 0.15s;
}

.rp-section-links a:hover {
  background: rgba(255, 174, 12, 0.06);
  color: var(--page-accent);
}

.rp-section-links a:last-child {
  border-inline-end: 0;
}

.rp-frame,
.rp-grid,
.rp-doc-list {
  border: 1px solid var(--page-line);
}

.rp-frame {
  background: var(--page-surface);
}

.rp-stage-frame {
  box-shadow: inset 0 1px 0 rgba(255, 174, 12, 0.12);
}

.rp-frame-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px 16px;
  padding: 12px 16px;
  border-bottom: 1px solid var(--page-line);
  color: var(--page-dim);
  font-size: 11.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
}

.rp-stage-title {
  display: flex;
  align-items: center;
  gap: 9px;
}

.rp-status-dot {
  display: block;
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--page-accent);
  box-shadow: 0 0 8px rgba(255, 174, 12, 0.7);
}

.rp-status-dot.is-dark {
  background: #8f61f0;
  box-shadow: 0 0 8px rgba(143, 97, 240, 0.65);
}

.rp-status-dot.is-light {
  background: #f4ede1;
  box-shadow: 0 0 6px rgba(244, 237, 225, 0.45);
}

.rp-frame-toggles {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 16px;
}

.rp-toggle-group {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
}

.rp-toggle-group button,
.rp-tabs button {
  border: 0;
  background: transparent;
  color: var(--page-muted);
  font-family: "IBM Plex Mono", var(--vp-font-family-mono);
  cursor: pointer;
}

.rp-toggle-group button {
  padding: 5px 10px;
  border: 1px solid rgba(255, 238, 201, 0.13);
  color: var(--page-muted);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  transition: border-color 0.15s, background-color 0.15s, color 0.15s;
}

.rp-toggle-group button:hover {
  border-color: rgba(255, 174, 12, 0.45);
  color: var(--page-phosphor);
}

.rp-toggle-group button.active {
  border-color: var(--page-accent);
  background: var(--page-accent);
  color: var(--page-bg);
  font-weight: 600;
}

.rp-toggle-look button.active {
  border-color: rgba(255, 23, 112, 0.85);
  background: rgba(255, 23, 112, 0.18);
  color: #ffd3e4;
}

.rp-stage {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  padding: clamp(20px, 3.8vw, 42px) clamp(14px, 3vw, 32px) clamp(18px, 3vw, 30px);
  background:
    radial-gradient(ellipse 68% 58% at 50% 112%, rgba(255, 174, 12, 0.095), rgba(255, 23, 112, 0.04) 44%, transparent 72%);
  overflow: hidden;
}

/* Faint CRT raster texture confined strictly to the showcase surround. */
.rp-stage.is-neon::before {
  content: "";
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(
    to bottom,
    transparent 0,
    transparent 2px,
    rgba(0, 0, 0, 0.22) 2px,
    rgba(0, 0, 0, 0.22) 3px
  );
  opacity: 0.35;
  pointer-events: none;
}

.rp-screen {
  position: relative;
  z-index: 1;
  width: 100%;
  max-width: 760px;
  border-radius: 9px;
  overflow: hidden;
  border: 1px solid rgba(255, 174, 12, 0.24);
  background: #0b0710;
  box-shadow:
    0 14px 40px rgba(0, 0, 0, 0.55),
    0 0 36px rgba(255, 174, 12, 0.07),
    inset 0 1px 0 rgba(255, 238, 201, 0.08);
  transition: border-color 0.2s, box-shadow 0.2s, background-color 0.2s;
}

.rp-screen.is-dark {
  border-color: rgba(255, 238, 201, 0.14);
  background: #22201f;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.5);
}

.rp-screen.is-light {
  border-color: rgba(255, 238, 201, 0.22);
  background: #ffffff;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
}

.rp-screen-viewport {
  width: 100%;
  overflow-x: auto;
}

.rp-screen-viewport:focus-visible,
.rp-screen-viewport:has(:focus-visible) {
  outline: 2px solid var(--page-accent);
  outline-offset: -2px;
}

.rp-chart-img,
.rp-chart-live redplot-chart,
.rp-chart-live svg {
  display: block;
  width: 100%;
  min-width: 520px;
  height: auto;
}

.rp-chart-live redplot-chart:focus {
  outline: none;
}

.rp-chart-live svg {
  user-select: none;
  -webkit-user-select: none;
}

.rp-stage-caption {
  position: relative;
  z-index: 1;
  max-width: 72ch;
  margin: 0;
  color: var(--page-dim);
  font-size: 12px;
  line-height: 1.65;
  text-align: center;
}

.rp-stage-caption code {
  color: var(--page-muted);
  font-family: inherit;
}

.rp-stage-caption a {
  color: var(--page-accent);
  font-weight: 500;
}

.rp-inline-switch {
  padding: 0 2px;
  border: 0;
  border-bottom: 1px dashed rgba(255, 174, 12, 0.55);
  background: transparent;
  color: var(--page-accent);
  font: inherit;
  cursor: pointer;
}

.rp-inline-switch:hover {
  color: var(--page-accent-hover);
  border-bottom-style: solid;
}

.rp-grid {
  display: grid;
}

.rp-feature-grid {
  grid-template-columns: repeat(3, 1fr);
  border-top: 0;
}

.rp-feature {
  display: flex;
  flex-direction: column;
  gap: 9px;
  padding: 26px 22px 30px;
  border-right: 1px solid var(--page-line);
  border-bottom: 1px solid var(--page-line);
}

.rp-feature:nth-child(3n),
.rp-chart-card:nth-child(3n) {
  border-right: 0;
}

.rp-feature:nth-last-child(-n + 3),
.rp-chart-card:nth-last-child(-n + 3) {
  border-bottom: 0;
}

.rp-feature > div:last-child,
.rp-chart-card > div:nth-child(2),
.rp-write-notes p,
.rp-section-heading p,
.rp-doc-list p,
.rp-pipe-body {
  margin: 0;
  color: var(--page-copy);
  font-family: "IBM Plex Sans", sans-serif;
  font-size: 14.5px;
  line-height: 1.58;
  text-wrap: pretty;
}

.rp-feature span,
.rp-write-notes code,
.rp-section-heading code {
  color: #e4d8c3;
  font-family: "IBM Plex Mono", var(--vp-font-family-mono);
  font-size: 0.9em;
}

.rp-content-section,
.rp-cta-section {
  padding-top: 60px;
}

.rp-eyebrow {
  padding: 0;
  border: 0;
  margin: 0 0 24px;
  font-family: inherit;
  font-weight: 400;
  line-height: inherit;
  color: var(--page-dim);
  font-size: 11.5px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
}

.rp-tabs {
  display: flex;
  flex-wrap: wrap;
  border-bottom: 1px solid var(--page-line);
}

.rp-tabs button {
  padding: 13px 20px;
  border-right: 1px solid var(--page-line);
  border-bottom: 1px solid transparent;
  margin-bottom: -1px;
  font-size: 12.5px;
  transition: color 0.15s, background-color 0.15s;
}

.rp-tabs button:hover {
  color: var(--page-phosphor);
}

.rp-tabs button.active {
  border-bottom-color: var(--page-accent);
  background: rgba(255, 174, 12, 0.09);
  color: var(--page-accent);
}

.rp-code-pane,
.rp-write-code {
  overflow-x: auto;
}

.rp-code-pane {
  padding: clamp(18px, 3vw, 30px);
}

.rp-landing pre {
  margin: 0;
  background: transparent;
  color: #dfd3bf;
  font-family: "IBM Plex Mono", var(--vp-font-family-mono);
  font-size: 13.5px;
  line-height: 1.85;
}

.rp-landing pre span {
  display: block;
}

.rp-landing pre b,
.rp-cta code span {
  color: var(--page-accent);
  font-weight: inherit;
}

.rp-landing pre em {
  color: var(--page-cyan);
  font-style: normal;
}

.rp-landing pre mark {
  background: transparent;
  color: #ff6ba5;
}

.rp-code-comment {
  color: var(--page-dim);
}

.rp-section-heading {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 24px;
}

.rp-section-heading .rp-eyebrow {
  margin-bottom: 0;
}

.rp-section-heading p {
  font-size: 14px;
}

.rp-chart-grid {
  grid-template-columns: repeat(3, 1fr);
}

.rp-chart-card {
  display: flex;
  min-height: 174px;
  flex-direction: column;
  gap: 10px;
  padding: 24px 22px 26px;
  border-right: 1px solid var(--page-line);
  border-bottom: 1px solid var(--page-line);
  background: rgba(255, 238, 201, 0.012);
  transition: background-color 0.15s;
}

.rp-chart-card:hover {
  background: rgba(255, 174, 12, 0.055);
}

.rp-chart-card small {
  padding-top: 8px;
  margin-top: auto;
  color: var(--page-dim);
  font-size: 11.5px;
  transition: color 0.15s;
}

.rp-chart-card:hover small {
  color: var(--page-accent);
}

.rp-extra-grid {
  grid-template-columns: repeat(4, 1fr);
  border-top: 0;
}

.rp-extra-cell {
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding: 20px 22px;
  border-right: 1px solid var(--page-line);
  font-size: 12.5px;
  transition: background-color 0.15s;
}

.rp-extra-cell:hover {
  background: rgba(255, 174, 12, 0.045);
}

.rp-extra-cell:last-child {
  border-right: 0;
}

.rp-extra-cell small {
  color: var(--page-dim);
  font-size: 12px;
  line-height: 1.5;
}

.rp-pipeline-grid {
  grid-template-columns: repeat(3, 1fr);
}

.rp-pipe-step {
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 28px 24px 32px;
  border-right: 1px solid var(--page-line);
  background: rgba(255, 238, 201, 0.014);
  transition: background-color 0.15s;
}

.rp-pipe-step:last-child {
  border-right: 0;
}

.rp-pipe-step:hover {
  background: rgba(255, 174, 12, 0.05);
}

.rp-pipe-cmd {
  font-size: 12.5px;
  color: var(--page-accent);
}

.rp-pipe-title {
  font-family: "IBM Plex Sans", sans-serif;
  font-size: 19px;
  font-weight: 600;
  letter-spacing: -0.02em;
  color: var(--page-phosphor);
}

.rp-write-grid {
  grid-template-columns: repeat(2, 1fr);
}

.rp-write-code {
  padding: clamp(18px, 3vw, 30px);
  border-right: 1px solid var(--page-line);
}

.rp-write-code pre {
  font-size: 13px;
}

.rp-write-notes {
  display: flex;
  flex-direction: column;
}

.rp-write-notes > div {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 8px;
  padding: 22px 24px;
  border-bottom: 1px solid var(--page-line);
}

.rp-write-notes > div:last-child {
  border-bottom: 0;
}

.rp-write-notes strong {
  color: var(--page-accent);
  font-size: 12.5px;
  font-weight: 500;
}

.rp-write-notes .rp-rule-note {
  background: rgba(255, 174, 12, 0.045);
}

.rp-doc-list > a {
  display: grid;
  grid-template-columns: minmax(170px, 250px) 1fr;
  align-items: baseline;
  gap: 14px 24px;
  padding: 18px 22px;
  border-bottom: 1px solid var(--page-line);
  transition: background-color 0.15s;
}

.rp-doc-list > a:hover {
  background: rgba(255, 238, 201, 0.03);
}

.rp-doc-list > a > span {
  color: var(--page-accent);
  font-size: 13px;
}

.rp-doc-note {
  padding: 18px 22px;
  color: var(--page-dim);
  font-size: 12px;
  line-height: 1.7;
}

.rp-cta {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  padding: clamp(42px, 7vw, 72px) 24px;
  border: 1px solid var(--page-line);
  background:
    radial-gradient(ellipse 65% 75% at 50% 125%, rgba(255, 174, 12, 0.13), rgba(255, 23, 112, 0.05) 42%, transparent 68%);
  text-align: center;
}

.rp-cta h2 {
  max-width: 22ch;
  font-size: clamp(24px, 4.4vw, 40px);
  line-height: 1.14;
  letter-spacing: -0.035em;
}

.rp-cta code {
  padding: 13px 20px;
  border: 1px solid rgba(255, 238, 201, 0.16);
  background: rgba(0, 0, 0, 0.42);
  color: #dfd3bf;
  font-family: "IBM Plex Mono", var(--vp-font-family-mono);
  font-size: 13.5px;
}

@media (max-width: 900px) {
  .rp-feature-grid,
  .rp-chart-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .rp-feature:nth-child(3n),
  .rp-chart-card:nth-child(3n) {
    border-right: 1px solid var(--page-line);
  }

  .rp-feature:nth-child(2n),
  .rp-chart-card:nth-child(2n) {
    border-right: 0;
  }

  .rp-feature:nth-last-child(-n + 3),
  .rp-chart-card:nth-last-child(-n + 3) {
    border-bottom: 1px solid var(--page-line);
  }

  .rp-feature:nth-last-child(-n + 2),
  .rp-chart-card:last-child {
    border-bottom: 0;
  }

  .rp-extra-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .rp-extra-cell:nth-child(2) {
    border-right: 0;
  }

  .rp-extra-cell:nth-child(-n + 2) {
    border-bottom: 1px solid var(--page-line);
  }
}

@media (max-width: 700px) {
  .rp-hero {
    padding-top: 52px;
  }

  .rp-feature-grid,
  .rp-chart-grid,
  .rp-pipeline-grid,
  .rp-write-grid {
    grid-template-columns: 1fr;
  }

  .rp-feature,
  .rp-feature:nth-child(2n),
  .rp-feature:nth-child(3n),
  .rp-chart-card,
  .rp-chart-card:nth-child(2n),
  .rp-chart-card:nth-child(3n),
  .rp-pipe-step,
  .rp-write-code {
    border-right: 0;
    border-bottom: 1px solid var(--page-line);
  }

  .rp-feature:last-child,
  .rp-chart-card:last-child,
  .rp-pipe-step:last-child {
    border-bottom: 0;
  }

  .rp-section-heading {
    align-items: flex-start;
    flex-direction: column;
  }

  .rp-doc-list > a {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .rp-section {
    padding-inline: 14px;
  }

  .rp-badge {
    font-size: 10px;
    letter-spacing: 0.08em;
  }

  .rp-section-links {
    display: grid;
    width: 100%;
    grid-template-columns: repeat(2, 1fr);
  }

  .rp-section-links a:nth-child(2n) {
    border-inline-end: 0;
  }

  .rp-section-links a:nth-child(-n + 2) {
    border-bottom: 1px solid var(--page-line);
  }

  .rp-frame-heading {
    align-items: flex-start;
    flex-direction: column;
  }

  .rp-tabs {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
  }

  .rp-tabs button {
    flex: 1;
  }

  .rp-extra-grid {
    grid-template-columns: 1fr;
  }

  .rp-extra-cell,
  .rp-extra-cell:nth-child(2) {
    border-right: 0;
    border-bottom: 1px solid var(--page-line);
  }

  .rp-extra-cell:last-child {
    border-bottom: 0;
  }

  .rp-cta code {
    max-width: 100%;
    overflow-x: auto;
  }
}
</style>
