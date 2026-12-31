#!/usr/bin/env python3
"""Drives gallery/redplot.js in a headless Chromium: pointer, click, keys and re-append on every gallery chart that has tooltips.
Exits 1 if a chart answers wrongly, or if the browser or the charts are missing.
"""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Google Chrome comes first: Ubuntu can refuse the sandbox to a browser that is not an installed package, such as the chromium on GitHub's runners.
BROWSERS = ["google-chrome", "chromium", "chromium-browser", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
DRIVER = r"""
const wrong = []
let name = 'the page', driven = 0
addEventListener('error', (e) => wrong.push(`${name}: ${e.message}`))
addEventListener('load', () => {
  for (const box of document.querySelectorAll('section')) {
    name = box.id
    try { drive(box) } catch (e) { wrong.push(`${name}: ${e}`) }
  }
  document.body.textContent = JSON.stringify({ wrong, driven })
})
function drive(box) {
  const el = box.querySelector('redplot-chart'), svg = el.querySelector('svg'), clean = svg.innerHTML
  const data = JSON.parse(el.querySelector('script').textContent)
  const [, , w, h] = svg.getAttribute('viewBox').split(' ').map(Number)
  const expect = (step, i) => {
    const said = el.querySelector('[role=status]').textContent, want = i < 0 ? '' : data.picks[i][8]
    if (said !== want) wrong.push(`${name}: ${step} says "${said}", not "${want}"`)
    if ((svg.innerHTML === clean) !== i < 0) wrong.push(`${name}: ${step} ${i < 0 ? 'leaves the picture changed' : 'draws nothing'}`)
  }
  let x = 0, y = 0
  while (el.pick(data, x, y) < 0) if ((x += 4) > w) { x = 0; if ((y += 4) > h) throw 'no spot has a value' }
  const spot = el.pick(data, x, y)
  const point = (target, type) => {
    const { x: clientX, y: clientY } = new DOMPoint(x, y).matrixTransform(svg.getScreenCTM())
    target.dispatchEvent(new PointerEvent(type, { clientX, clientY, bubbles: type !== 'pointerleave', pointerType: 'mouse' }))
  }
  const key = (key) => el.dispatchEvent(new KeyboardEvent('keydown', { key, bubbles: true, cancelable: true }))

  expect('the start', -1)
  point(svg, 'pointermove'); expect('a move', spot)
  point(el, 'pointerleave'); expect('leaving', -1)
  point(svg, 'click'); expect('a click', spot)
  point(document.body, 'pointerdown'); expect('a press outside', -1)
  let at = -1
  for (const arrow of ['ArrowRight', 'ArrowLeft', 'ArrowUp', 'ArrowDown']) {
    const next = el.step(data, at, arrow)
    if (next >= 0) at = next
    key(arrow); expect(arrow, at)
  }
  key('Escape'); expect('Escape', -1)
  point(svg, 'pointermove')
  el.remove(); expect('removing', -1)
  box.append(el)
  point(svg, 'pointermove'); expect('a move after re-appending', spot)
  point(document.body, 'pointerdown'); expect('a press outside after re-appending', -1)
  driven++
}
"""


def fail(why):
    sys.exit(f"check-dom: {why}")


browser = next(filter(None, map(shutil.which, BROWSERS)), None) or fail("no Chrome or Chromium found")
charts = {f.stem: f.read_text(encoding="utf-8") for f in sorted((ROOT / "gallery").glob("*.html"))}
charts = {name: text for name, text in charts.items() if '<script type="application/json">' in text}
if not charts:
    fail("no chart in gallery/ has tooltips")

out = ROOT / "build/dom"
shutil.rmtree(out, ignore_errors=True)
out.mkdir(parents=True)
script = (ROOT / "gallery/redplot.js").read_text(encoding="utf-8")
sections = "".join(f'<section id="{name}">{text}</section>' for name, text in charts.items())
(out / "page.html").write_text(f'<!DOCTYPE html><meta charset="utf-8"><script>{DRIVER}</script><script>{script}</script><body>{sections}', encoding="utf-8")
args = ["--headless", "--disable-gpu", "--no-first-run", f"--user-data-dir={out / 'profile'}", "--dump-dom", (out / "page.html").as_uri()]
done = subprocess.run([browser, *args], capture_output=True, encoding="utf-8", timeout=120)
found = re.search(r"<body>(\{.*\})\s*</body>", done.stdout, re.S)
if not found:
    fail(f"{browser} gave no result\n{done.stderr}")
result = json.loads(html.unescape(found[1]))
if result["wrong"]:
    fail("\n  ".join([f"{len(result['wrong'])} wrong", *result["wrong"][:20]]))
if result["driven"] != len(charts):
    fail(f"only {result['driven']} of {len(charts)} charts were driven")
print(f"check-dom: {len(charts)} gallery charts answer the pointer and keys")
