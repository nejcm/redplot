# Changelog

## 1.0.1 (2026-12-31)

### Fixed

- Keep shapes finite and inside the plot with extreme custom targets and huge pictures.
- Warn about custom targets left out for being too far from the axes.

## 1.0.0 (2026-12-31)

First stable release, with the same API and features as 0.12.0.

## 0.12.0 (2026-12-30)

### Changed

- Correct chart edge cases, warnings and dense hover speed. `*Opts` option structs are renamed to `*Options` and public struct fields now carry explicit `pub`.

## 0.11.0 (2026-12-30)

### Added

- Put charts with tooltips on a web page with `Chart.html` and `redplot.script`.

## 0.10.0 (2026-12-30)

### Added

- Warn when a chart with axes is narrower than 230 px.

### Changed

- Require Blood 0.0.27.

### Fixed

- Make labels on neon bars, slices and heatmap cells easier to read.
- Bring thin rings and box plot glow in live charts closer to the SVG.
- Draw dots, bubbles and left-out bars of custom box layers correctly.

## 0.9.0 (2026-12-30)

### Changed

- The README is a short introduction, and `CONTRIBUTING.md` covers setup, checks and releases. The docs have a guide for putting an SVG on a page and more chart examples.

### Fixed

- Gaps narrow on both sides of a thin pie or donut slice so its colour shows.
- A tooltip value too wide for the chart ends in `…`. Screen readers still get the full value.
- Enter, Space and Escape work on custom targets with no rows.
- Live range bands and area fills have smoother edges on Linux.
- The neon glow meets square bar corners without a notch in live charts.

## 0.8.0 (not tagged, released with 0.9.0)

### New

- `Chart.bar_values()` writes the value of each bar at its end. In a stack, each part shows its value and the total stands beyond it. Choose `stacks: .Parts` or `stacks: .Totals` for just one of the two. Without room, the chart shows none and says so in `warnings`.

## 0.7.0 (not tagged, released with 0.9.0)

### New

- `redplot.neon()` gives SVG and live charts bright marks on a dark page. Set `glow` and `scanlines` on any `Theme`. In a live chart, a line that zigzags a lot turns off the glow. Custom renderers can ask `Scene.glow` which marks glow.
- Set chart colours, line width, bar corner radius, area opacity and the SVG font with `redplot.Theme` in Blood or JSON. Call `.style()` to use it in an SVG or a live chart.
- `Hover.changed` lists the shapes of the chart that look different while something is picked. If you draw a `Scene` yourself, draw these in their place. Existing code compiles as before.
- `Shape.Area` has a `fade` between two points. Existing code compiles as before.

### Changed

- Charts look different, on purpose. `light()`, `dark()`, `themed()` and `redplot.ui.style` have new series colours, a violet scale for heatmaps and fainter grid lines. `light()` and `dark()` also have a new text colour, and `dark()` a new page colour. To keep the old colours, set them in a `redplot.Theme`; the heatmap scale cannot be set.
- Bars, boxes, pie slices, heatmap cells and legend keys have round corners. `bar_radius: .Some(0.0)` in a `Theme` makes all but the cells square.
- Bars have more space between them, and heatmap cells lie 2 pixels apart instead of 1.
- Plain areas fade to clear at zero. Stacked areas and range bands stay flat.
- The box of a box plot is one `Shape.Rect` with a border in `Scene.shapes`, instead of a rectangle and a path.
- Pointing at a bar or a slice, or picking it with the arrow keys, turns the others paler. Bars no longer get a stripe behind them, and slices no longer get an outline. With `highlight: true`, series fade instead.
- The label of the picked place on the x axis turns bold.
- Tooltips have the colour of the text, with a soft shadow. Values are bold and the title is grey.
- Pie slices are separated only along the sides they share, without an outline around the pie. Live charts smooth both edges of a doughnut, even on very thin rings.

## 0.6.0 (not tagged, released with 0.9.0)

### New

- In live charts, pass `highlight: true` to `redplot.ui.show` to fade the other series when the pointer or arrow keys pick one. `Scene.can_highlight` tells you whether the selection exists and there is another series.
- Turn any chart into a sparkline for a table or dashboard with `.sparkline()`.
- Error bars on bars, grouped bars, lines, plain areas and dots. Give both ends with `error_bar: { r => .Some((r.low, r.high)) }`.
- The documentation has a "Which chart?" page, how to sort bars and merge small slices into "Other", and a short check list on each chart page.

### Changed

- `Chart.scene` takes an optional last argument, `SceneOpts`. Calls work as before. If you store the function, add this argument to its type.
- The error bars page replaces the custom layer recipe. Existing custom layers still work.

## 0.5.0 (2026-12-30)

### New

- Fixed decimals on axes and `z_axis` (`decimals: .Some(2)` in `Axis`, up to 10); tooltips round once, and axis labels are never rounded.
- Chart-wide decimal and thousands marks: `.numbers(decimal_mark: ",", thousands_mark: ".")` (`Numbers`).
- Date formats on time axes: `date_format: "%Y-%m-%d"` in `Axis`, with strftime parts and `-` to drop leading zeros.
- One SVG that follows the reader's light or dark setting: `dark: .Some(redplot.dark())` on `Chart.svg` (`SvgOpts`).

