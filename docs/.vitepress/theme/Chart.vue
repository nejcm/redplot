<script setup>
import { nextTick, onMounted, onUnmounted, ref, watch } from 'vue'
import { useData } from 'vitepress'

const [W, H] = [640, 320]
const props = defineProps({ name: { type: String, required: true }, alt: { type: String, required: true } })
const files = import.meta.glob('../../../gallery/*.{svg,html}', { query: '?url', import: 'default', eager: true })
const file = (name) => {
  const url = files[`../../../gallery/${name}`]
  if (!url) throw new Error(`gallery/${name} does not exist`)
  return url
}
const [light, dark] = [file(`${props.name}.svg`), file(`${props.name}-dark.svg`)]
const [lightHtml, darkHtml] = [file(`${props.name}.html`), file(`${props.name}-dark.html`)]

const { isDark } = useData()
const box = ref()
// Safari gives a scroll box no tab stop of its own, and one that does not scroll should not have any.
const scrolls = ref(false)
const html = ref('')
let abort
const stops = []

async function load() {
  abort?.abort()
  const { signal } = (abort = new AbortController())
  const [, text] = await Promise.all([
    import('../../../gallery/redplot.js'),
    fetch(isDark.value ? darkHtml : lightHtml, { signal }).then((r) => {
      if (!r.ok) throw new Error(`HTTP ${r.status}`)
      return r.text()
    }),
  ])
  if (signal.aborted || !text.includes('<script ')) return
  html.value = text
  await nextTick()
  const chart = box.value?.querySelector('redplot-chart')
  if (chart) chart.setAttribute('aria-label', `${props.alt}. Arrow keys read the values.`)
}

onMounted(() => {
  const el = box.value
  const size = new ResizeObserver(() => { scrolls.value = el.scrollWidth > el.clientWidth })
  size.observe(el)
  const near = new IntersectionObserver((seen) => {
    if (!seen.some((s) => s.isIntersecting)) return
    near.disconnect()
    const start = () => load().catch(() => {})
    start()
    stops.push(watch(isDark, () => { html.value = ''; start() }))
  }, { rootMargin: '300px' })
  near.observe(el)
  stops.push(() => size.disconnect(), () => near.disconnect())
})
onUnmounted(() => { abort?.abort(); stops.forEach((stop) => stop()) })
</script>

<template>
  <span class="chart">
    <span
      ref="box" class="picture"
      v-bind="!html && scrolls ? { tabindex: 0, role: 'group', 'aria-label': `${alt}, scrolls sideways` } : {}"
    >
      <span v-if="html" v-html="html" />
      <template v-else>
        <img class="light" :src="light" :alt="alt" :width="W" :height="H" loading="lazy">
        <img class="dark-only" :src="dark" :alt="alt" :width="W" :height="H" loading="lazy">
      </template>
    </span>
  </span>
</template>

<style scoped>
.chart { display: block; position: relative; margin: 16px 0; }
.picture { display: block; border: 1px solid var(--vp-c-divider); border-radius: 8px; overflow-x: auto; }
.picture:focus-visible, .picture:has(:focus-visible) { outline: 2px solid var(--vp-c-brand-1); outline-offset: 2px; }
.picture :deep(redplot-chart:focus) { outline: none; }
/* Narrower, the 11 px labels get too small to read. */
.picture img, .picture :deep(redplot-chart), .picture :deep(svg) { width: 100%; min-width: 540px; height: auto; }
.picture :deep(svg) { display: block; user-select: none; -webkit-user-select: none; }
.dark-only, .dark .light { display: none; }
.dark .dark-only { display: block; }
</style>
