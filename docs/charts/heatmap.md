---
description: Create colour-blind-safe heatmaps over categories or dates in Blood with redplot, including cell values and colour scales.
---

# Heatmap

`.heatmap` draws a grid of coloured cells, with a column for each `x` and a row for each `y`.

<Chart name="heatmap" alt="A heatmap of orders by day of the week and time of day, with one missing cell on Wednesday at 14:00" />

<<< ../../demo/src/gallery.blood#heatmap

## Options

It takes three functions: `x`, `y` (as text) and the value. Use [`z_axis`](../guides/axes#values-off-the-axes) to set the title, scale ends and number format of the colours.

When no value lies on the other side of zero, the scale is violet. It runs from light to dark in light mode and from dark to light in dark mode, so larger values stand out more from the page.

## Two-way colours

When values lie on both sides of zero, the chart switches to a two-way scale: orange below zero, neutral at zero and blue above. Both sides reach equally far from zero, so a value and its opposite have equal strength. The colour strip above the grid shows the data's range, from the smallest value to the largest, with zero at its place along the strip.

<Chart name="heatmap-two-ways" alt="A two-way heatmap of monthly sales changes against last year across five shops, from -9% to 13%" />

<<< ../../demo/src/gallery.blood#heatmap-two-ways

## Starting at zero

By default the colour scale runs from the smallest value in the data to the largest, so small differences stay visible. Pass `min: .Some(0.0)` to `z_axis` to start the scale at zero, or `max` to match another chart:

<<< ../../demo/src/docs.blood#heatmap-zero

## Dates and numbers on x

`x` can be categories, numbers or dates, as on every other chart. With numbers or dates, each cell is as wide as a bar would be there:

<Chart name="heatmap-dates" alt="Visits to five rooms over the first two weeks of March" />

<<< ../../demo/src/look.blood#dated-heatmap

## Missing and repeated cells

- Return an `Option` for the value where a cell has no data. `.None` leaves the cell in the page's colour, keeps its row and column on the axes and cannot be selected.
- If two rows have the same `x` and `y`, the first usable value is kept and the later one is skipped with a [warning](../guides/missing-data#warnings). If you want the sum or the average of several rows per cell, add them up before passing them to `.heatmap`.

## Good to know

- Rows keep the order in which they first appear, with the first row at the top.
- Values are written into the cells if every number fits; otherwise none are, and the tooltip shows six significant digits, or more when the range is narrow. Numbers inside cells are rounded to three digits of the range, never cutting the whole part.
- Cells have round corners and lie 2 pixels apart. Cells under 16 pixels are 1 pixel apart, and those under 8 pixels touch and are square.
- `.legend(false)` hides the colour strip above the grid.
- A heatmap sets the y axis to categories. Adding another built-in chart layer skips its numeric y values with a warning; two `.heatmap` calls share one grid and one colour scale, with the later layer on top where cells overlap.
- Without numbers in the cells, colour only shows values roughly; rely on the tooltip for six significant digits, or more when the range is narrow.

## Check before you publish

- If zero means something, the colour scale [starts there](#starting-at-zero).
- Heatmaps that are read side by side have the same `min` and `max` in `z_axis`.

## Reference

API: [`Chart.heatmap`](../api/redplot#chart-heatmap). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
