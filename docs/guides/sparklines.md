---
description: Create compact inline sparkline charts sized for tables and dashboards in Blood with redplot.
---

# Sparklines

Use `.sparkline()` to fit a chart in a table cell. Here the line shows twelve weeks of sales against a goal of 50. The bars show the change from the week before.

| Region | Sales | Weekly change | Latest sales |
| --- | --- | --- | ---: |
| North | ![Sales climb from 31 to 58 and pass the goal](../../gallery/spark-north-sales.svg) | ![Mostly gains with four small dips](../../gallery/spark-north-change.svg) | 58 |
| South | ![Sales fall from 57 to 34, below the goal](../../gallery/spark-south-sales.svg) | ![Losses outweigh short recoveries](../../gallery/spark-south-change.svg) | 34 |
| West | ![Sales dip to 32 and recover to 52](../../gallery/spark-west-sales.svg) | ![Early losses give way to steady gains](../../gallery/spark-west-change.svg) | 52 |

<style scoped>
table img { min-width: 100px }
</style>

<<< ../../demo/src/gallery.blood#sparkline

<<< ../../demo/src/gallery.blood#spark-change

The file follows the [light or dark setting](./themes#one-svg-for-light-and-dark). Each picture has its own background, so it shows as a box on a coloured or striped row. A missing value leaves a gap.

The goal line stays, as do reference bands. There are no axes, grid, labels, title or legend, even with `.legend(true)`. Sparklines ignore [`.bar_values()`](../charts/bar#values-on-bars) without a warning. An empty chart says “No data”. The title and description still reach screen readers.

## Compare rows

By default the smallest and largest values sit 4 pixels from the bottom and top. The range does not round out to whole steps. Values in between follow the same proportion, in logarithms on a log axis. A flat line sits in the middle. Bars and areas include zero. The left and right margins are also 4 pixels. Use `.margins` to change them.

A small change can look as large as a big one in the next row. Give every chart in a column the same `min` and `max`, as above. Pick limits that include all the values, since limits can widen the range but cannot cut it short. The change column runs from −8 to 8.

Give pies and charts with [error bars](../charts/error-bars) more than 24 pixels of height.

## Show the picked value

In a [live chart](./tooltips-and-clicks), the pointer and arrow keys mark the selection. Bars and slices beside the picked one turn paler. A tooltip box would cover the chart, so show the words beside it. Screen readers still get them, and a click gives the same rows as usual.

Keep the selection from `.Hover` in `s.hover`, as in [Tooltips and clicks](./tooltips-and-clicks). In `draw`, use `sales_text(s)` for the text beside the chart.

<<< ../../demo/src/docs.blood#spark-value
