customElements.get('redplot-chart') || customElements.define('redplot-chart', class extends HTMLElement {
  connectedCallback() {
    if (this._away) document.addEventListener('pointerdown', this._away)
    else if (document.readyState !== 'loading') this.start()
    else document.addEventListener('DOMContentLoaded', () => this.isConnected && this.start(), { once: true })
  }
  disconnectedCallback() {
    if (this._away) document.removeEventListener('pointerdown', this._away)
    this.show?.(-1)
  }
  pick(data, x, y) {
    x = Math.round(x / data.every)
    y = Math.round(y / data.every)
    if (!(x >= 0 && y >= 0)) return -1
    for (const [count, ...runs] of data.map) {
      if (y >= count) { y -= count; continue }
      for (let j = 0; j < runs.length; j += 2) {
        if (x < runs[j + 1]) return runs[j]
        x -= runs[j + 1]
      }
      return -1
    }
    return -1
  }
  step(data, now, key) {
    const a = ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].indexOf(key)
    return a < 0 ? -1 : now < 0 ? data.start[a] : now + data.picks[now][a]
  }
  view(data, i) {
    const p = data.picks[i]
    if (!p) return null
    const [, , , , x, y, tx, ty, words, back, front, tip, changed, full] = p
    const render = (list) => {
      let s = ''
      for (let k = 0; k < list.length; k++)
        s += typeof list[k + 1] === 'string' ? data.shapes[list[k]].slice(0, -7) + list[++k] + '</text>' : data.shapes[list[k]]
      return s
    }
    const group = (dx, dy, list) => list.length ? `<g transform="translate(${dx} ${dy})">${render(list)}</g>` : ''
    const swaps = []
    for (let j = 0; j < changed.length; j += 3) swaps.push([changed[j], render(changed.slice(j + 1, j + 3))])
    if (full) for (const [at, ...shape] of data.paler) if (!full.includes(at)) swaps.push([at, render(shape)])
    return { words, under: group(x, 0, back), over: group(x, y, front) + group(tx, ty, tip), swaps }
  }
  start() {
    const svg = this.querySelector('svg'), json = this.querySelector('script')
    if (this.show || !svg || !json) return
    const data = JSON.parse(json.textContent), drawn = [...svg.querySelectorAll('rect,path,text')]
    const make = (name) => document.createElementNS(svg.namespaceURI, name)
    const under = make('g'), over = make('g')
    under.style.pointerEvents = over.style.pointerEvents = 'none'
    drawn[0].after(under)
    svg.append(over)
    const says = this.querySelector('[role=status]') || document.createElement('span')
    if (!says.parentNode) {
      says.setAttribute('role', 'status')
      says.style.cssText = 'position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap'
      this.append(says)
    }
    const title = svg.querySelector('title'), head = title?.textContent || '', about = svg.querySelector('desc')?.textContent || ''
    const label = head && !about.startsWith(head + '.') ? head + '. ' + about : about || head
    if (!this.hasAttribute('aria-label')) this.setAttribute('aria-label', (label ? label + ' ' : '') + 'Arrow keys read the values.')
    this.setAttribute('role', 'application')
    this.tabIndex = 0
    svg.setAttribute('aria-hidden', 'true')
    // Browsers would show it as a second tooltip.
    title?.remove()

    let now = -1, undo = []
    this.show = (i) => {
      if (i === now) return
      now = i
      for (const [next, was] of undo) next.replaceWith(was)
      undo = []
      const v = this.view(data, i)
      if (!v) { under.replaceChildren(); over.replaceChildren(); says.textContent = ''; return }
      under.innerHTML = v.under
      over.innerHTML = v.over
      for (const [at, html] of v.swaps) {
        const g = make('g')
        g.innerHTML = html
        const next = g.lastChild
        drawn[at].replaceWith(next)
        undo.push([next, drawn[at]])
      }
      says.textContent = v.words
    }
    const at = (e) => {
      const ctm = svg.getScreenCTM()
      if (!ctm) return -1
      const { x, y } = new DOMPoint(e.clientX, e.clientY).matrixTransform(ctm.inverse())
      return this.pick(data, x, y)
    }
    this._away = (e) => !this.contains(e.target) && this.show(-1)
    document.addEventListener('pointerdown', this._away)
    this.addEventListener('pointermove', (e) => e.pointerType !== 'touch' && this.show(at(e)))
    this.addEventListener('pointerleave', (e) => e.pointerType !== 'touch' && this.show(-1))
    this.addEventListener('click', (e) => this.show(at(e)))
    this.addEventListener('blur', () => this.show(-1))
    this.addEventListener('keydown', (e) => {
      if (e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return
      const next = this.step(data, now, e.key)
      if (next >= 0) this.show(next)
      else if (e.key === 'Escape' && now >= 0) this.show(-1)
      else return
      e.preventDefault()
      if (now >= 0) over.scrollIntoView({ block: 'nearest', inline: 'nearest' })
    })
  }
})