### Changed

- `Scene.svg` takes `SceneSvgOpts` instead of `SvgOpts`. Calls such as `scene.svg(resize: true)` stay as they are.
- Bubble charts show up to three example circles with their sizes above the plot, instead of a line that names the largest size. The plot begins a little lower.
- Tooltips show each layer's key from the legend instead of a square: its line with dash and marker, or a range band's strip.
- Tooltips write the title of the x axis before a number or a bin (`Income per person $9k`), and the title of the y axis for a layer without a name.
- Candlesticks show open, high, low and close in the tooltip. `Target.values` also works in `.SharedX` layers, beside the values of other layers.
- `Axis` has new `decimals: Option<u64> = .None` and `date_format: str = ""` fields.
- Linear x axes with at least two whole numbers and no fractions now stay on whole-number steps unless `decimals` is set or `format` is `.Percent`, so years read `2018 2019 2020` instead of `2018.0 2018.5 ...`.
- On an x or y axis where any label has a thousands mark, four-digit numbers in tooltips, descriptions and reference words for that axis now use the mark too (`$2,469.14` beside `$2,000.00`).

### Fixed

- A live chart shortens a chart or axis title that is too long for it with a visible `…`, instead of cutting it off at the right edge.

## 0.4.0 (not tagged, released with 0.5.0)

### New

- Box plots with quartiles, Tukey whiskers and outliers, also grouped with `by` and horizontal: `.box_plot(rows, x, y)`.
- Reference lines and shaded bands with labels: `.y_line`, `.y_band`, `.x_line`, `.x_band` and `ReferenceOpts`.
- Logarithmic scale for number axes: `log: true` in `x_axis` and `y_axis`.
- Resizing SVGs: `resize: true` on `Chart.svg` and `Scene.svg` (`SvgOpts`).
- For custom layers: `Mark.quartiles` and `Target.values`.

### Changed

- `Mark` has a new `Quartiles` variant. Only code that matches `Mark` exhaustively has to change.
- `Axis` has a new `log: bool = false` field.
- `Chart.svg` and `Scene.svg` take an optional `SvgOpts` (`resize: false` by default). Existing calls keep the same output.
- Numbers from five digits on now get commas between thousands (`12,345`), while four-digit numbers stay together so years read `2026`; on an x or y axis where any label has a comma, four-digit labels get one too.
- Donut charts now show the total of the drawn slices in the hole, with `z_axis`'s title below it when both fit.
- The tooltip of a range bar or range band with two equal ends shows the value once, `5` instead of `5 to 5`.

## 0.3.0 (not tagged, released with 0.5.0)

### New

- Range bands between two values: `.range_band(rows, x, from, to)`. A band and another layer with the same name share a colour and one legend entry.
- Bubble charts whose circles show a third number by their area: `.bubble(rows, x, y, size)`.
- Heatmaps with named rows, one-way and two-way colour scales and a colour strip: `.heatmap(rows, x, y, value)`.
- Pie and donut charts: `.pie(rows, name, value)` with `hole:` in `PieOpts`.
- `Chart.z_axis` for the title, scale and number format of values that lie on neither axis.
- For custom layers: `Mark.band`, `Mark.bubble`, `Mark.cell`, `Mark.slice`, `Target.z` and `Pick.Inside`.
- Charts on the documentation site answer the pointer, touch, clicks and arrow keys, using hover tables worked out by redplot beforehand.

### Changed

- `Mark.Area` has a `both: bool` field, `Mark` has new `Bubble`, `Cell` and `Slice` variants, and `Pick` has a new `Inside` variant. Only code that builds `Mark.Area` directly or matches `Mark` or `Pick` exhaustively has to change.
- `Target` has a second private field. Build it with `Target.new` or `Target.box`.

## 0.2.0 (not tagged, released with 0.5.0)

Compared with 0.1, which never had a tag.

### New

- Bars side by side, stacked or as shares of 100%, and stacked areas: `place: .Grouped`, `.Stacked` or `.Percent`. In groups and stacks, the name of each series is written on a bar where it fits.
- Many series from one table: `by: { r => r.shop.clone() }`.
- Step lines and areas: `step: true`.
- Histograms: `.histogram(rows, value, bin_width: 5.0)`.
- Bars between two values, also for waterfalls: `.range_bar(rows, x, from, to)`.
- Number formats for both axes, tooltips and descriptions: `format: .Percent` or `.Compact`, `prefix` and `suffix`.
- An `Option` of any number type as y, such as `Option<i64>`. Before, only `Option<f64>` worked.
- For custom layers: `Layer.place`, `Layer.step`, `Layer.warn` and `Target.box`.

### Changed

- `redplot.Opts` is now `redplot.Opts<T>`, where `T` is your record. Only code that names the type has to change, not calls such as `.bar(rows, x, y, name: "Revenue")`.
- `Scene.rows` can give more than one row, for a bin or for a bar that adds up several rows. Go through the list instead of taking the first.
- `Target` has a private field. Build it with `Target.new` or `Target.box`.

### Fixed

- A live chart clears its tooltip when a press is cancelled, for example because the window loses focus.
- `Chart.scene` with a width or height that is NaN, infinite or negative counts it as 0, and gives no shapes with infinite positions.
