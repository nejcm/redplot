# Known limits

## Not available yet

- Pie and donut charts, heatmaps, bubbles, range bands
- A second y axis
- Zoom, selecting a range, clickable legends, animation
- PNG files
- Changing line widths, fonts and other parts of the look

## Blood and platforms

- redplot works with Blood 0.0.25 only.
- Blood UI has no screen reader support on Linux.
- On Linux, live charts need `wgpu-native` v29. See [Get started](./get-started#your-first-live-chart).

## Data and axes

- Time zones are fixed offsets from UTC, without daylight saving.
- `min` and `max` cannot cut off values.
- A function that returns a constant needs its type: `{ r => 4.0f64 }`.
- You cannot set the format of dates, and numbers have no thousands separators.
- `by` cannot use variables from outside. Every name is a layer of its own, so keep it to a few dozen names.
- Charts are made for up to about 10,000 points per chart. Larger ones work, but get slower.
- Whole numbers beyond 2<sup>53</sup> are rounded.
- Tooltips show six significant digits, so 1000.001 reads 1000. Whole parts are never shortened, and the edges of a bin get as many digits as they need.
- Times after the year 9999 are skipped, because they are usually milliseconds given as seconds.

## Look

- Bars and histograms that overlap differ only by colour.
- In a group or stack with little room, a series' name can be missing on the bars. Then only the order tells them apart without colour: it is the same in the legend, the tooltip, the group and the stack.
- Dashes and markers repeat after four layers, and colours after six.
- A line that needs more than about 1,500 dashes is drawn solid, with a warning.
- A title wider than the chart is cut off.
- SVG files and all tooltips use estimated text widths, so the space around their texts can be a little too large or too small. In live charts, emoji get a little too little space.
- Translucent areas over other shapes look different in SVG and in live charts.
- A chart less than about 90 pixels wide can have a tooltip wider than itself.

## Live charts

- In sparse scatter charts with three or more series, the arrow keys may not reach every dot.
- A Blood UI node that you put over a chart also covers its tooltip. If you place it with `live.scene()`, it uses the old size until you answer `.Resized`.
- After the window gets smaller, the next arrow key can start from an end of the chart.
- With about nine heavy charts in one window, a tooltip can end up under a line. In one very mixed chart, a box can end up under an earlier line.
- A chart changed outside `on` shows only after [`invalidate()`](./guides/tooltips-and-clicks#other-data).
- Two charts in one app need [their own state and message](./guides/tooltips-and-clicks#several-charts).
- A `match` on `redplot.ui.Event` must end with `_ =>`, because later versions may add events.
- Blood UI sends no event when the theme changes. Call [`restyle`](./guides/themes#follow-the-theme-of-a-blood-ui-app) yourself.
