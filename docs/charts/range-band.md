---
description: Shade intervals and forecast uncertainty bands between two y values in Blood with redplot range_band layers.
---

# Range band

`.range_band` fills the space between two values, with a thin line along both edges, such as a forecast with its uncertainty.

<Chart name="range-band" alt="A violet range band around a forecast line over ten months" />

<<< ../../demo/src/gallery.blood#range-band

It takes three functions: x, the lower value and the upper value. When a band and another layer share a name, as `"Forecast"` does above, they share a colour and one legend entry that shows both keys.

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, for [many series from one table](./combined#one-table-many-series) | one series |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `dash` | How both edges are broken up: `.Solid`, `.Dashed`, `.Dotted` or `.DashDot` | `.Auto`: a pattern no earlier band has, the first one solid |
| `marker` | The shape of lone dots, where a value has a gap on both sides | a circle |
| `step` | Steps along both edges, as in a [stepped line](./line#steps) | `false` |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

Range bands always overlap, so `place` other than `.Overlaid` is ignored with a [warning](../guides/missing-data#warnings).

A colour and dash of your own:

<<< ../../demo/src/docs.blood#range-band-style

## Good to know

- Bands and lines count their dashes apart, so a band and its line are both solid, and with `by` each pair shares its colour, dash and legend entry.
- The fill is equally strong everywhere. It does not fade as a plain [area](./area) does.
- The y axis does not have to include zero.
- A missing `from` or `to` splits the band. A single point between gaps shows both ends as dots.
- `from` may be above `to`. The tooltip keeps the order you give them, as in `48.4 to 66.2`, or one value if both read the same, and the hover dot sits on `to`. If every point of a band starts at zero, it shows only `to`.
- Over bars, the band's lines get the same outline in the page's colour as other lines.

## Check before you publish

- The title or the series name says what the band means, such as a 95% confidence interval or the lowest and highest.

## Reference

API: [`Chart.range_band`](../api/redplot#chart-range-band). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
