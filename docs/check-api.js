// Fails when the API reference and the public declarations in core and ui differ, options and variants included, or when a page asks for a picture, chart HTML or #region that does not exist.
import { existsSync, readdirSync, readFileSync } from 'node:fs'

const here = (path) => new URL(path, import.meta.url)

function endOf(text, from, isBlock) {
  let depth = 0
  for (let i = from; i < text.length; i++) {
    const c = text[i]
    if (!isBlock && depth === 0 && (c === '\n' || (c === '{' && !/(needs|fails)\s*$/.test(text.slice(from, i))))) return i
    if ('({['.includes(c)) depth++
    if (')}]'.includes(c) && --depth === 0 && c === '}' && isBlock) return i + 1
  }
  return text.length
}

// Declaration without spaces, commas and private parts -> its name.
function declarations(text) {
  text = text.replace(/\/\/.*$/gm, '')
  const found = new Map()
  for (const m of text.matchAll(/^(?:@derive\(.*?\)\s*)?pub (?:linear )?(\w+) ([\w.]+)/gm)) {
    const from = m.index + m[0].indexOf('pub ')
    const own = text.slice(from, endOf(text, from, /struct|enum|trait/.test(m[1])))
    found.set(own.replace(/\bpriv [^,\n}]*/g, '').replace(/[\s,]/g, ''), m[2])
  }
  for (const [head] of text.matchAll(/^impl(?:<.*?>)? \w+ for [\w.<>]+/gm)) found.set(head, head)
  return found
}

let failed = false
for (const [name, source] of [['redplot', '../core/src/'], ['redplot-ui', '../ui/src/']]) {
  const files = readdirSync(here(source)).filter((f) => f.endsWith('.blood') && !f.endsWith('_tests.blood'))
  const code = declarations(files.map((f) => readFileSync(here(source + f), 'utf8')).join('\n'))
  const page = readFileSync(here(`api/${name}.md`), 'utf8')
  const docs = declarations([...page.matchAll(/^```blood\n(.*?)^```/gms)].map((m) => m[1]).join('\n'))
  const report = (from, other, text) => {
    for (const [own, decl] of from) if (!other.has(own)) { failed = true; console.error(`docs/api/${name}.md: ${decl} ${text}`) }
  }
  report(code, docs, 'is missing or differs from the source')
  report(docs, code, 'is not in the source like this')
  if (code.size === 0) { failed = true; console.error(`${source}: no public declarations found`) }
  console.log(`docs/api/${name}.md: ${code.size} public declarations checked`)
}
// VitePress builds without a missing picture or HTML, and shows the whole file for a missing region.
if (!existsSync(here('../gallery/redplot.js'))) { failed = true; console.error('gallery/redplot.js does not exist') }
const pages = readdirSync(here('.'), { recursive: true }).filter((f) => f.endsWith('.md') && !/node_modules|\.vitepress/.test(f))
for (const page of pages) {
  const text = readFileSync(here(page), 'utf8')
  const miss = (what) => { failed = true; console.error(`docs/${page}: ${what} does not exist`) }
  for (const [, name] of text.matchAll(/<Chart [^>]*?\bname="(.*?)"/g))
    for (const file of [`gallery/${name}.svg`, `gallery/${name}-dark.svg`, `gallery/${name}.html`, `gallery/${name}-dark.html`])
      if (!existsSync(here(`../${file}`))) miss(file)
  for (const [, file, region] of text.matchAll(/^(?:<<< |<!--@include: )([^#\s]+)#(\w+(?:-\w+)*)/gm)) {
    const url = new URL(file, here(page))
    const source = existsSync(url) ? readFileSync(url, 'utf8') : ''
    if (!['#region', '#endregion'].every((mark) => new RegExp(`${mark} ${region}( -->)?$`, 'm').test(source))) miss(`${file}#${region}`)
  }
}
process.exit(failed ? 1 : 0)
