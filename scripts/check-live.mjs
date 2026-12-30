// Runs gallery/redplot.js in plain Node and compares its pointer, key and shape answers with demo/src/hover.blood.
// Not compared here: start() DOM/CTM wiring (no DOM in Node), pointer spots at half-step boundaries, and values never hit by the 400 probes or 60-step walk.
import { readdirSync, readFileSync } from 'node:fs'
import vm from 'node:vm'
import { gzipSync } from 'node:zlib'

const here = (path) => new URL(path, import.meta.url)
const MAX_GZIP_BYTES = 10_000

let wrong = 0
const mismatch = (text) => { if (wrong++ < 10) console.error(`check-live: ${text}`) }

const script = readFileSync(here('../gallery/redplot.js'), 'utf8')
const loadClass = (document) => {
  let Chart
  vm.runInNewContext(script, {
    HTMLElement: class {},
    customElements: { get() {}, define(_, c) { Chart = c } },
    document,
  })
  return Chart
}

// Verify connectedCallback waits for DOMContentLoaded on a half-loaded page.
{
  const listeners = []
  const doc = { readyState: 'loading', addEventListener(type, fn) { if (type === 'DOMContentLoaded') listeners.push(fn) } }
  const LoadingChart = loadClass(doc)
  const make = (connected) => {
    const el = new LoadingChart()
    el.isConnected = connected
    el.started = 0
    el.start = () => { el.started++ }
    return el
  }
  const connected = make(true), detached = make(false)
  connected.connectedCallback()
  detached.connectedCallback()
  if (connected.started !== 0) mismatch('connectedCallback called start() while document.readyState was loading')
  if (listeners.length < 2) mismatch('connectedCallback did not wait for DOMContentLoaded while loading')
  doc.readyState = 'interactive'
  for (const fn of listeners) fn()
  if (connected.started !== 1) mismatch('connectedCallback did not call start() after DOMContentLoaded')
  if (detached.started !== 0) mismatch('connectedCallback called start() on a disconnected element')
  const ready = make(true)
  ready.connectedCallback()
  if (ready.started !== 1) mismatch('connectedCallback did not call start() when document was already ready')
}

const Chart = loadClass({ readyState: 'complete' })
const el = new Chart()

const fmt = (n) => String((n < 0 ? -1 : 1) * Math.round(Math.abs(n) * 100) / 100 + 0)

function parseDarkRules(html) {
  const rules = new Map()
  for (const [, block] of html.matchAll(/@media \(prefers-color-scheme:dark\)\{([^}]*(?:\}[^}]*)*?)\}\}/g)) {
    for (const [, cls, prop, val] of (block + '}').matchAll(/\.([\w-]+)\{([\w-]+):([^}]+)\}/g)) rules.set(cls, [prop, val])
  }
  return rules
}

function applyCss(svg, darkRules, isDark) {
  let classes = []
  svg = svg.replace(/ class="([^"]*)"/, (_, c) => { classes = c.split(' '); return '' })
  if (isDark) {
    for (const c of classes) {
      const rule = darkRules.get(c)
      if (rule) svg = svg.replace(new RegExp(`\\b${rule[0]}="[^"]*"`), `${rule[0]}="${rule[1]}"`)
    }
  }
  return svg
}

function shift(svg, dx, dy) {
  if (dx) svg = svg.replace(/ x="(-?[\d.]+)"/, (_, v) => ` x="${fmt(+v + dx)}"`)
  if (dy) svg = svg.replace(/ y="(-?[\d.]+)"/, (_, v) => ` y="${fmt(+v + dy)}"`)
  return svg
}

function flatten(frag, darkRules, isDark) {
  if (!frag) return ''
  let out = ''
  for (const [, dx, dy, body] of frag.matchAll(/<g transform="translate\((-?[\d.]+) (-?[\d.]+)\)">([\s\S]*?)<\/g>/g)) {
    for (const [node] of body.matchAll(/<(?:rect|path)\b[^>]*\/>|<text\b[^>]*>[\s\S]*?<\/text>/g))
      out += applyCss(shift(node, +dx, +dy), darkRules, isDark)
  }
  return out
}

function parseHtml(html) {
  const jsonMatch = /<script type="application\/json">([\s\S]*?)<\/script>/.exec(html)
  const svgMatch = /<svg [\s\S]*?<\/svg>/.exec(html)
  const drawn = svgMatch ? [...svgMatch[0].matchAll(/<(?:rect|path|text) [^\n]*/g)].map((m) => m[0]) : []
  return { data: jsonMatch ? JSON.parse(jsonMatch[1]) : null, drawn, darkRules: parseDarkRules(html) }
}

