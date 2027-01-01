---
description: Export responsive SVGs, light/dark adaptive SVGs and interactive HTML chart fragments with tooltips using Chart.svg, Chart.html and redplot.script().
---

# Publish as SVG or HTML

Save a plain SVG picture for a README or web page, or [publish HTML with tooltips, taps and arrow keys](#charts-with-tooltips-on-a-web-page). Start with the [SVG example](../get-started#your-first-svg-chart) for a plain picture; the same steps work with [any chart](../charts/).

## In a README

Put `chart.svg` next to `README.md` and use a relative path:

```markdown
![Revenue passed its goal in February and April](chart.svg)
```

Write alt text that tells the reader what the chart shows. For exact values, include a table or link to the data.

## On a web page

If the page and the SVG are in the same folder, use an image:

```html
<img src="chart.svg" alt="Revenue passed its goal in February and April"
     width="640" height="320" style="max-width: 100%; height: auto">
```

Use the width and height you passed to `Chart.svg` so the browser can reserve space before the file loads. To make the SVG itself request the full width of its container, pass `resize: true`:

<<< ../../demo/src/docs.blood#svg-resize

Both approaches scale the labels with the picture. Check them on a phone. If the text is too small, lay the chart out at a smaller width or give it a container that scrolls sideways.

## Light and dark pages

Pass a second style as `dark` to put both looks in one file. See [how an SVG chooses its colours](./themes#one-svg-for-light-and-dark). If you have two files, HTML can choose between them:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="chart-dark.svg">
  <img src="chart.svg" alt="Revenue passed its goal in February and April">
</picture>
```

## Charts with tooltips on a web page

`Chart.html` writes a `<redplot-chart>` element holding the same SVG as `Chart.svg` together with its hover data. `redplot.script()` gives the JavaScript that activates every `<redplot-chart>` on the page. Without the script, the SVG picture stays.

### Shortest way

In a project set up as in [Get started](../get-started#install), replace `main.blood` with `namespace charts` and this:

<<< ../../demo/src/docs.blood#web-page

Build and run it:

```sh
blood build charts.main -o web
./web
```

Open `index.html` in a browser. Move the pointer over the bars, tap a bar, or press Tab and use the arrow keys.

To add charts to an existing page, load `redplot.js` once per page and place the output of `Chart.html` wherever each chart belongs:

```html
<script src="redplot.js"></script>
<!-- output of chart.html(...), anywhere on the page -->
<redplot-chart dir="ltr" style="display:block">...</redplot-chart>
```

Write `redplot.js` and the charts in the same run. The JSON format inside `<redplot-chart>` is private and changes between versions, so an older script can break tooltips while leaving the picture intact.

Rules for `path`, `rect` or `text` in your page's CSS also change the chart; limit them to your own elements.

Tooltips on web pages have been tested in Chrome. Safari, Firefox, phones and screen readers have not been tested yet.

### Everything in one file

Put `redplot.script()` inside a `<script>` tag once, followed by `Chart.html`:

```html
<!doctype html><meta charset="utf-8">
<script>/* output of redplot.script() */</script>
<!-- output of chart.html(...) -->
```

`redplot.script()` contains neither `</script` nor `<!--`, so it is safe to inline.

### Vue and React

Load `redplot.js` once and insert the output of `Chart.html` as HTML. The `<redplot-chart>` custom element activates itself when inserted, including after page load. The script needs a browser, so with server rendering import it on the client only (such as in Vue's `onMounted` or React's `useEffect`), as this site does.

In Vue (used on this documentation site):

```html
<div v-html="chartHtml"></div>
```

In React (not tested):

```jsx
<div dangerouslySetInnerHTML={{ __html: chartHtml }} />
```

### Strict content security policy

- Serve `redplot.js` as a file (`<script src="redplot.js"></script>`). The script uses no `eval` and no inline event handlers.
- Inline styles (`style-src 'unsafe-inline'`) must be allowed if you use `dark:`, so the `<style>` block inside `<redplot-chart>` can switch colours (the same as for inline `Chart.svg`). Without `'unsafe-inline'`, browsers also block the `style="display:block"` attribute on `<redplot-chart>`, though tooltips still work.
- Pages that enforce Trusted Types keep only the SVG picture, because the script renders tooltip shapes with `innerHTML`.

### A page with its own dark switch

`dark:` follows the reader's system setting (`prefers-color-scheme: dark`). If your page has its own theme switch (for example, a `.dark` class on `<html>`), write two charts and hide one with CSS:

```html
<style>
  .chart-dark, .dark .chart-light { visibility: hidden; height: 0; overflow: hidden; }
  .dark .chart-dark { visibility: visible; height: auto; overflow: visible; }
</style>
<div class="chart-light"><!-- output of chart.html(..., redplot.light()) --></div>
<div class="chart-dark"><!-- output of chart.html(..., redplot.dark()) --></div>
```

Do not use `display: none` when two copies of the same area chart share a page (such as a dark switch or tabs), because they share the same gradient id and hiding the first with `display: none` removes the fill from the second.

### Phones and narrow screens

Include `<meta name="viewport" content="width=device-width, initial-scale=1">` in the page's `<head>`, or mobile browsers lay the page out wide and shrink the chart.

Pass `resize: true` to `Chart.html` to scale the picture to its container width (labels scale too), or omit it and wrap the chart in a scrolling container to keep text at full size:

```html
<div dir="ltr" style="overflow-x: auto">
  <!-- output of chart.html(...) -->
</div>
```

Keep `dir="ltr"` on the container: on a right-to-left page, readers could not scroll to the right part of the chart without it.

A tap shows a tooltip, a tap elsewhere hides it, and scrolling is untouched.

### Keyboard

Click a chart or reach it with Tab, then use:

| Key | What it does |
|---|---|
| `Left`, `Right` | Previous or next value in the same series (swapped on horizontal charts) |
| `Up`, `Down` | Change series to the nearest higher or lower value at the same x (previous or next bar on horizontal charts) |
| `Escape` | Hide the tooltip |

When a tooltip lists all series at the same x, `Up` and `Down` move the highlight between them while the tooltip text stays the same. Above 2,000 values, the arrow keys skip values the pointer cannot reach.

If `<redplot-chart>` already has an `aria-label`, the script keeps it instead of adding its English default, so you can write one in another language.

### Above 2,000 hoverable values

A **hoverable value** is one that can show a tooltip: a bar, dot, cell, slice or point of a line.

- Up to 2,000 values, every value is stored, and the arrow keys work as in a live chart (including the sparse scatter and heatmap limits in [Known limits](../known-limits#live-charts)).
- Above 2,000 values, the hit map uses steps of at least 4 px and only values the pointer can reach count. A 10,000-point line stays interactive because nearby points share pixels, leaving fewer than 2,000 reachable values.
- If more than 2,000 values are still reachable (such as dense scatter dots or large heatmaps), or if the picture is wider or taller than 16,384 px, `Chart.html` keeps only the SVG picture and adds an HTML comment saying why:

```html
<!-- redplot: no tooltips (more than 2,000 hoverable values) -->
```

To keep tooltips on larger data, plot fewer points or group rows into bins (such as a [histogram](../charts/histogram)). Without tooltips, `Chart.svg` gives the same picture.

### Sizes

Measured in version 0.11 with `gzip -9` (light style):

| Output | Size (px) | Raw | Gzip |
|---|---:|---:|---:|
| `redplot.script()` (`redplot.js`, once per page) | — | 4.9 KB | 2.0 KB |
| Bar and line (8 months) | 640 × 320 | 11.5 KB | 2.2 KB |
| 365 bars | 640 × 320 | 140 KB | 19.6 KB |
| Wide scatter (80 dots, 2 series) | 1920 × 1080 | 78.5 KB | 20.4 KB |
| 2,000 dots | 640 × 320 | 453 KB | 81.0 KB |
| 10,000-point line | 640 × 320 | 54.5 KB | 14.5 KB |

Adding `dark:` to the bar-and-line chart brings it to 2.5 KB gzip. For build times on large charts, see [Performance](../performance#html-export).

## Before you publish

- Read the [scene warnings](./missing-data#warnings) for skipped values, ignored settings or labels that ran out of room.
- Open the exported file and check the page in both themes and at the width your readers will use.
- When the data changes, run the export again and replace the file. For tooltips on a web page, use `Chart.html` and `redplot.script()`. For changing data, clicks or series highlighting in an app, use [Blood UI](../get-started#your-first-live-chart).
