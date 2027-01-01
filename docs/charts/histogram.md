---
description: Visualise continuous distributions with automatic or fixed-width bins in Blood using redplot histogram charts.
---

# Histogram

`.histogram` counts how many rows have a value in each of a series of equal ranges, called bins. It shows how values are spread.

<Chart name="histogram" alt="A histogram of ride duration, with the busiest bin from 30 to 35 minutes" />

<<< ../../demo/src/gallery.blood#histogram

It takes one function, which gives the value of a row. The chart does the counting.

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `bin_width` | How much of the axis one bin covers | a round width that suits the number of rows |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `horizontal` | Runs the values down the left side; the first layer decides for the whole chart | `false` |

A colour of your own:

<<< ../../demo/src/docs.blood#histogram-color

## Bins

- A bin includes its lower edge but not its upper one, so 30 belongs to `30 to 35`, not to `25 to 30`.
- Edges are multiples of the width, so the bins of two histograms with the same `bin_width` line up.
- Without a `bin_width`, bins of whole numbers are at least 1 wide.
- A bar is up to 1 px narrower than its bin on each side, so that neighbours stand apart. Under 4 px a bin gives up a quarter of its width on each side.
- A bin without rows is not drawn, and cannot be selected.
- Leave `bin_width` out or use `0.0` to let the chart choose. A nonzero width that is negative or unusable, makes more than 10,000 bins, or is too small or too large for the values is ignored with a [warning](../guides/missing-data#warnings).

## Dates

Values are numbers. To count the rows of each day, draw [bars](./bar) and let every row count as 1. With `.Grouped`, rows at the same x are added up:

<<< ../../demo/src/docs.blood#count-days

## Good to know

- [`.bar_values()`](./bar#values-on-bars) writes the count beyond the end of each bar.
- The tooltip shows the edges of the bin and its count. A [click](../guides/tooltips-and-clicks#clicks) gives all of its rows.
- A row without a value is not counted. The same goes for NaN and infinite values, with a warning.
- The axis of the values is `x_axis`, and that of the counts `y_axis`.
- Lines, areas, dots and bars with numbers as x can share the chart.
- Two histograms in one chart overlap, and only colour tells them apart.

## Check before you publish

- `bin_width` is set if the chart will be compared with another, or drawn again with new data. Without it, the width can change with the data.
- The `x_axis` title says what is measured, with its unit.

## Reference

API: [`Chart.histogram`](../api/redplot#chart-histogram). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
