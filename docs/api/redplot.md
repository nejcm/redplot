---
description: "Complete API reference for the core redplot Blood package: Chart, layers, axes, themes, Scene, SVG and interactive HTML export."
---

# API: redplot

Builds charts and writes them as SVG or HTML with tooltips. For live charts, see [redplot.ui](./redplot-ui).

Three things help when you read the signatures:

- Parameters such as `o: redplot.Options<T> = opts()` are labels in a call: `.bar(rows, x, y, name: "Revenue")`.
- Methods of `Chart` and `Layer` take the value and give it back, so you can chain them.
- `x: T -> X` is a function from one of your records to its x value, such as `{ r => r.day }`.

## Charts

See [your first SVG chart](../get-started#your-first-svg-chart) for `new`, `Chart`, the data functions and `title`. See [all chart examples](../charts/) for the options each builder accepts.

### Chart

```blood
pub struct Chart { priv ... }
```

A chart that you build by adding layers and settings.

### new

```blood
pub fn new() -> redplot.Chart
```

Starts an empty chart.

### Chart.bar

```blood
pub fn Chart.bar<T, X: redplot.AxisValue, Y: redplot.Value>(
    move c: redplot.Chart, rows: [T], x: T -> X, y: T -> Y, o: redplot.Options<T> = opts()) -> redplot.Chart
```

Adds a bar from zero to y for each row. See [Bar](../charts/bar).

### Chart.range_bar

```blood
pub fn Chart.range_bar<T, X: redplot.AxisValue, Y: redplot.Value>(
    move c: redplot.Chart, rows: [T], x: T -> X, from: T -> Y, to: T -> Y, o: redplot.Options<T> = opts()) -> redplot.Chart
```

Adds a bar from one value to another for each row. See [Range bar](../charts/range-bar).

### Chart.box_plot

```blood
pub fn Chart.box_plot<T, X: redplot.AxisValue, Y: redplot.Value>(
    move c: redplot.Chart, rows: [T], x: T -> X, y: T -> Y, o: redplot.Options<T> = opts()) -> redplot.Chart
```

Adds a box for all rows of one x: from the first to the third quartile, with a line at the median, whiskers to the furthest values within 1.5 times the box's height of it, and a dot for each value beyond. See [Box plot](../charts/box-plot).

### Chart.line

```blood
pub fn Chart.line<T, X: redplot.AxisValue, Y: redplot.Value>(
    move c: redplot.Chart, rows: [T], x: T -> X, y: T -> Y, o: redplot.Options<T> = opts()) -> redplot.Chart
```

Adds a line through the rows in the order given, broken where a value is missing. See [Line](../charts/line).

### Chart.area

```blood
pub fn Chart.area<T, X: redplot.AxisValue, Y: redplot.Value>(
    move c: redplot.Chart, rows: [T], x: T -> X, y: T -> Y, o: redplot.Options<T> = opts()) -> redplot.Chart
```

Adds a filled area between zero and y, with a line along y. See [Area](../charts/area).

### Chart.range_band

```blood
pub fn Chart.range_band<T, X: redplot.AxisValue, Y: redplot.Value>(
    move c: redplot.Chart, rows: [T], x: T -> X, from: T -> Y, to: T -> Y, o: redplot.Options<T> = opts()) -> redplot.Chart
```

Adds the band between two values, with a thin line along both edges. See [Range band](../charts/range-band).

### Chart.scatter

```blood
pub fn Chart.scatter<T, X: redplot.AxisValue, Y: redplot.Value>(
    move c: redplot.Chart, rows: [T], x: T -> X, y: T -> Y, o: redplot.Options<T> = opts()) -> redplot.Chart
```

Adds a dot for each row. See [Scatter](../charts/scatter).

### Chart.bubble

```blood
pub fn Chart.bubble<T, X: redplot.AxisValue, Y: redplot.Value, Z: redplot.Value>(
    move c: redplot.Chart, rows: [T], x: T -> X, y: T -> Y, size: T -> Z, o: redplot.Options<T> = opts()) -> redplot.Chart
```

Adds a circle for each row, whose area shows `size`. See [Bubble](../charts/bubble).

### Chart.heatmap

```blood
pub fn Chart.heatmap<T, X: redplot.AxisValue, Z: redplot.Value>(
    move c: redplot.Chart, rows: [T], x: T -> X, y: T -> str, value: T -> Z) -> redplot.Chart
```

Adds a grid with a column for each `x` and a row for each `y`, whose cells show `value` as a colour. See [Heatmap](../charts/heatmap).

### Chart.pie

```blood
pub fn Chart.pie<T, Z: redplot.Value>(
    move c: redplot.Chart, rows: [T], name: T -> str, value: T -> Z, o: redplot.PieOptions = .{}) -> redplot.Chart
```

Adds a circle with a slice for each name, clockwise from the top in the order in which the names first appear. See [Pie and donut](../charts/pie).

### PieOptions

```blood
pub struct PieOptions {
    pub hole: f64 = 0.0,
}
```

The options of `pie`. See the [donut example](../charts/pie#donut).

- `hole`: the hole of a donut as a share of the radius, at least 0 and below 1; the total stands in the middle when it fits.

### Chart.histogram

```blood
pub fn Chart.histogram<T, Y: redplot.Value>(
    move c: redplot.Chart, rows: [T], value: T -> Y, o: redplot.HistogramOptions = .{}) -> redplot.Chart
```

Counts the rows whose value falls into each of a series of equal bins. See [Histogram](../charts/histogram).

### HistogramOptions

```blood
pub struct HistogramOptions {
    pub name: str = "",
    pub bin_width: f64 = 0.0,
    pub horizontal: bool = false,
    pub color: Option<redplot.Rgba> = .None,
}
```

The options of `histogram`. See the [bin width example](../charts/histogram).

- `name`, `horizontal`, `color`: as in [`Options`](#options).
- `bin_width`: how much of the axis one bin covers. Every edge is a multiple of it. 0 leaves it to the chart.

### Options

```blood
pub struct Options<T> {
    pub name: str = "",
    pub by: fn(T) -> str = unnamed(),
    pub place: redplot.Place = .Overlaid,
    pub step: bool = false,
    pub horizontal: bool = false,
    pub color: Option<redplot.Rgba> = .None,
    pub dash: redplot.Dash = .Auto,
    pub marker: redplot.Marker = .Auto,
    pub error_bar: fn(T) -> Option<(f64, f64)> = no_error_bar(),
}
```

The options of `bar`, `range_bar`, `box_plot`, `line`, `area`, `range_band`, `scatter` and `bubble`.

- `name`: the series' name in the legend, the tooltip and the description.
- `by`: a function that names the series of a row. Every name becomes a layer of its own, in the order in which the names first appear. Rows with an empty name belong to `name`. It cannot use variables from outside. See [One table, many series](../charts/combined#one-table-many-series).
- `place`: how bars or areas share the chart with those of other layers. Lines, range bands, scatter and bubble layers ignore it with a warning, and range bars and box plots do so when stacked.
- `step`: draws lines and the edges of areas and range bands as [steps](../charts/line#steps). Bars, box plots, scatter and bubble layers ignore it with a warning.
- `horizontal`: runs x down the left side. The first layer decides for the whole chart, and a heatmap makes it vertical.
- `color`: replaces the colour from the style.
- `dash`: how lines and the edges of areas and range bands are broken up. Bars, box plots, scatter and bubble layers ignore it with a warning.
- `marker`: the shape of dots, bubbles and box plot outliers. Bars ignore it with a warning.
- `error_bar`: returns `.Some((low, high))` for an [error bar](../charts/error-bars) in y-axis units, or `.None` for no interval. Works on bars from zero, grouped bars, lines, plain areas and dots. Like `by`, it cannot use variables from outside.

### Place

```blood
pub enum Place { Overlaid, Grouped, Stacked, Percent }
```

Where the bars or areas of a layer go: over those of other layers, side by side with them, on top of them, or on top of them as shares of 100%. Areas cannot be `Grouped`. The first layer that is `Stacked` or `Percent` decides for the others. See [Bar](../charts/bar#side-by-side).

### Dash

```blood
pub enum Dash { Auto, Solid, Dashed, Dotted, DashDot }
```

A line pattern. `Auto` picks one that no earlier layer has, as long as there are any left.

### Marker

```blood
pub enum Marker { Auto, Circle, Square, Ring, Frame }
```

A dot shape. `Ring` is a hollow circle, `Frame` a hollow square, and `Auto` picks one that no earlier scatter or bubble layer has, as long as there are any left.

## Chart settings

See [axes and dates](../guides/axes) for axis settings, number formats and margins, [combined charts](../charts/combined#legend) for the legend, and [keyboard and screen readers](../guides/keyboard#screen-readers) for descriptions.

### Chart.title

```blood
pub fn Chart.title(move c: redplot.Chart, text: str) -> redplot.Chart
```

Draws a title at the top left and uses it as the SVG title. A new chart starts without a title.

### Chart.describe

```blood
pub fn Chart.describe(move c: redplot.Chart, text: str) -> redplot.Chart
```

Replaces the generated description that screen readers get. Pass an empty string to use the generated description again.

### Chart.x_axis

```blood
pub fn Chart.x_axis(move c: redplot.Chart, o: redplot.Axis = .{}) -> redplot.Chart
```

Sets the axis of the x values, which is on the left in a horizontal chart. A second call replaces the first.

### Chart.y_axis

```blood
pub fn Chart.y_axis(move c: redplot.Chart, o: redplot.Axis = .{}) -> redplot.Chart
```

Sets the axis of the y values. A second call replaces the first.

### Chart.z_axis

```blood
pub fn Chart.z_axis(move c: redplot.Chart, o: redplot.Axis = .{}) -> redplot.Chart
```

Sets the title, scale and number format for values that lie on neither axis: the colours of cells and the sizes of bubbles and slices. A second call replaces the first.

### Axis

```blood
pub struct Axis {
    pub title: str = "",
    pub min: Option<f64> = .None,
    pub max: Option<f64> = .None,
    pub ticks: u64 = 0,
    pub log: bool = false,
    pub utc_offset: i64 = 0,
    pub format: redplot.Format = .Plain,
    pub prefix: str = "",
    pub suffix: str = "",
    pub decimals: Option<u64> = .None,
    pub date_format: str = "",
}
```

The options of `x_axis`, `y_axis` and `z_axis`. One that the axis cannot use is ignored with a warning. See [Axes and dates](../guides/axes).

- `title`: a text beside the axis.
- `min`, `max`: the ends of the axis, which cannot cut off values. On a time axis they are seconds since 1970-01-01 UTC. If every x is a `Date`, use the midnight of a day as if it were UTC.
- `ticks`: about how many ticks to draw, up to 50. 0 leaves it to the chart.
- `log`: uses a logarithmic scale on a number axis whose layers do not start at zero. See [Logarithmic scale](../guides/axes#logarithmic-scale).
- `utc_offset`: the time zone of a time axis, in seconds east of UTC.
- `format`, `prefix`, `suffix`, `decimals`: how the axis writes numbers on its labels, in tooltips and in the description. The y axis also formats values on bars, except shares in a 100% stack. `decimals` fixes how many digits follow the decimal mark, up to 10. See [Numbers](../guides/axes#numbers).
- `date_format`: writes the dates of a time axis by a pattern such as `"%Y-%m-%d"`. See [Date formats](../guides/axes#date-formats).

### Format

```blood
pub enum Format { Plain, Percent, Compact }
```

`Plain` writes numbers as they are, `Percent` writes 0.25 as 25%, and `Compact` writes 1200 as 1.2k, with M, B and T for larger ones.

### Chart.numbers

```blood
pub fn Chart.numbers(move c: redplot.Chart, o: redplot.Numbers = .{}) -> redplot.Chart
```

Sets the marks in all numbers of the chart, such as `1.234,5` instead of `1,234.5`. See [Decimal comma and thousands](../guides/axes#decimal-comma-and-thousands).

### Numbers

```blood
pub struct Numbers {
    pub decimal_mark: str = ".",
    pub thousands_mark: str = ",",
}
```

The options of `numbers`.

- `decimal_mark`: the single character between the whole part and the decimals, not a digit or a minus sign.
- `thousands_mark`: the single character between thousands, different from `decimal_mark` and not a digit or a minus sign, or `""` for none.

### Chart.legend

```blood
pub fn Chart.legend(move c: redplot.Chart, show: bool) -> redplot.Chart
```

Shows or hides the legend, the example circles of a bubble chart and the colour strip of a heatmap. Without this call the legend is there when at least two layers have a name, and the circles or colour strip are always shown if they fit.

### Chart.sparkline

```blood
pub fn Chart.sparkline(move c: redplot.Chart) -> redplot.Chart
```

Draws a [sparkline](../guides/sparklines) with 4 pixels of space on each side unless you set `margins`. Keeps marks and references, hides axes, text and legend even after `legend(true)`, and leaves the y range unrounded. An empty chart says “No data”. The selection keeps its text but has no tooltip box.

### Chart.bar_values

```blood
pub fn Chart.bar_values(move c: redplot.Chart, o: redplot.BarValues = .{}) -> redplot.Chart
```

Writes [values on bars](../charts/bar#values-on-bars) throughout the chart. Without room for the values beyond the bars, it leaves all values out and adds a warning.

### BarValues

```blood
pub struct BarValues { pub stacks: redplot.StackValues = .All }
```

Controls which values appear on an ordinary stack. See [values on bars](../charts/bar#values-on-bars).

### StackValues

```blood
pub enum StackValues { All, Parts, Totals }
```

Use `.bar_values(stacks: .Totals)` for totals alone, `.Parts` for parts alone or `.All` (the default) for both. A 100% stack always shows shares.

### Chart.margins

```blood
pub fn Chart.margins(move c: redplot.Chart, o: redplot.Margins = .{}) -> redplot.Chart
```

Fixes the space around the plot. Labels that do not fit in it are cut off.

### Margins

```blood
pub struct Margins {
    pub top: Option<f64> = .None,
    pub right: Option<f64> = .None,
    pub bottom: Option<f64> = .None,
    pub left: Option<f64> = .None,
}
```

The options of `margins`, in pixels. A side left out fits its labels.

### Chart.y_line

```blood
pub fn Chart.y_line(move c: redplot.Chart, at: f64, o: redplot.ReferenceOptions = .{}) -> redplot.Chart
```

Draws a line across the chart at a value of the y axis, such as a goal. It widens the axis, has no tooltip, and is not in the legend. See [Reference lines](../guides/reference-lines).

### Chart.y_band

```blood
pub fn Chart.y_band(move c: redplot.Chart, from: f64, to: f64, o: redplot.ReferenceOptions = .{}) -> redplot.Chart
```

Shades the space between two values of the y axis. Otherwise like `y_line`.

### Chart.x_line

```blood
pub fn Chart.x_line<X: redplot.AxisValue>(move c: redplot.Chart, at: X, o: redplot.ReferenceOptions = .{}) -> redplot.Chart
```

Draws a line at a number, a time or a category of the x axis. A category that no row has is ignored with a warning. See [categories, numbers and dates](../guides/reference-lines#categories-numbers-and-dates).

### Chart.x_band

```blood
pub fn Chart.x_band<X: redplot.AxisValue>(move c: redplot.Chart, from: X, to: X, o: redplot.ReferenceOptions = .{}) -> redplot.Chart
```

Shades the space between two places on the x axis, categories included. Otherwise like `x_line`.

### ReferenceOptions

```blood
pub struct ReferenceOptions {
    pub label: str = "",
    pub color: Option<redplot.Rgba> = .None,
    pub dash: redplot.Dash = .Dashed,
}
```

The options of `y_line`, `y_band`, `x_line` and `x_band`.

- `label`: a text outside the plot beside the line or band.
- `color`: replaces the default colour (text colour for lines, muted for bands).
- `dash`: line pattern, `Dashed` unless set. Ignored by bands.

## Values

See [how x chooses the axis](../guides/axes#the-type-of-x-decides-the-axis) and [how optional y values leave gaps](../guides/missing-data#gaps).

### AxisValue

```blood
pub trait AxisValue { fn axis_pos(v: Self) -> redplot.Pos }

impl AxisValue for f64
impl AxisValue for i64
impl AxisValue for u64
impl AxisValue for i32
impl AxisValue for u32
impl AxisValue for str
impl AxisValue for std.time.Timestamp
impl AxisValue for std.time.Date
```

The types that x can have. The type decides whether the axis shows numbers, categories or times.

### Value

```blood
pub trait Value { fn value(v: Self) -> Option<f64> }

impl Value for f64
impl Value for i64
impl Value for u64
impl Value for i32
impl Value for u32
impl<V: redplot.Value> Value for Option<V>
```

The types that y and z can have. `.None`, NaN and infinite values leave a gap, and the last two also give a warning.

## SVG and HTML {#svg}

The [first SVG example](../get-started#your-first-svg-chart) writes the returned text to a file. [Publish as SVG or HTML](../guides/publishing-svg) shows how to embed it or add tooltips on a web page.

### Chart.svg

```blood
pub fn Chart.svg(c: redplot.Chart, w: f64, h: f64, style: redplot.Style, o: redplot.SvgOptions = .{}) -> str
```

Gives the chart as the text of an SVG file, `w` by `h` pixels.

### Chart.html

```blood
pub fn Chart.html(c: redplot.Chart, w: f64, h: f64, style: redplot.Style, o: redplot.SvgOptions = .{}) -> str
```

Gives the chart as a `<redplot-chart>` HTML fragment holding the same picture as `Chart.svg` together with its tooltip data. Needs `script` once on the page for hover, tap and arrow keys; without it, the picture stays. Charts with more than 2,000 reachable values, or wider or taller than 16,384 pixels, keep only the picture.

### script

```blood
pub fn script() -> str
```

Gives the JavaScript that activates every `<redplot-chart>` on a page. Save it as a file or put it in a `<script>` tag once per page.

### Scene.svg

```blood
pub fn Scene.svg(s: redplot.Scene, o: redplot.SceneSvgOptions = .{}) -> str
```

Gives a prepared scene as SVG. See [the export with warnings](../guides/missing-data#warnings) for an example.

### SvgOptions

```blood
pub struct SvgOptions {
    pub resize: bool = false,
    pub dark: Option<redplot.Style> = .None,
}
```

The options of `Chart.svg` and `Chart.html`.

- `resize`: with `true`, writes `width="100%"` with no `height` and keeps the `viewBox`, so the picture fills its container and its text grows and shrinks with it.
- `dark`: a second style for readers who prefer a dark page. It supplies colours and any effects missing from the first style. The file then holds [both looks](../guides/themes#one-svg-for-light-and-dark).

### SceneSvgOptions

```blood
pub struct SceneSvgOptions {
    pub resize: bool = false,
}
```

The options of `Scene.svg`. `resize` does the same as in `SvgOptions`. There is no `dark`, because a scene already has its colours.

## Styles

See [light and dark](../guides/themes#light-and-dark), [neon](../guides/themes#neon) and [theme settings in Blood and JSON](../guides/themes#a-theme-in-blood).

### Style

```blood
pub struct Style { priv ... }
```

The look of a chart. Get one from `light`, `dark`, `neon`, `themed` or `Theme.style`.

### light

```blood
pub fn light() -> redplot.Style
```

Gives dark text on a white page.

### dark

```blood
pub fn dark() -> redplot.Style
```

Gives white text on a dark grey page.

### neon

```blood
pub fn neon() -> redplot.Style
```

A dark look with glowing marks and faint scanlines. See [Neon](../guides/themes#neon).

### themed

```blood
pub fn themed(background: redplot.Rgba, text: redplot.Rgba) -> redplot.Style
```

Makes a style for a page with these two colours. Both count as opaque. See [Themes](../guides/themes).

### ThemeBase

```blood
pub enum ThemeBase { Light, Dark, Neon }
```

The starting style. In JSON use `"light"`, `"dark"` or `"neon"`.

### Theme

```blood
pub struct Theme {
    pub base: redplot.ThemeBase = .Light
    pub background: Option<redplot.Rgba> = .None
    pub text: Option<redplot.Rgba> = .None
    pub muted: Option<redplot.Rgba> = .None
    pub grid: Option<redplot.Rgba> = .None
    pub series: Vec<redplot.Rgba> = []
    pub font: str = ""
    pub line_width: Option<f64> = .None
    pub bar_radius: Option<f64> = .None
    pub area_opacity: Option<f64> = .None
    pub glow: Option<f64> = .None
    pub scanlines: Option<f64> = .None
}
```

Settings in Blood or JSON. See [Themes](../guides/themes#a-theme-in-json) for both examples. Missing fields take their defaults. JSON `null` is allowed only for an `Option`. Unknown or repeated keys and invalid values or syntax fail with `std.json.Bad`.

- `base` picks the starting style.
- `background`, `text` set the page and text colours. Giving either calls `themed` with the other colour from the base unless you give both.
- `muted`, `grid` override the resulting label and grid colours. Like `background` and `text`, they count as opaque.
- `series` replaces all series colours. An empty list keeps them. Translucent series colours mix with the background like layer colours.
- `font` sets the SVG font family. An empty string keeps the default.
- `line_width`, `bar_radius` set the line width and the most that corners are rounded, in pixels. Small bars get smaller corners. Width must be positive and radius at least zero. Both are limited to 10,000,000 pixels.
- `area_opacity` sets the fill of areas and range bands, limited to 0 through 1. A plain area fades from it to clear at zero.
- `glow` sets the strength of the glow and `scanlines` the opacity of the black lines, both from 0 to 1.

### Theme.style

```blood
pub fn Theme.style(t: redplot.Theme) -> redplot.Style
```

Makes a style for an SVG or a live chart. Invalid sizes and NaN leave the defaults in place.

### Style.background

```blood
pub fn Style.background(s: redplot.Style) -> redplot.Rgba
```

Gives the page colour, for painting the page around a live chart.

### Rgba

```blood
pub struct Rgba { pub r: u8, pub g: u8, pub b: u8, pub a: f32 = 1.0 }

impl std.Json for redplot.Rgba
```

A colour as in CSS: red, green and blue from 0 to 255, and opacity from 0 to 1. Without `a` it is opaque. JSON uses only `"#rrggbb"`. Encoding drops opacity and decoding gives an opaque colour.

## Scenes and selections

A scene is a chart laid out in pixels. [Export with warnings](../guides/missing-data#warnings) shows how to make one with `estimate` and write it as SVG. [Tooltips and clicks](../guides/tooltips-and-clicks) shows how to read selections and row numbers.

### Chart.scene

```blood
pub fn Chart.scene(c: redplot.Chart, w: f64, h: f64, style: redplot.Style, measure: (str, f64, bool) -> f64, o: redplot.SceneOptions = .{}) -> redplot.Scene
```

Lays the chart out. A size that is negative, NaN or infinite counts as 0. `measure` gives the width of a text from its size and whether it is bold. Pass `redplot.estimate` if you have no fonts.

### SceneOptions

```blood
pub struct SceneOptions { pub highlight: Option<redplot.Selection> = .None }
```

The default draws every series in full colour. Pass a selection from the same chart to keep its series in full colour and fade the others. With this option, put the measuring function inside the parentheses before `highlight`.

### estimate

```blood
pub fn estimate(text: str, size: f64, bold: bool) -> f64
```

Estimates the width of a text without a font.

### Scene

```blood
pub struct Scene {
    pub w: f64
    pub h: f64
    pub shapes: Vec<redplot.Shape>
    pub warnings: Vec<str>
}
```

A chart laid out in pixels.

- `w`, `h`: its size.
- `shapes`: everything to draw, from back to front. Experimental until 1.0.
- `warnings`: what was skipped or ignored. See [Warnings](../guides/missing-data#warnings).

### Glow

```blood
pub struct Glow { pub opacity: f64, pub reach: f64 }
```

The opacity of the glow at the edge of a mark and the distance in pixels where it becomes clear. Experimental until 1.0.

### Scene.glow

```blood
pub fn Scene.glow(s: redplot.Scene, i: u64) -> Option<redplot.Glow>
```

Gives the glow to draw behind `shapes[i]`, or `.None` if the shape has no glow or the index is outside the scene. Experimental until 1.0.

### Scene.description

```blood
pub fn Scene.description(s: redplot.Scene) -> str
```

Gives the chart's description in words, generated or your own.

### Selection

```blood
pub struct Selection { pub layer: u64, pub target: u64 }
```

One selected value. Both the layer and target indices start at zero. Use `Scene.rows` to get to your record.

### Scene.rows

```blood
pub fn Scene.rows(s: redplot.Scene, sel: redplot.Selection) -> Vec<u64>
```

Gives the zero-based indices of the selected rows in the records you gave to the layer: several when they share a bin, a box, a pie slice, or one part of a group or stack. It is empty when the selection no longer exists.

### Scene.can_highlight

```blood
pub fn Scene.can_highlight(s: redplot.Scene, sel: redplot.Selection) -> bool
```

Returns true if the selection exists and the scene has another series, even if that series has no visible marks. A range band and a line with the same name count as one series. In your own renderer, check `scene.can_highlight(sel)` before laying out a highlighted scene with `highlight: .Some(sel)`. For Blood UI, see [Highlight a series](../guides/tooltips-and-clicks#highlight-a-series).

### Scene.pick

```blood
pub fn Scene.pick(s: redplot.Scene, x: f64, y: f64) -> Option<redplot.Selection>
```

Finds the value that belongs to a pixel, as the pointer does in a live chart.

### Scene.step

```blood
pub fn Scene.step(s: redplot.Scene, from: Option<redplot.Selection>, a: redplot.Arrow) -> Option<redplot.Selection>
```

Gives the selection after an arrow key. See [Keyboard](../guides/keyboard).

### Arrow

```blood
pub enum Arrow { Left, Right, Up, Down }
```

An arrow key, for `Scene.step`.

### Scene.hover

```blood
pub fn Scene.hover(s: redplot.Scene, sel: redplot.Selection) -> Option<redplot.Hover>
```

Gives what a selection looks like: the stripe, dot and tooltip, and paler bars or slices beside the picked one. `.None` when it no longer exists.

### Hover

```blood
pub struct Hover { pub under: Vec<redplot.Shape>, pub over: Vec<redplot.Shape>, pub text: str, pub changed: Vec<(u64, redplot.Shape)> = [] }
```

What a selection adds to the chart: shapes to draw behind it, shapes to draw in front of it, the values in words, and the places in `Scene.shapes` that get another shape, such as a paler bar.

## Custom layers

Experimental until 1.0. The guide is [Custom layers](../guides/custom-layers).

### Layer

```blood
pub struct Layer { priv ... }
```

One series: its marks, and what can be selected in it.

### layer

```blood
pub fn layer(
    name: str, pick: redplot.Pick, move marks: Vec<redplot.Mark>, move targets: Vec<redplot.Target>) -> redplot.Layer
```

Makes a layer from marks and targets.

### Chart.add

```blood
pub fn Chart.add(move c: redplot.Chart, move l: redplot.Layer) -> redplot.Chart
```

Adds a layer to a chart.

### Layer.place

```blood
pub fn Layer.place(move l: redplot.Layer, p: redplot.Place) -> redplot.Layer
```

Puts the layer's bars or areas beside or on top of those of other layers. A layer that cannot be placed ignores it with a warning. See [Place](../guides/custom-layers#place).

### Layer.color

```blood
pub fn Layer.color(move l: redplot.Layer, c: redplot.Rgba) -> redplot.Layer
```

Replaces the colour that the layer would take from the style.

### Layer.dash

```blood
pub fn Layer.dash(move l: redplot.Layer, d: redplot.Dash) -> redplot.Layer
```

Sets the pattern of the layer's lines and area edges. A layer without any ignores it with a warning.

### Layer.step

```blood
pub fn Layer.step(move l: redplot.Layer) -> redplot.Layer
```

Draws the layer's lines and area edges as steps: a value holds until the next x, or between categories until halfway to the next one. A layer without any ignores it with a warning.

### Layer.marker

```blood
pub fn Layer.marker(move l: redplot.Layer, m: redplot.Marker) -> redplot.Layer
```

Sets the shape of the layer's dots, also of a lone value in a line or an area. A layer with only boxes, cells or slices ignores it with a warning.

### Layer.horizontal

```blood
pub fn Layer.horizontal(move l: redplot.Layer) -> redplot.Layer
```

Runs the x values down the left side, if this is the chart's first layer and no layer is a heatmap.

### Layer.warn

```blood
pub fn Layer.warn(move l: redplot.Layer, text: str) -> redplot.Layer
```

Adds a text to `Scene.warnings`, after the layer's name.

### Pick

```blood
pub enum Pick { SharedX, Nearest, Inside }
```

How the pointer finds targets: by x only, by the distance in both directions, or by the cell, slice or box under the pointer.

### Target

```blood
pub struct Target { pub at: redplot.At, pub row: u64, priv ... }
```

A place that can be selected, and the number of its row in your records. Make it with the functions below.

### Target.new

```blood
pub fn Target.new(move at: redplot.At, row: u64) -> redplot.Target
```

Makes a target at one point.

### Target.box

```blood
pub fn Target.box(
    move x0: redplot.Pos, move x1: redplot.Pos, move y0: redplot.Pos, move y1: redplot.Pos, move rows: Vec<u64>) -> redplot.Target
```

Makes a target that covers a box and stands for any number of rows. See [Targets](../guides/custom-layers#targets).

### Target.z

```blood
pub fn Target.z(move t: redplot.Target, z: redplot.Pos) -> redplot.Target
```

Gives the target the value that its cell or bubble shows.

### Target.values

```blood
pub fn Target.values(move t: redplot.Target, move named: Vec<(str, f64)>) -> redplot.Target
```

Lists these numbers in the tooltip, each with its name, in place of the value at the target's dot.

### Mark

```blood
pub enum Mark {
    Box { x0: redplot.Pos, x1: redplot.Pos, y0: redplot.Pos, y1: redplot.Pos }
    Path { pts: Vec<redplot.At> }
    Area { upper: Vec<redplot.At>, lower: Vec<redplot.At>, both: bool }
    Point { at: redplot.At }
    Bubble { at: redplot.At, z: redplot.Pos }
    Cell { at: redplot.At, z: redplot.Pos }
    Slice { z: redplot.Pos, hole: f64 }
    Quartiles { x: redplot.Pos, five: [f64; 5] }
}
```

One thing to draw, placed on the axes. The [marks table](../guides/custom-layers#marks) shows which constructor to use.

### Mark.box

```blood
pub fn Mark.box(move x0: redplot.Pos, move x1: redplot.Pos, move y0: redplot.Pos, move y1: redplot.Pos) -> redplot.Mark
```

Makes a filled box between two x and two y positions.

### Mark.path

```blood
pub fn Mark.path(move pts: Vec<redplot.At>) -> redplot.Mark
```

Makes a line through points.

### Mark.area

```blood
pub fn Mark.area(move upper: Vec<redplot.At>, move lower: Vec<redplot.At>) -> redplot.Mark
```

Makes a filled band with a line along `upper`. The nth points of both lists must have the same x, or they are skipped with a warning.

### Mark.band

```blood
pub fn Mark.band(move upper: Vec<redplot.At>, move lower: Vec<redplot.At>) -> redplot.Mark
```

Like `Mark.area`, with a thin line along both edges.

### Mark.point

```blood
pub fn Mark.point(move at: redplot.At) -> redplot.Mark
```

Makes a dot.

### Mark.bubble

```blood
pub fn Mark.bubble(move at: redplot.At, move z: redplot.Pos) -> redplot.Mark
```

Makes a circle whose area shows `z`.

### Mark.cell

```blood
pub fn Mark.cell(move at: redplot.At, move z: redplot.Pos) -> redplot.Mark
```

Makes a cell of a grid whose colour shows `z`.

### Mark.slice

```blood
pub fn Mark.slice(move z: redplot.Pos, hole: f64 = 0.0) -> redplot.Mark
```

Makes a slice of a circle whose angle shows `z`.

### Mark.quartiles

```blood
pub fn Mark.quartiles(move x: redplot.Pos, five: [f64; 5]) -> redplot.Mark
```

Makes a box from the second to the fourth of `five` numbers, with a line at the third and whiskers out to the first and the last. A layer that holds one can only hold others and points, and stands beside other grouped layers.

### At

```blood
pub struct At { pub x: redplot.Pos, pub y: redplot.Pos }
```

A point on the axes.

### At.new

```blood
pub fn At.new(move x: redplot.Pos, move y: redplot.Pos) -> redplot.At
```

Makes a point from two positions.

### Pos

```blood
pub enum Pos { Num(f64), Time(f64), Day(f64), Cat { name: str, shift: f64 }, Missing }
```

A position on one axis. Make it with the functions below.

### Pos.num

```blood
pub fn Pos.num(n: f64) -> redplot.Pos
```

Makes a number.

### Pos.time

```blood
pub fn Pos.time(secs: f64) -> redplot.Pos
```

Makes a moment from seconds since 1970-01-01 UTC.

### Pos.day

```blood
pub fn Pos.day(date: std.time.Date) -> redplot.Pos
```

Makes a calendar day, which `utc_offset` does not move.

### Pos.cat

```blood
pub fn Pos.cat(name: str, shift: f64) -> redplot.Pos
```

Makes a category. `shift` moves within its band, from -0.5 to 0.5.

### Pos.missing

```blood
pub fn Pos.missing() -> redplot.Pos
```

Makes the y of a row without a value, which keeps its place on the x axis but draws nothing and cannot be selected.

## Shapes

These types describe the shapes in a scene, in pixels. Draw them in order for [your own renderer](../guides/custom-layers#your-own-renderer), or append shapes before SVG export. Experimental until 1.0.

### Shape

```blood
pub enum Shape {
    Rect { x: f64, y: f64, w: f64, h: f64, fill: redplot.Rgba, radius: f64, border: f64, border_ink: redplot.Rgba }
    Path { pts: Vec<redplot.Pt>, ink: redplot.Rgba, width: f64, dash: Vec<f64> }
    Area { upper: Vec<redplot.Pt>, lower: Vec<redplot.Pt>, fill: redplot.Rgba, fade: Option<(redplot.Pt, redplot.Pt)> = .None }
    Text { x: f64, y: f64, text: str, size: f64, bold: bool, ink: redplot.Rgba, align: redplot.Align }
}
```

One shape with its final colours and sizes. Make it with the functions below. A path's `dash` holds the lengths to draw and to leave out in turn. With `fade`, an area's fill grows from clear at the second point to full at the first, and the same way on the other side.

### Shape.rect

```blood
pub fn Shape.rect(x: f64, y: f64, w: f64, h: f64, fill: redplot.Rgba, o: redplot.RectOptions = .{}) -> redplot.Shape
```

Makes a filled rectangle. See the source note background in [Your own renderer](../guides/custom-layers#your-own-renderer).

### RectOptions

```blood
pub struct RectOptions { pub radius: f64 = 0.0, pub border: f64 = 0.0, pub border_ink: Option<redplot.Rgba> = .None }
```

The options of `Shape.rect`: the corner radius, the border's width and its colour, which is `fill` if left out.

### Shape.path

```blood
pub fn Shape.path(move pts: Vec<redplot.Pt>, ink: redplot.Rgba, width: f64) -> redplot.Shape
```

Makes a solid line.

### Shape.area

```blood
pub fn Shape.area(move upper: Vec<redplot.Pt>, move lower: Vec<redplot.Pt>, fill: redplot.Rgba) -> redplot.Shape
```

Makes a filled band between two edges with the same number of points. The nth points of both must have the same x, or the same y in a horizontal chart, and they must run one way. Only the slices of a pie, which redplot makes itself, do neither.

### Shape.text

```blood
pub fn Shape.text(x: f64, y: f64, text: str, size: f64, ink: redplot.Rgba, o: redplot.TextOptions = .{}) -> redplot.Shape
```

Makes a line of text. `y` is the middle of the line.

### TextOptions

```blood
pub struct TextOptions { pub bold: bool = false, pub align: redplot.Align = .Left }
```

The options of `Shape.text`: whether it is bold, and what `x` means.

### Align

```blood
pub enum Align { Left, Center, Right }
```

Whether `x` is the left end, the centre or the right end of a text.

### Pt

```blood
pub struct Pt { pub x: f64, pub y: f64 }
```

A point in pixels, from the top left corner.