const raw = readFileSync(here('../build/hover.txt'), 'utf8').trimEnd()
const rows = raw ? raw.split('\n') : []
const extras = new Map()
const checkedGallery = new Set()
const checkedModes = new Set()

let chartKey = '', info = null, current = -1, count = 0

for (const line of rows) {
  const parts = line.split('\t')
  if (parts[0] === 'html') {
    extras.set(parts[1], JSON.parse(parts[2]))
    continue
  }
  const [name, mode, kindOrX, keyOrY, jsonWords, jsonExp] = parts
  const key = `${name}:${mode}`
  if (key !== chartKey) {
    const isExtra = extras.has(name)
    const html = isExtra ? extras.get(name) : readFileSync(here(`../gallery/${name}.html`), 'utf8')
    if (!isExtra) {
      checkedGallery.add(name)
      const gzipped = gzipSync(html).length
      if (gzipped > MAX_GZIP_BYTES) mismatch(`${name}.html is ${gzipped} bytes gzipped (limit ${MAX_GZIP_BYTES})`)
    }
    info = parseHtml(html)
    chartKey = key
    current = -1
    checkedModes.add(key)
  }
  let picked = -1
  if (kindOrX === 'start') picked = info.data ? el.step(info.data, -1, keyOrY) : -1
  else if (kindOrX === 'key') { current = info.data ? el.step(info.data, current, keyOrY) : -1; picked = current }
  else {
    picked = info.data ? el.pick(info.data, +kindOrX, +keyOrY) : -1
    if (info.data && el.pick(info.data, +kindOrX + 0.4 * info.data.every, +keyOrY - 0.4 * info.data.every) !== picked)
      mismatch(`${key} between grid at ${kindOrX} ${keyOrY}: pick did not round to the nearest grid point`)
  }

  const view = info.data && picked >= 0 ? el.view(info.data, picked) : null
  const gotWords = view ? view.words : ''
  const wantWords = JSON.parse(jsonWords)
  if (gotWords !== wantWords) mismatch(`${key} at ${kindOrX} ${keyOrY}: page says "${gotWords}", library "${wantWords}"`)

  if (jsonExp && view) {
    const exp = JSON.parse(jsonExp)
    const isDark = mode === 'dark'
    const gotUnder = flatten(view.under, info.darkRules, isDark)
    const wantUnder = exp.under.replace(/\n/g, '')
    if (gotUnder !== wantUnder) mismatch(`${key}, "${wantWords}": under shapes differ\n  got:  ${gotUnder}\n  want: ${wantUnder}`)

    const gotOver = flatten(view.over, info.darkRules, isDark)
    const wantOver = exp.over.replace(/\n/g, '')
    if (gotOver !== wantOver) mismatch(`${key}, "${wantWords}": over shapes differ\n  got:  ${gotOver}\n  want: ${wantOver}`)

    const seenAt = new Set()
    const gotChanged = view.swaps.map(([at, svg]) => {
      if (!(at >= 0 && at < info.drawn.length) || seenAt.has(at)) mismatch(`${key}, "${wantWords}": invalid or duplicate swap index ${at}`)
      seenAt.add(at)
      return { at, svg: applyCss(svg, info.darkRules, isDark) }
    }).sort((a, b) => a.at - b.at)
    if (JSON.stringify(gotChanged) !== JSON.stringify(exp.changed))
      mismatch(`${key}, "${wantWords}": changed shapes differ\n  got:  ${JSON.stringify(gotChanged).slice(0, 200)}\n  want: ${JSON.stringify(exp.changed).slice(0, 200)}`)
  }
  count++
}

const htmlFiles = readdirSync(here('../gallery')).filter((file) => file.endsWith('.html')).length
if (!checkedGallery.size || checkedGallery.size !== htmlFiles)
  mismatch(`there are answers for ${checkedGallery.size} gallery charts and ${htmlFiles} HTML files`)
for (const req of ['neon-bar:light', 'bar-line-auto:light', 'bar-line-auto:dark', 'line-10k:light'])
  if (!checkedModes.has(req)) mismatch(`missing required check ${req}`)
if (wrong) { console.error(`check-live: ${wrong} of ${count} wrong`); process.exit(1) }
console.log(`check-live: ${count} answers of ${checkedGallery.size} gallery + ${extras.size} extra charts match the library (not compared: start() DOM wiring, half-step boundaries, unvisited values)`)
