# Combined charts

Add as many layers as you like. They share the axes, the legend and the tooltip.

<Chart name="bar-line" alt="Bars of monthly revenue with a line for the goal" />

This uses `Sale` and `sales()` from the [bar chart](./bar):

<<< ../../demo/src/gallery.blood#bar-line

## How layers work together

- Each layer has its own records, and they may be of different types, such as `Sale` and `Goal` here.
- Layers are drawn in the order you add them, so add the bars before the line.
- The first layer decides the kind of the x axis and the direction. Rows with another kind of x, such as a number on a category axis, are skipped with a [warning](../guides/missing-data#warnings).
- Categories match by their text: "Jan" in one layer and "Jan" in another are the same place.
- The tooltip lists every bar, line and area with a value at the same x.
- There is one y axis for all layers.

## Legend

The legend is there when at least two layers have a `name`. Call `.legend(true)` to show it for one, or `.legend(false)` to hide it. If it does not fit, it says how many names are missing, or is left out with a warning.
