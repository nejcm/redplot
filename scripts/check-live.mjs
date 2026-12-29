// Compares docs/.vitepress/theme/live.js on gallery/ with the library's answers in build/hover.txt.
import { readdirSync, readFileSync } from 'node:fs'
import { gzipSync } from 'node:zlib'
import { changed, parts, pick, step } from '../docs/.vitepress/theme/live.js'

const here = (path) => new URL(path, import.meta.url)
const MAX_GZIP_BYTES = 10_000
const formatPick = (p) => p ? `layer ${p.layer} rows [${p.rows.join(', ')}] ${p.text}` : '-'

let wrong = 0
const mismatch = (text) => { if (wrong++ < 10) console.error(`check-live: ${text}`) }

const raw = readFileSync(here('../build/hover.txt'), 'utf8').trimEnd()
const rows = raw ? raw.split('\n') : []
let chart, table, current, lines, count = 0, charts = 0

for (const line of rows) {
  const [name, x, y, want, altered] = line.split('\t')
  if (name !== chart) {
    const svg = readFileSync(here(`../gallery/${name}.svg`), 'utf8')
    const json = readFileSync(here(`../gallery/${name}.json`), 'utf8')
    ;[chart, table, current] = [name, JSON.parse(json), -1]
    charts++
    let ok = false
    try { const { back, shapes } = parts(svg); lines = shapes.split('\n').slice(0, -1); ok = svg.endsWith(`</desc>\n${back}${shapes}</svg>\n`) } catch {}
    if (!ok) mismatch(`${name}.svg does not split into a background and shapes`)
    const gzipped = gzipSync(json).length
    if (gzipped > MAX_GZIP_BYTES) mismatch(`${name}.json is ${gzipped} bytes gzipped (limit ${MAX_GZIP_BYTES})`)
  }
  if (y === '') current = step(table, current, x)
  const picked = table.picks[y === '' ? current : pick(table, +x, +y)]
  const got = formatPick(picked)
  if (got !== want) mismatch(`${name} at ${x}${y === '' ? '' : ` ${y}`}: the page says "${got}", the library "${want}"`)
  if (altered && picked) {
    const after = changed(lines.join('\n'), picked.changed).split('\n')
    const differing = after.flatMap((svg, at) => svg === lines[at] ? [] : [{ at, svg }])
    const known = picked.changed.every(({ at }) => at in lines)
    if (!known || JSON.stringify(differing) !== JSON.stringify(JSON.parse(altered))) mismatch(`${name}, ${want}: the page changes other lines than the library`)
  }
  count++
}

const tables = readdirSync(here('../gallery')).filter((file) => file.endsWith('.json')).length
if (!charts || charts !== tables) mismatch(`there are answers for ${charts} charts and ${tables} tables`)
if (wrong) { console.error(`check-live: ${wrong} of ${count} wrong`); process.exit(1) }
console.log(`check-live: ${count} answers of ${charts} pictures match the library`)
