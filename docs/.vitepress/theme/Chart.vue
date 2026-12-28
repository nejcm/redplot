<script setup>
const props = defineProps({ name: { type: String, required: true }, alt: { type: String, required: true } })
const files = import.meta.glob('../../../gallery/*.svg', { query: '?url', import: 'default', eager: true })
const file = (name) => {
  const url = files[`../../../gallery/${name}.svg`]
  if (!url) throw new Error(`gallery/${name}.svg does not exist`)
  return url
}
const light = file(props.name)
const dark = file(`${props.name}-dark`)
</script>

<template>
  <span class="chart">
    <img class="light" :src="light" :alt="alt" width="640" height="320" loading="lazy">
    <img class="dark-only" :src="dark" :alt="alt" width="640" height="320" loading="lazy">
  </span>
</template>

<style scoped>
.chart { display: block; margin: 16px 0; border: 1px solid var(--vp-c-divider); border-radius: 8px; overflow: hidden; }
.chart img { width: 100%; height: auto; }
.dark-only, .dark .light { display: none; }
.dark .dark-only { display: block; }
</style>
