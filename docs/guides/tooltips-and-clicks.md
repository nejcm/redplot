---
description: Handle hover tooltips, series highlighting, clicks mapped back to your original records and Live.update in redplot.ui.
---

# Tooltips and clicks

A live chart does not change itself. It sends events, your `on` function changes the state, and the next `draw` shows it.

`Sale` is the record from the [bar chart](../charts/bar).

<<< ../../demo/src/docs.blood#on

## Tooltips

Store what `.Hover` brings and pass it to `redplot.ui.show`. That is all a tooltip needs.

A value too wide for the chart ends in `…`. Screen readers get the full value in `Hover.text`.

Each value stands behind the key its layer has in the legend: a short line with its dash, a marker, a square, or a strip for a range band. The box has the colour of the text, so it is dark on a light page and light on a dark one. A key too close to that colour gets a thin outline, or turns grey if it is a line or a dot.

- An [error bar](../charts/error-bars) adds its ends after the value, as in `Drug 5.8 (5 to 6.6)`. A click still gives the same row.
- Bars, lines and areas: the tooltip lists all of their values at the same x.
- Parts of [100%](../charts/bar#shares-of-100): it adds the share, as in `40 (25%)`.
- [Range bars](../charts/range-bar) and [range bands](../charts/range-band): it shows both ends, as in `10 to 40`, one value if they read the same, or only the upper end if every value starts at zero.
- [Histograms](../charts/histogram): it shows the edges of the bin and the number of rows in it.
- [Box plots](../charts/box-plot): it shows the box's five numbers from upper whisker to lower whisker, or the single value for an outlier.
- Scatter: it shows the dot nearest to the pointer.
- [Bubbles](../charts/bubble): it shows the smallest circle under the pointer, or the one whose edge is nearest, with both y and the size.
- [Heatmaps](../charts/heatmap): it outlines the cell under the pointer and shows its row name, colour and value.
- [Pies and donuts](../charts/pie): it shows the name, colour, value and share of the slice under the pointer, as in `640 (64%)`. Nothing is picked in the hole of a donut.
- [Candles](./custom-layers#example-candlesticks): it shows open, high, low and close, also beside other layers.
- A number on the x axis, or the edges of a bin, stand behind the title of that axis, as in `Income per person $9k`. Categories and dates stand alone.
- A layer without a name gets the title of the y axis. If there is none either, its value stands alone, so give layers a name when there are several.
- Numbers are rounded to six significant digits, or more for whole parts, bin edges and narrow-range heatmaps. They follow the [number format](./axes#numbers) of their axis.

## What the pointer changes

- Bars, histograms and range bars: the bars at the picked x keep their colour. The others turn paler, with their error bars and the names on them. Lines over the bars stay as they are.
- Pies and donuts: the picked slice keeps its colour, and the others turn paler with their names.
- Lines, areas, dots and box plots: nothing turns paler. A stripe behind the chart marks the category, or a thin line the place on a number or time axis.
- Bubbles and heatmaps: a ring or an outline marks the pick.
- The label of the picked place on the x axis turns bold, if there is one exactly there.

Arrow keys do the same. When the pointer leaves or you press Escape, everything goes back.

## Highlight a series

With several series, pass `highlight: true` to keep the one under the pointer in full colour. Arrow keys do the same. Highlighting is off by default.

<<< ../../demo/src/docs.blood#highlight

The other series fade, including their error bars, names on bars and keys in the legend. Bars at another x then do not turn paler as well, and the stripe marks the category. At a shared x the tooltip still lists every value, each key in its full colour. A range band and line with the same name stay together.

Move off the chart or press Escape to bring all the colours back.

If an update removes the picked series, the same point in the series that takes its place stays picked until the pointer moves, so set `s.hover` to `.None` on update to clear it.

## Clicks

`.Click` arrives when the left button is pressed on a value, or when Enter or Space is pressed. It carries a `Selection`, not your record. `rows` turns that into row numbers in the records you gave to the layer, and `sel.layer` says which layer it was, counted from 0. A custom target can have no rows. Enter and Space still click it, and Escape clears the selection.

<Chart name="bar-stacked" alt="Monthly revenue of four shops on top of each other, with a line for the plan" />

With [`by`](../charts/combined#one-table-many-series), every name is a layer and counts in `sel.layer`. In a [pie or donut](../charts/pie), `sel.layer` counts slices in the same way. The row numbers are still those of your one table.

One part of a [group or stack](../charts/bar#groups-and-stacks) or one slice of a [pie](../charts/pie) can hold several rows. The tooltip then shows their sum, and `rows` gives all of their numbers, so go through the list instead of taking the first. The same goes for a bin of a [histogram](../charts/histogram), whose rows are all those it counts, and for a box of a [box plot](../charts/box-plot), whose rows include its outliers (while an outlier gives only its own row).

::: tip
For something outside the chart, such as a "Details" button, keep the selection from `.Click`. The one from `.Hover` is cleared when the pointer or the keyboard leaves the chart.
:::

## Other data

Build a new chart and give it to `update`, as `.Loaded` does above. Clear `s.hover` and any saved click when the new data represents different rows. A selection uses layer and target indices, so an old selection can point to a different row after an update.

If you change a chart outside `on`, also call `invalidate()` on the `ui.Scene`. Otherwise the window keeps the old picture.

## Size

A chart with axes needs at least 230 px of width. A narrower one is still drawn at the size you ask for, with a text in `live.scene().warnings`. [Sparklines](./sparklines) can be smaller.

`redplot.ui.show` draws at the size you pass as `w` and `h`, or at the prepared size without them. When they differ, the next pointer or key input on the chart sends `.Resized`, unless it already sends a hover change or a click. Answer with `resize`. Until then the chart works, but is laid out again in every frame.

`v.width()` is the width of the window. If the chart shares the window with something else, pass the size of its own place.

## Several charts

Give each chart its own key, its own `Live` and `hover` in the state, and its own message, or one message with a number that says which chart it was.
