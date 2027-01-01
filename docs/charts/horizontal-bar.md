---
description: Draw horizontal, grouped and stacked bar charts in Blood with redplot for long category labels and ranked comparisons.
---

# Horizontal bar

Add `horizontal: true` to a bar layer. The x values then run down the left side, the first one at the top.

<Chart name="bar-horizontal" alt="Horizontal bars of support tickets by topic" />

<<< ../../demo/src/gallery.blood#bar-horizontal

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, for [many series from one table](./combined#one-table-many-series) | one series |
| `place` | How the bars of several layers share the chart: `.Grouped`, `.Stacked` or `.Percent`, as for [upright bars](./bar#side-by-side) | `.Overlaid`: over each other |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `error_bar` | The two ends of an [error bar](./error-bars) for each row, except on stacked and 100% bars | none |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

A colour of your own:

<<< ../../demo/src/docs.blood#horizontal-color

## Good to know

- [`.bar_values()`](./bar#values-on-bars) writes positive values to the right of each bar and negative ones to the left.
- x and y keep their meaning: x is still the topic and y the number of tickets. So `x_axis` sets the axis on the left, and `y_axis` the one at the bottom.
- The first layer decides the direction, and later layers follow it. A horizontal layer added to a vertical chart is drawn vertically, with a [warning](../guides/missing-data#warnings).
- The bars of a group run downwards in the order of the layers, and those of a stack to the right.
- Range bars, histograms, box plots, lines, areas, range bands, dots and bubbles take `horizontal: true` as well.
- Names on the left take at most half of the chart's width. The start of a longer one is cut off.

## Check before you publish

- The rows are [sorted](../guides/sorting-and-other#largest-first), unless the categories have an order of their own.
- No name is cut off at the left.

## Reference

API: [`Chart.bar`](../api/redplot#chart-bar). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
