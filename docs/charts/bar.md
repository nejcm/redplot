---
description: Create vertical, grouped, stacked, 100% stacked and waterfall bar charts in Blood with redplot, including value labels and tooltips.
---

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
| `place` | How the bars of several layers share the chart: [`.Grouped`](#side-by-side), [`.Stacked`](#stacked) or [`.Percent`](#shares-of-100) | `.Overlaid`: over each other |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `error_bar` | The two ends of an [error bar](./error-bars) for each row, except on stacked and 100% bars | none |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

<<< ../../demo/src/docs.blood#bar-color

Bars have no lines or dots, so `step`, `dash` and `marker` are ignored with a [warning](../guides/missing-data#warnings).

## Side by side

With `place: .Grouped` on each layer, every layer gets an equal part of the bar's width:

<Chart name="bar-grouped" alt="Planned and spent budget side by side for each quarter" />

<<< ../../demo/src/gallery.blood#bar-grouped

The order of the layers is the order in the group, the legend and the tooltip. A layer without a bar at some x leaves its space empty.

## Stacked

With `place: .Stacked`, the bars at one x stand on top of each other, and the whole bar shows their sum. Here [`by`](./combined#one-table-many-series) makes a layer for each shop, and a line shows the plan at its own values:

<Chart name="bar-stacked" alt="Monthly revenue of four shops on top of each other, with a line for the plan" />

This uses `ShopSale` and `shop_sales()` from [many series from one table](./combined#one-table-many-series):

<<< ../../demo/src/gallery.blood#bar-stacked

Negative values go down from zero, apart from the positive ones.

## Shares of 100%

With `place: .Percent`, every bar is a stack of the same height, and each part shows its share:

<Chart name="bar-percent" alt="Each shop's share of the monthly revenue, adding up to 100% in every month" />

<<< ../../demo/src/gallery.blood#bar-percent

- The y axis shows percent, and the tooltip gives the value and its share: `$1180 (40%)`. The number format of `y_axis` applies to the value.
- A share is the value divided by the sum at that x, in which negative values count without their minus sign. So the parts can also run from -40% to 60%.
- Everything else in such a chart is a share as well, such as lines, dots, and overlaid or grouped bars: 0.5 is at 50%. So are `min` and `max` of `y_axis`: 1.0 is 100%.
- The axis starts at 0% and runs up to 100% for positive parts, and down to -100% for negative ones. Lines, dots and other bars only make it longer where they need it.

## Groups and stacks

- Several rows of one series at the same x make one bar with their sum, and a [click](../guides/tooltips-and-clicks#clicks) gives all of their rows.
- A missing value adds nothing, and its row is not among them.
- The name of each series is written once, on or beside its first bar with enough room, so that the bars can be told apart without colour.
- Groups and stacks can share a chart. The whole stack then takes one place in each group.
- A chart has one kind of stack: the first layer with `.Stacked` or `.Percent` decides for the others.

## Values on bars

Call `.bar_values()` once for the whole chart. The numbers use the same format as the tooltip.

<Chart name="bar-values" alt="Revenue inside each shop’s part of a bar, with the monthly total above it" />

<<< ../../demo/src/gallery.blood#bar-values

- The value goes beyond the end of the bar, past any error cap. Zero goes on the positive side. This works for groups, horizontal bars and histograms too.
- A [range bar](./range-bar) shows both ends. Only the `to` end gets a value if both ends read the same after formatting or every bar in the layer starts at zero.
- By default (`stacks: .All`), a stack shows each value inside its part and the total beyond the bar. Positive and negative parts have separate totals. Choose `stacks: .Parts` for parts alone or `stacks: .Totals` for totals alone.
- A 100% stack always shows signed shares to the nearest tenth of a percent, without totals. The `stacks` option has no effect outside ordinary stacks.

A part too small for its value stays blank. The series name goes before the first value with room for both. With `.Totals`, names stay where they were. In a group the name stays inside a bar or is left out.

The axis grows to make room, even past a limit you set. The chart leaves out all values and tells you why in `warnings` if bars overlap, if a value beyond a bar does not fit or if no value fits at all. Try `.Totals` for a crowded stack, or shorten numbers with `format: .Compact` or fewer `decimals` on `y_axis`.

A chart with only other kinds of marks warns that it has no bars. An empty chart or a sparkline ignores the call without a warning.

## Good to know

- The y axis always includes zero. For bars that start elsewhere, see [Range bar](./range-bar).
- A fifth of the space for each x stays free between bars, and three tenths between groups. Bars in a group and parts of a stack are 2 pixels apart.
- All four corners are round, by 5 pixels at most. Small bars get smaller corners and keep their true height. Change it with [`bar_radius`](../guides/themes#a-theme-in-json).
- Categories appear in the order in which they first occur.
- Without `place`, two bar layers overlap, and only colour tells them apart.
- With numbers or dates as x, bars are as wide as the smallest gap between two of them allows.
- To mark a goal, a range or an event across the chart, see [Reference lines](../guides/reference-lines).

## Check before you publish

- The categories are in an order that helps, such as [largest first](../guides/sorting-and-other#largest-first).
- Layers that should be compared use `place`, so that none hides another.
- With shares of 100%, the totals are gone. Show them elsewhere if they differ a lot.

## Reference

API: [`Chart.bar`](../api/redplot#chart-bar). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
