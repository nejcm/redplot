---
description: Understand how redplot handles NaN, infinity and missing values with gaps and scene.warnings instead of crashing.
---

# Missing data and warnings

Bad data never crashes a chart. It leaves a gap, and usually a warning.

## Gaps

Return an `Option` of a number as y, such as `Option<f64>` or `Option<i64>`. `.None` leaves a gap in a line or an area, and no bar or dot:

<Chart name="gaps" alt="A line of temperatures with gaps on Wednesday and Friday" />

<<< ../../demo/src/gallery.blood#gaps

| y is | What happens |
|---|---|
| `.None` | A gap. The row keeps its place on the x axis |
| NaN or infinite | A gap, and a warning |
| `0.0` | An ordinary value. A missing value is never drawn as zero, except in stacked areas |

A value with a gap on both sides is drawn as a dot, like Thursday above.

In a stack a missing value adds nothing. A stacked bar has no part there, and a [stacked area](../charts/area#stacked) goes on with a thickness of zero instead of a gap.

## No rows

A chart without anything to draw shows "No data". You need no special case for it.

<Chart name="empty" alt="An empty chart with the words No data" />

This uses `Sale` from [Bar](../charts/bar).

<<< ../../demo/src/gallery.blood#empty

## Warnings

The scene, which is the chart laid out in pixels, lists everything that redplot skipped or ignored. The chart itself does not show it, so print the list while you develop:

<<< ../../demo/src/docs.blood#warnings

For a live chart, the same list is in `live.scene().warnings`. When you read a warning, start with the layer or setting it names.

Each one, except the one about the chart's width, starts with the name of the layer, or with `x_axis`, `y_axis`, `z_axis`, `numbers`, `y_line`, `y_band`, `x_line`, `x_band`, `bar values`, `pie`, `margins` or `legend`. A layer without a name is called `Layer 1`, `Layer 2` and so on.

| Warning | What to do |
|---|---|
| `charts with axes need at least 230 px of width` | Make the chart wider, or use a [sparkline](./sparklines) |
| `skipped 3 with a NaN, infinite or too large value` | Return `.None` for values you know are missing. In a stack, a sum can be too large as well |
| `skipped 2 that a log axis cannot show, because they are not above zero` | Filter out zero and negative values, or leave `log: true` out |
| `skipped 2 that cannot be selected, because they are too far from the axes` | Give the targets of a [custom layer](./custom-layers#targets) places near its marks, or widen `min` and `max` of the axis |
| `skipped 2 below zero` | Bubble sizes and pie slices cannot be negative; filter them out or return `.None` |
| `skipped 1 whose cell already has a value` | Two heatmap rows fell in the same cell; add them up beforehand if you want a sum or average |
| `skipped 2 that do not fit the category axis`, or `number` or `time` | Give every layer the same kind of x, and do not mix numeric-y layers with a heatmap |
| `skipped 1 without a partner at the same x on the other edge` | In a custom area, give both edges the same x values |
| `error bars ignored, because stacks cannot have them` | Use grouped bars or plain areas |
| `error bars ignored, because only bars from zero, lines, areas and dots can have them` | Leave out `error_bar` or use a [layer that supports it](../charts/error-bars) |
| `error bars: skipped 2 with a NaN, infinite or too large end` | Return `.None` for a missing interval |
| `error bars: skipped 2 that a log axis cannot show, because they are not above zero` | Use positive ends or a linear axis |
| `error bars: skipped 2 of rows that share one bar` | Work out the interval for the sum and give one row for that bar |
| `error bars: 2 without their value inside; give the two ends, not a distance` | For a symmetric interval, subtract and add the distance to get its ends |
| `drawn vertically, like the first layer` | Put `horizontal: true` on the first layer |
| `dash ignored, because the layer has no lines` | Leave `dash` out |
| `marker ignored, because the layer has no dots` | Leave `marker` out |
| `step ignored, because the layer has no lines` | Leave `step` out |
| `step ignored, because the first area of the stack has none` | Put `step: true` on the first area, or on none |
| `bin_width ignored, because it is not a positive number`, `because it makes more than 10000 bins`, or `because it is too small or too large for the values` | Give one that suits the values, or leave it out |
| `place ignored, because the layer has no bars or areas` | Leave `place` out for lines and dots |
| `place ignored, because areas cannot be grouped` | Use `.Stacked`, or bars |
| `place ignored, because range bars do not stack` | Use `.Grouped`, or leave `place` out |
| `place ignored, because range bands overlap` | Leave `place` out for range bands |
| `place ignored, because box plots do not stack` | Leave `place` out for box plots |
| `place ignored, because the chart has a heatmap` | Leave `place` out beside a heatmap |
| `its lines, areas and bars are left out, because box plots only have boxes and dots` | Put lines, areas and bars in a separate layer from `Mark.quartiles` |
| `place ignored, because its bars do not start at zero`, `because its bars have their own width`, or another reason | Leave `place` out of this [custom layer](./custom-layers#place) |
| `stacked like the first stacked layer` | Use `.Stacked` or `.Percent` for all layers, not both |
| `bar values: ignored, because the chart has no bars` | Leave out [`.bar_values()`](../charts/bar#values-on-bars) |
| `bar values: left out, because there is no room for them` | Make the chart larger or shorten the numbers with `format: .Compact` or fewer `decimals` on `y_axis`. For [custom bars](./custom-layers#targets), check whether every target has its own list of numbers |
| `bar values: left out, because a custom bar needs Target.box` | Give the [custom bar](./custom-layers#targets) a `Target.box` with the same ends as its mark |
| `bar values: left out, because bars lie over each other` | Put the bars [side by side](../charts/bar#side-by-side) or give them different x values |
| `drawn solid, because it is too long for dashes` | Nothing, or set `dash: .Solid` |
| `min ignored, because there are values below it` | Filter your rows to show fewer: an axis always has room for every value, and for zero under bars and areas |
| `max ignored, because there are values above it` | The same |
| `min ignored, because the axis has categories`, or `max` | Leave it out |
| `min ignored, because it is NaN, infinite or too large`, or `max` | Give an ordinary number |
| `min ignored, because a log axis only shows values above zero`, or `max` | Give a value above zero |
| `log ignored, because bars start at zero`, `areas start at zero`, `stacks start at zero`, `bars and boxes have a width along it`, `cells have a width along it`, `the axis has categories`, `the axis has times`, or `colours and sizes have no log scale` | Leave `log: true` out on that axis, or use a layer that supports a [logarithmic scale](./axes#logarithmic-scale) |
| `ticks ignored, because the axis has categories` | Leave `ticks` out |
| `ignored, because the chart has no colours or sizes` | Leave `z_axis` out when no layer uses colours or sizes |
| `ticks ignored, because colours and sizes have no ticks` | Leave `ticks` out of `z_axis` |
| `min ignored, because sizes start at zero` | Leave `min` out of `z_axis` for bubbles |
| `min ignored, because a pie shows shares`, or `max` | Leave `min` and `max` out of `z_axis` for pies |
| `ignored, because a pie has no axes` | Leave `x_axis`, `y_axis` and reference lines out for pies |
| `ignored, because a heatmap has no reference lines` | Leave reference lines and bands out for heatmaps |
| `ignored, because it is NaN, infinite or too large` | Give the reference line or band an ordinary value |
| `ignored, because it does not fit the category axis`, or `number` or `time` | Pass a value of the same kind as the axis |
| `ignored, because a log axis only shows values above zero` | Give the reference line or band a value above zero |
| `ignored, because no row has that category` | Use a category name that appears in the data |
| `ignored, because its two ends are the same` | Give the band two different ends, or use `x_line` or `y_line` |
| `label left out, because there is no room for it` | Shorten the label, widen the right margin, or space reference lines further apart |
| `hole ignored, because it is not at least 0 and below 1` | Give `hole` a number from 0 up to, but not including, 1 |
| `left out, because a pie shares its chart with no other type`, or `because a pie needs a chart of its own` | Put the pie in a chart of its own |
| `skipped 2 marks that are not slices, because a pie shares its chart with no other type`, or `skipped 2 slices, because a pie needs a chart of its own` | Give a [custom layer](./custom-layers#marks) only slices, or none |
| `format ignored, because the axis has no numbers`, or `prefix`, `suffix` or `decimals` | Leave it out on a category or time axis |
| `decimals above 10 count as 10` | Give 10 or less |
| `labels have more decimals than asked, because rounded ones would stand at the wrong place` | Allow more decimals, or widen `min` and `max` of an axis; this can also be about a label that has no room and is not drawn |
| `numbers ignored, because the marks must be two different single characters and no digit or minus` | Give marks like `,` and `.`; the thousands mark may be empty |
| `date_format "…" ignored, because it has no part such as %Y, %m or %d` | Write a pattern like `%Y-%m-%d` |
| `date_format "…" ignored, because it has a % part that redplot does not know` | Use the parts in the table of [Axes and dates](./axes#date-formats), and `%%` for a percent sign |
| `date_format "…" ignored, because it ends with a %` | The same |
| `date_format ignored, because the axis has no times` | Return a `Date` or `Timestamp` as x |
| `labels left out, because date_format writes them like the one before` | Add a part that tells them apart, such as `%H:%M` within a day or `%Y` over years |
| `utc_offset ignored, because the axis has no times` | Return a `Timestamp` as x |
| `utc_offset ignored, because it is more than a day` | Give it in seconds |
| `left ignored, because it is negative, NaN or infinite`, or another side | Give a margin of 0 or more |
| `left and right ignored, because they leave no room for the plot`, or `top and bottom` | Make the margins smaller or the chart larger |
| `sizes left out, because there is no room for them` | Make the chart larger, or call `.legend(false)` |
| `left out, because there is no room for it` | Make the chart larger, or call `.legend(false)` |

If a warning about a value ends with `; times are in seconds, not milliseconds`, divide by 1000.
