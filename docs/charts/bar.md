# Bar

`.bar` draws a bar from zero to y for each row.

<Chart name="bar" alt="Vertical bars of monthly revenue, January to August" />

<<< ../../demo/src/gallery.blood#bar

## Options

Options are labels after the functions, such as `name: "Revenue"`.

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, for [many series from one table](./combined#one-table-many-series) | one series |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

<<< ../../demo/src/docs.blood#bar-color

Bars have no lines or dots, so `dash` and `marker` are ignored with a [warning](../guides/missing-data#warnings).

## Good to know

- The y axis always includes zero.
- Categories appear in the order in which they first occur.
- Two bar layers overlap, and only colour tells them apart. Grouped and stacked bars are not available yet.
- With numbers or dates as x, bars are as wide as the smallest gap between two of them allows.
