---
description: Browse all redplot chart types for Blood with interactive light and dark previews, compiled examples and layout options.
---

# Charts

Every chart starts with `redplot.new()`. Each method below adds one or more layers, and [layers can share a chart](./combined).

The charts on these pages answer the pointer and, after Tab or a click, the arrow keys.

Not sure which to use? See [Which chart?](../guides/choosing-a-chart).

For a table or dashboard, turn any chart into a [sparkline](../guides/sparklines).

## [Bar](./bar)

Compares amounts between categories, or over a few dates.

<Chart name="bar" alt="Vertical bars of monthly revenue, January to August" />

Several series can stand [side by side](./bar#side-by-side), [on top of each other](./bar#stacked) or as [shares of 100%](./bar#shares-of-100):

<Chart name="bar-stacked" alt="Monthly revenue of four shops on top of each other, with a line for the plan" />

## [Horizontal bar](./horizontal-bar)

The same bars on their side, with room for long names.

<Chart name="bar-horizontal" alt="Horizontal bars of support tickets by topic" />

## [Range bar](./range-bar)

Bars between two values, such as the lowest and the highest. They also make a [waterfall](./range-bar#waterfall).

<Chart name="bar-range" alt="Bars from the lowest to the highest temperature of each day of a week" />

## [Line](./line)

Shows how values change along x. It can also go in [steps](./line#steps).

<Chart name="line" alt="Two lines, visitors and members per day" />

## [Area](./area)

A line filled down to zero, for amounts. Several can be [stacked](./area#stacked).

<Chart name="area" alt="A filled area of signups per week" />

## [Range band](./range-band)

The space between two values, alone or around a line, such as a forecast with its uncertainty.

<Chart name="range-band" alt="A violet range band around a forecast line over ten months" />

## [Scatter](./scatter)

A dot for each row, to show how two numbers relate.

<Chart name="scatter" alt="Dots of trip time by distance, for bus and bicycle" />

## [Bubble](./bubble)

A scatter chart whose circles show a third number by their area.

<Chart name="bubble" alt="Circles of income against life expectancy for Asia, Europe and Africa, sized by population" />

## [Heatmap](./heatmap)

A grid of coloured cells, with names on the y axis.

<Chart name="heatmap" alt="A heatmap of orders by day of the week and time of day, with one missing cell on Wednesday at 14:00" />

## [Pie and donut](./pie)

Parts of one whole as slices of a circle, with an optional hole in the middle.

<Chart name="pie" alt="A pie chart of visits by browser: Chrome 64%, Safari 19%, Edge 8%, Firefox 6%, Other 3%" />

## [Histogram](./histogram)

Counts how many rows fall into each range of values.

<Chart name="histogram" alt="A histogram of ride duration, with the busiest bin from 30 to 35 minutes" />

## [Box plot](./box-plot)

Summarises the spread of values at each x with quartiles, whiskers and outliers.

<Chart name="box-plot" alt="Box plot of waiting time by day from Monday to Thursday, with one outlier on Wednesday at 61 minutes" />

## [Combined](./combined)

Several layers on the same axes, also [one series per name from a single table](./combined#one-table-many-series).

<Chart name="bar-line" alt="Bars of monthly revenue with a line for the goal" />

## [Error bars](./error-bars)

Show an interval for each value on bars, lines, plain areas or dots.

<Chart name="error-bars" alt="Mean response and one standard deviation by dose and group" />

## [Sparklines](../guides/sparklines)

Small charts sized for table cells.

## [Candlesticks](../guides/custom-layers)

A custom layer built from the same public marks.
