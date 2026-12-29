# Charts

Every chart starts with `redplot.new()`. Each method below adds one layer, and [layers can share a chart](./combined).

## [Bar](./bar)

Compares amounts between categories, or over a few dates.

<Chart name="bar" alt="Vertical bars of monthly revenue, January to August" />

Several series can stand [side by side](./bar#side-by-side), [on top of each other](./bar#stacked) or as [shares of 100%](./bar#shares-of-100):

<Chart name="bar-stacked" alt="Monthly revenue of four shops on top of each other, with a line for the plan" />

## [Horizontal bar](./horizontal-bar)

The same bars on their side, with room for long names.

<Chart name="bar-horizontal" alt="Horizontal bars of support tickets by topic" />

## [Line](./line)

Shows how values change along x.

<Chart name="line" alt="Two lines, visitors and members per day" />

## [Area](./area)

A line filled down to zero, for amounts. Several can be [stacked](./area#stacked).

<Chart name="area" alt="A filled area of signups per week" />

## [Scatter](./scatter)

A dot for each row, to show how two numbers relate.

<Chart name="scatter" alt="Dots of trip time by distance, for bus and bicycle" />

## [Combined](./combined)

Several layers on the same axes, also [one series per name from a single table](./combined#one-table-many-series).

<Chart name="bar-line" alt="Bars of monthly revenue with a line for the goal" />
