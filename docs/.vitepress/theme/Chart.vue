<script setup>
import { onMounted, ref } from 'vue'

const props = defineProps({ name: { type: String, required: true }, alt: { type: String, required: true } })
const files = import.meta.glob('../../../gallery/*.svg', { query: '?url', import: 'default', eager: true })
const file = (name) => {
  const url = files[`../../../gallery/${name}.svg`]
  if (!url) throw new Error(`gallery/${name}.svg does not exist`)
  return url
}
const light = file(props.name)
const dark = file(`${props.name}-dark`)

// Safari gives a scroll box no tab stop of its own, and one that does not scroll should not have any.
const box = ref()
const scrolls = ref(false)
onMounted(() => {
  const el = box.value
  new ResizeObserver(() => { scrolls.value = el.scrollWidth > el.clientWidth }).observe(el)
})
</script>

<template>
  <span ref="box" class="chart" v-bind="scrolls ? { tabindex: 0, role: 'group', 'aria-label': `${alt}, scrolls sideways` } : {}">
    <img class="light" :src="light" :alt="alt" width="640" height="320" loading="lazy">
    <img class="dark-only" :src="dark" :alt="alt" width="640" height="320" loading="lazy">
  </span>
</template>

<style scoped>
.chart { display: block; margin: 16px 0; border: 1px solid var(--vp-c-divider); border-radius: 8px; overflow-x: auto; }
/* Narrower, the 11 px labels get too small to read. */
.chart img { width: 100%; min-width: 540px; height: auto; }
.dark-only, .dark .light { display: none; }
.dark .dark-only { display: block; }
</style>
