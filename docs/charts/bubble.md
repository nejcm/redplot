---
description: Draw area-scaled bubble charts with automatic size legends in Blood using redplot.
---

# Bubble

`.bubble` draws a circle for each row, whose area shows a third number.

<Chart name="bubble" alt="Circles of income against life expectancy for Asia, Europe and Africa, sized by population" />

<<< ../../demo/src/gallery.blood#bubble

It takes three functions, for x, y and size. Use [`z_axis`](../guides/axes#values-off-the-axes) to give the sizes a title, a format, a unit or a common `max`.

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, for [many series from one table](./combined#one-table-many-series) | one series |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `marker` | `.Circle`, `.Square`, `.Ring` (hollow circle) or `.Frame` (hollow square); squares have the same area as their circle | `.Auto`: a shape no earlier scatter or bubble layer has, the first one circles |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

Bubbles have no lines and do not stack, so `place`, `step` and `dash` are ignored with a [warning](../guides/missing-data#warnings).

A colour and shape of your own:

<<< ../../demo/src/docs.blood#bubble-style

## Reading the sizes

Above the plot, up to three hollow grey circles show what an area means, each with its value: `People ○ 50M ○ 200M ○ 1000M`. An example circle is exactly as large as a bubble of that value. The values are the largest size in the data, a fifth of it and a twenty-fifth of it, each rounded down to 1, 2 or 5 times a power of ten.

Examples too small to tell from the smallest dot are left out, and so are those that `decimals` would round, unless that leaves none. A narrow chart leaves out the small ones first. If there is no room for any, the row is gone and the chart has a [warning](../guides/missing-data#warnings).

## Good to know

- Area is in proportion to the size. The largest circle has a radius of 24 px or 8% of the shorter side of the chart, whichever is smaller, and on a category axis a circle is no wider than its category.
- No circle has a radius below 2.5 px, so small and zero values stay visible and selectable.
- Set `z_axis(max: .Some(...))` to keep circle sizes comparable between charts.
- A missing size (`.None`) draws nothing and gives no warning. A negative size is skipped with a warning and does not stretch the axes.
- Circles are drawn largest first across all bubble layers. A thin ring keeps overlapping filled shapes apart. The ring matches the page in light and dark themes. In neon it blends the colours of the bubble and the page.
- The pointer picks the smallest circle under it, and otherwise the one whose edge is nearest. The tooltip shows both y and the size.
- `.legend(false)` also hides the example circles.
- Either x or y can use a [logarithmic scale](../guides/axes#logarithmic-scale) with `log: true` (`z_axis` cannot).

## Check before you publish

- The reader only has to see which is much larger. Areas are hard to compare closely.
- Charts that are read side by side have the same `z_axis(max: ...)`.

## Reference

API: [`Chart.bubble`](../api/redplot#chart-bubble). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
