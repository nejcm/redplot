---
description: Plot two numeric variables with distinct series markers and trend combinations in Blood using redplot scatter charts.
---

# Scatter

`.scatter` draws a dot for each row.

<Chart name="scatter" alt="Dots of trip time by distance, for bus and bicycle" />

<<< ../../demo/src/gallery.blood#scatter

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, for [many series from one table](./combined#one-table-many-series) | one series |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `marker` | `.Circle`, `.Square`, `.Ring` (hollow circle) or `.Frame` (hollow square) | `.Auto`: a shape no earlier scatter or bubble layer has, the first one circles |
| `error_bar` | The two ends of an [error bar](./error-bars) for each row | none |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

Dots have no lines, so `step` and `dash` are ignored with a [warning](../guides/missing-data#warnings).

<<< ../../demo/src/docs.blood#scatter-marker

## Good to know

- The pointer selects the nearest dot in both directions, and the tooltip shows only that one.
- Neither axis has to include zero.
- All dots have the same size. For circles sized by a third number, see [Bubble](./bubble).
- Either axis can use a [logarithmic scale](../guides/axes#logarithmic-scale) with `log: true`.

## Check before you publish

- Dots do not hide each other. If many share a spot, use a [heatmap](./heatmap) of counts.
- Both axes have a title with the unit.

## Reference

API: [`Chart.scatter`](../api/redplot#chart-scatter). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
