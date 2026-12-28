# Area

`.area` fills the space between zero and y, with a line along the values.

<Chart name="area" alt="A filled area of signups per week" />

<<< ../../demo/src/gallery.blood#area

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, for [many series from one table](./combined#one-table-many-series) | one series |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `dash` | How the line along the values is broken up: `.Solid`, `.Dashed`, `.Dotted` or `.DashDot` | `.Auto`: a pattern no earlier layer has, the first one solid |
| `marker` | The shape of a lone dot, which is a value with a gap on both sides | a circle |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

<<< ../../demo/src/docs.blood#area-line

## Good to know

- The y axis always includes zero.
- Rows are connected in the order you give them, and a missing value leaves a gap.
- Areas overlap and are translucent, so you can see one through another. Stacked areas are not available yet.
