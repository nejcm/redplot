---
description: Build line and step charts in Blood with redplot across numeric, category and time axes with dashes, markers and missing-value gaps.
---

# Line

`.line` connects the rows in the order you give them.

<Chart name="line" alt="Two lines, visitors and members per day" />

<<< ../../demo/src/gallery.blood#line

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, for [many series from one table](./combined#one-table-many-series) | one series |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `dash` | `.Solid`, `.Dashed`, `.Dotted` or `.DashDot` | `.Auto`: a pattern no earlier layer has, the first one solid |
| `marker` | The shape of a lone dot, which is a value with a gap on both sides | a circle |
| `step` | [Steps](#steps) instead of slanted lines | `false` |
| `error_bar` | The two ends of an [error bar](./error-bars) for each row | none |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

<<< ../../demo/src/docs.blood#line-dash

## Steps

With `step: true` a value holds until the next x, then jumps to the next value. Use it for something that changes at once, such as a price or a setting:

<Chart name="line-step" alt="A stepped line of the electricity price through the day" />

<<< ../../demo/src/gallery.blood#line-step

- Between categories, the change is halfway from one to the next.
- A missing value ends the line at the last x that has one.
- Hovering shows the nearest point. Past the middle of a flat part, that is the next one.
- To hold the last value longer, add a row where it ends, like the one at 24 here.

## Good to know

- Rows are not sorted. Sort them by x first, unless the line should run back and forth.
- A missing value [breaks the line](../guides/missing-data).
- The y axis does not have to include zero. Set `min: .Some(0.0)` on [the y axis](../guides/axes#titles-ends-and-ticks) if it should.
- Every line gets its own dash, so that colour is not the only difference. The patterns repeat after four lines.
- A long line is drawn with fewer points, but keeps its highest and lowest ones. The tooltip still finds every row.
- To mark a threshold, a range or an event across the chart, see [Reference lines](../guides/reference-lines).
- Either axis can use a [logarithmic scale](../guides/axes#logarithmic-scale) with `log: true`.
- On a time axis, set `date_format` on [the x axis](../guides/axes#date-formats) to choose how dates are written.

## Check before you publish

- The rows are sorted by x.
- If how high a value is matters, and not only how it changes, the y axis starts at zero.
- There are no more than about four lines.

## Reference

API: [`Chart.line`](../api/redplot#chart-line). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
