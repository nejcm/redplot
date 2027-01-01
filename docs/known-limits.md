---
description: Known limits of redplot 1.0, including unsupported chart features, time zone handling, export constraints and Blood UI platform requirements.
---

# Known limits

## Not available yet

- A second y axis
- Zoom, selecting a range, clickable legends, animation
- PNG files
- Changing text sizes or setting the live chart's fonts through a [theme](./guides/themes)

## Blood and platforms

- redplot works only with the Blood versions named in [Get started](./get-started#install).
- `redplot.ui` does not run in a browser.
- Charts made with [`Chart.html`](./guides/publishing-svg#charts-with-tooltips-on-a-web-page) do not change their data or lay out again when the page resizes.
- `Chart.html` has no click event and does not fade other series (`highlight`).
- `Chart.html` keeps only the SVG picture when a chart has more than 2,000 values that the pointer can reach or is wider or taller than 16,384 px.
- In `Chart.html`, bars thinner than a pixel, or many values in one clump, are reached by the arrow keys and not all by the pointer.
- Blood UI has no screen reader support on Linux.
- On Linux, live charts need `wgpu-native` v29. See [Get started](./get-started#your-first-live-chart).

## Data and axes

- Time zones are fixed offsets from UTC, without daylight saving.
- `min` and `max` cannot cut off values.
- Logarithmic scales are base 10 only (no symmetric log for zero or negative values), and are not available on y for bars, areas and stacks, on x for bars, boxes and heatmaps, or for categories, times, colours and sizes (`z_axis`).
- A function that returns a constant needs its type: `{ r => 4.0f64 }`.
- Names of months and weekdays are English.
- Neither `by` nor `error_bar` can use variables from outside. Every name given by `by` is a layer of its own, so keep it to a few dozen names.
- Stacks and 100% stacks have no [error bars](./charts/error-bars). Use grouped bars to show intervals side by side.
- Charts are made for up to about 10,000 points per chart, and heatmaps for up to about 150 × 150 cells in live charts. Larger ones work, but get slower.
- In a heatmap, when two rows fall in the same cell the first usable value is kept and the later one is skipped with a warning. Add rows up beforehand if you want sums or averages.
- In a heatmap, values smaller than a trillionth (10<sup>-12</sup>) of the largest value count as zero for the colour scale and cell numbers.
- On a heatmap, custom bubbles share the colour scale and custom dots cannot be selected.
- Whole numbers beyond 2<sup>53</sup> are rounded.
- Without `decimals`, tooltips show six significant digits, so 1000.001 reads 1000. Whole parts are never shortened, and bin edges and narrow-range heatmaps get as many digits as they need.
- Times after the year 9999 are skipped, because they are usually milliseconds given as seconds.

## Look

- An SVG with glow takes longer to draw. Older programs that do not support SVG filters show the marks without their glow.
- [Highlighting](./guides/tooltips-and-clicks#highlight-a-series) works only in live charts. Pointing at a legend entry does nothing. The charts on this site do not fade series.
- [Sparklines](./guides/sparklines) have no tooltip box. Bars and slices still turn paler beside the picked one. Show the picked value beside the chart.
- Bars and histograms that overlap differ only by colour.
- With [scanlines](./guides/themes#neon), the heavier labels need more room. A bar name, bar value or cell number that fits without scanlines may no longer fit.
- A line can run through a [value on a bar](./charts/bar#values-on-bars).
- A funnel drawn with range bars from `-v/2` to `v/2` shows those two ends instead of the full width `v` with `.bar_values()`.
- In a heatmap without numbers in its cells, colour only shows values roughly; tooltips show six significant digits, or more when the range is narrow. In black and white, a two-way scale cannot tell positive from negative without cell numbers.
- In a group or stack with little room, a series' name can be missing on the bars. Then only the order tells them apart without colour: it is the same in the legend, the tooltip, the group and the stack.
- Dashes and markers repeat after four layers. The built-in styles have six series colours. From the fifth on, some look close to an earlier one for colour-blind readers, such as amber and coral, or teal and pink on a dark page. A pie skips the first colour when it repeats the list, unless the list has only one colour.
- Pie slices too small for a name can only be told apart without colour by hovering, or by their order: clockwise from the top, as in the legend.
- A pie cannot share its chart with any other chart type.
- A line that needs more than about 1,500 dashes is drawn solid, with a warning.
- A chart with axes needs at least 230 px of width. A narrower one is still drawn, with a [warning](./guides/missing-data#warnings), but its labels may be cut off.
- A title wider than the chart is cut off in an SVG. A live chart ends it with `…`.
- SVG files and all tooltips use estimated text widths, so the space around their texts can be a little too large or too small. A live chart measures its text. A series name may fit in one picture and not the other, and the two can differ on whether any bar values fit at all. In live charts, emoji get a little too little space.
- Translucent areas over other shapes look different in SVG and in live charts.

## Live charts

- Pie slices thinner than a pixel can look faint or broken in live charts. So can donut rings that thin on a high-resolution screen.
- On Linux, dense lines, dashed stacks and the edges of very steep or dense bands and area fills can look jagged.
- The [neon glow](./guides/themes#neon) has a slightly harder edge than in an SVG. A line that zigzags a lot can turn off the glow for the whole chart, even with just 200 points, or fewer in a sparkline.
- In sparse scatter charts with three or more series, the arrow keys may not reach every dot (also in `Chart.html`).
- In a sparse heatmap, a cell with no other cell in its row or column cannot be reached with the arrow keys from the rest of the grid (also in `Chart.html`).
- A Blood UI node that you put over a chart also covers its tooltip. If you place it with `live.scene()`, it uses the old size until you answer `.Resized`.
- After the window gets smaller, the next arrow key can start from an end of the chart.
- With about nine heavy charts in one window, a tooltip can end up under a line. In one very mixed chart, a box can end up under an earlier line.
- A chart changed outside `on` shows only after [`invalidate()`](./guides/tooltips-and-clicks#other-data).
- Two charts in one app need [their own state and message](./guides/tooltips-and-clicks#several-charts).
- A `match` on `redplot.ui.Event` must end with `_ =>`, because later versions may add events.
- Blood UI sends no event when the theme changes. Call [`restyle`](./guides/themes#follow-the-theme-of-a-blood-ui-app) yourself.
