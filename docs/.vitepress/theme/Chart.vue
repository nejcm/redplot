<script setup>
import { nextTick, onMounted, onUnmounted, ref, shallowRef, watch } from 'vue'
import { useData } from 'vitepress'
import { changed, parts, pick, step } from './live.js'

const [W, H] = [640, 320]
const props = defineProps({ name: { type: String, required: true }, alt: { type: String, required: true } })
const files = import.meta.glob('../../../gallery/*.{svg,json}', { query: '?url', import: 'default', eager: true })
const file = (name) => {
  const url = files[`../../../gallery/${name}`]
  if (!url) throw new Error(`gallery/${name} does not exist`)
  return url
}
const [light, dark] = [file(`${props.name}.svg`), file(`${props.name}-dark.svg`)]
const [lightTable, darkTable] = [file(`${props.name}.json`), file(`${props.name}-dark.json`)]

const { isDark } = useData()
const box = ref()
const over = ref()
// Safari gives a scroll box no tab stop of its own, and one that does not scroll should not have any.
const scrolls = ref(false)
const live = shallowRef(null)
const picked = ref(-1)
const clicked = ref('')
let abort
const stops = []

async function load() {
  abort?.abort()
  const { signal } = (abort = new AbortController())
  const get = (url, kind) => fetch(url, { signal }).then((r) => {
    if (!r.ok) throw 0
    return r[kind]()
  })
  const darkMode = isDark.value
  const [svg, table] = await Promise.all([
    get(darkMode ? dark : light, 'text'),
    get(darkMode ? darkTable : lightTable, 'json'),
  ])
  if (!signal.aborted && table.picks.length) live.value = { ...parts(svg), table }
}

onMounted(() => {
  const el = box.value
  const size = new ResizeObserver(() => { scrolls.value = el.scrollWidth > el.clientWidth })
  size.observe(el)
  const near = new IntersectionObserver((seen) => {
    if (!seen.some((s) => s.isIntersecting)) return
    near.disconnect()
    // Without the tables the pictures stay.
    const start = () => load().catch(() => {})
    start()
    stops.push(watch(isDark, () => { live.value = null; picked.value = -1; start() }))
  }, { rootMargin: '300px' })
  near.observe(el)
  stops.push(() => size.disconnect(), () => near.disconnect())
})
onUnmounted(() => { abort?.abort(); stops.forEach((stop) => stop()) })

function at(e) {
  const r = e.currentTarget.getBoundingClientRect()
  return pick(live.value.table, Math.round((e.clientX - r.left) * W / r.width), Math.round((e.clientY - r.top) * H / r.height))
}
function select(i) {
  const p = live.value.table.picks[i]
  if (p) clicked.value = `Clicked layer ${p.layer}, ${p.rows.length === 1 ? 'row' : 'rows'} ${p.rows.join(', ')}: ${p.text}`
}
const move = (e) => { if (e.pointerType !== 'touch') picked.value = at(e) }
const leave = (e) => { if (e.pointerType !== 'touch') picked.value = -1 }
const click = (e) => { picked.value = at(e); select(picked.value) }

function key(e) {
  if (!live.value || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return
  if (e.key.startsWith('Arrow')) {
    picked.value = step(live.value.table, picked.value, e.key)
    // On a narrow screen the value can be outside the part of the picture that shows.
    if (picked.value >= 0) nextTick(() => over.value?.scrollIntoView({ block: 'nearest', inline: 'nearest' }))
  } else if (picked.value < 0) return
  else if (e.key === 'Escape') picked.value = -1
  else if (e.key === 'Enter' || e.key === ' ') select(picked.value)
  else return
  e.preventDefault()
}
const shown = (part) => live.value.table.picks[picked.value]?.[part] ?? ''
</script>

<template>
  <span class="chart">
    <span
      ref="box" class="picture" @keydown="key" @blur="picked = -1"
      v-bind="live ? { tabindex: 0, role: 'application', 'aria-label': `${alt}. Arrow keys read the values.` } : scrolls ? { tabindex: 0, role: 'group', 'aria-label': `${alt}, scrolls sideways` } : {}"
    >
      <svg v-if="live" :viewBox="`0 0 ${W} ${H}`" aria-hidden="true" @pointermove="move" @pointerleave="leave" @click="click">
        <g v-html="live.back" /><g pointer-events="none" v-html="shown('under')" /><g v-html="changed(live.shapes, live.table.picks[picked]?.changed)" /><g ref="over" pointer-events="none" v-html="shown('over')" />
      </svg>
      <template v-else>
        <img class="light" :src="light" :alt="alt" :width="W" :height="H" loading="lazy">
        <img class="dark-only" :src="dark" :alt="alt" :width="W" :height="H" loading="lazy">
      </template>
    </span>
    <span class="answer" role="status">{{ clicked }}</span>
    <span class="visually-hidden" role="status">{{ live && picked >= 0 ? live.table.picks[picked].text : '' }}</span>
  </span>
</template>

<style scoped>
.chart { display: block; position: relative; margin: 16px 0; }
.picture { display: block; border: 1px solid var(--vp-c-divider); border-radius: 8px; overflow-x: auto; }
/* Narrower, the 11 px labels get too small to read. */
.picture img, .picture svg { width: 100%; min-width: 540px; height: auto; }
.picture svg { display: block; user-select: none; -webkit-user-select: none; }
.answer { display: block; height: 24px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 13px; line-height: 24px; color: var(--vp-c-text-2); }
.dark-only, .dark .light { display: none; }
.dark .dark-only { display: block; }
</style>
