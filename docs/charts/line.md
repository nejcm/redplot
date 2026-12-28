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
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

<<< ../../demo/src/docs.blood#line-dash

## Good to know

- Rows are not sorted. Sort them by x first, unless the line should run back and forth.
- A missing value [breaks the line](../guides/missing-data).
- The y axis does not have to include zero. Set `min: .Some(0.0)` on [the y axis](../guides/axes#titles-ends-and-ticks) if it should.
- Every line gets its own dash, so that colour is not the only difference. The patterns repeat after four lines.
- A long line is drawn with fewer points, but keeps its highest and lowest ones. The tooltip still finds every row.
