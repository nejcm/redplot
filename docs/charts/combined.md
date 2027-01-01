---
description: Combine multiple redplot layers on shared axes, legends and tooltips, and split one table into series with by.
---

# Combined charts

Add as many layers as you like. They share the axes, the legend and the tooltip.

<Chart name="bar-line" alt="Bars of monthly revenue with a line for the goal" />

This uses `Sale` and `sales()` from the [bar chart](./bar):

<<< ../../demo/src/gallery.blood#bar-line

## Options

Use [each layer’s own options](./), and call [`legend`](#legend) to control the shared legend.

## How layers work together

- Each layer has its own records, and they may be of different types, such as `Sale` and `Goal` here.
- Layers are drawn in the order you add them, so add the bars before the line.
- The first layer decides the kind of the x axis and the direction. Rows with another kind of x, such as a number on a category axis, are skipped with a [warning](../guides/missing-data#warnings). A chart with a [heatmap](./heatmap) is always vertical.
- Categories match by their text: "Jan" in one layer and "Jan" in another are the same place.
- The tooltip lists every bar, bin, line, area and range band with a value at the same x. That of a histogram bin is its middle.
- Bars of different layers overlap, unless `place` puts them [side by side or on top of each other](./bar#side-by-side).
- There is one y axis for all layers.

## One table, many series

If one column says which series a row belongs to, name it with `by`. Each name becomes a layer of its own:

<Chart name="many-series" alt="Four lines of monthly revenue, one per shop, on an axis in thousands of dollars" />

<<< ../../demo/src/gallery.blood#many-series

- The layers follow the order in which the names first appear in the table, and take the next colours, dashes and markers of the style.
- `name` is for the rows whose name is empty.
- The other options apply to every series, so leave `color`, `dash` and `marker` out unless all should look the same.
- `by` cannot use variables from outside, unlike the functions for x and y. Put what it needs into the record.
- Categories stay in the order of the table, whichever series they belong to.
- `by` works on bars, range bars, box plots, lines, areas, range bands, dots and bubbles. Together with `place` it gives [grouped and stacked bars](./bar#stacked).

## Legend

The legend is there when at least two layers have a `name`. Call `.legend(true)` to show it for one, or `.legend(false)` to hide it. If it does not fit, it says how many names are missing, or is left out with a warning.

<<< ../../demo/src/docs.blood#legend

## Check before you publish

- The layers share a unit, because there is one y axis.

## Reference

API: [`Chart.legend`](../api/redplot#chart-legend).
