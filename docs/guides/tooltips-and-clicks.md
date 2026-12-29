# Tooltips and clicks

A live chart does not change itself. It sends events, your `on` function changes the state, and the next `draw` shows it.

`Sale` is the record from the [bar chart](../charts/bar).

<<< ../../demo/src/docs.blood#on

## Tooltips

Store what `.Hover` brings and pass it to `redplot.ui.show`. That is all a tooltip needs.

Each value stands behind the key its layer has in the legend: a short line with its dash, a marker, a square, or a pale strip for a range band.

- An [error bar](../charts/error-bars) adds its ends after the value, as in `Drug 5.8 (5 to 6.6)`. A click still gives the same row.
- Bars, lines and areas: the tooltip lists all of their values at the same x.
- Parts of [100%](../charts/bar#shares-of-100): it adds the share, as in `40 (25%)`.
- [Range bars](../charts/range-bar) and [range bands](../charts/range-band): it shows both ends, as in `10 to 40`, one value if they are equal, or only the upper end if every value starts at zero.
- [Histograms](../charts/histogram): it shows the edges of the bin and the number of rows in it.
- [Box plots](../charts/box-plot): it shows the box's five numbers from upper whisker to lower whisker, or the single value for an outlier.
- Scatter: it shows the dot nearest to the pointer.
- [Bubbles](../charts/bubble): it shows the smallest circle under the pointer, or the one whose edge is nearest, with both y and the size.
- [Heatmaps](../charts/heatmap): it outlines the cell under the pointer and shows its row name, colour and value.
- [Pies and donuts](../charts/pie): it outlines the slice under the pointer and shows its name, colour, value and share, as in `640 (64%)`. Nothing is picked in the hole of a donut.
- [Candles](./custom-layers#example-candlesticks): it shows open, high, low and close, also beside other layers.
- A number on the x axis, or the edges of a bin, stand behind the title of that axis, as in `Income per person $9k`. Categories and dates stand alone.
- A layer without a name gets the title of the y axis. If there is none either, its value stands alone, so give layers a name when there are several.
- Numbers are rounded to six significant digits, or more for whole parts, bin edges and narrow-range heatmaps. They follow the [number format](./axes#numbers) of their axis.

## Highlight a series

With several series, pass `highlight: true` to keep the one under the pointer in full colour. Arrow keys do the same. Highlighting is off by default.

<<< ../../demo/src/docs.blood#highlight

The other series fade, including their error bars, names on bars and keys in the legend and tooltip. At a shared x the tooltip still lists every value. Look for the key in full colour. A range band and line with the same name stay together.

Move off the chart or press Escape to bring all the colours back.

If an update removes the picked series, the same point in the series that takes its place stays picked until the pointer moves, so set `s.hover` to `.None` on update to clear it.

## Clicks

`.Click` arrives when the left button is pressed on a value, or when Enter or Space is pressed. It carries a `Selection`, not your record. `rows` turns that into row numbers in the records you gave to the layer, and `sel.layer` says which layer it was, counted from 0.

<Chart name="bar-stacked" alt="Monthly revenue of four shops on top of each other, with a line for the plan" />

Click a bar or the plan line above to try it: `layer` and `row` in the line below the chart are `sel.layer` and `rows`.

With [`by`](../charts/combined#one-table-many-series), every name is a layer and counts in `sel.layer`. In a [pie or donut](../charts/pie), `sel.layer` counts slices in the same way. The row numbers are still those of your one table.

One part of a [group or stack](../charts/bar#groups-and-stacks) or one slice of a [pie](../charts/pie) can hold several rows. The tooltip then shows their sum, and `rows` gives all of their numbers, so go through the list instead of taking the first. The same goes for a bin of a [histogram](../charts/histogram), whose rows are all those it counts, and for a box of a [box plot](../charts/box-plot), whose rows include its outliers (while an outlier gives only its own row).

::: tip
For something outside the chart, such as a "Details" button, keep the selection from `.Click`. The one from `.Hover` is cleared when the pointer or the keyboard leaves the chart.
:::

## Other data

Build a new chart and give it to `update`, as `.Loaded` does above. A selection that no longer exists is ignored.

If you change a chart outside `on`, also call `invalidate()` on the `ui.Scene`. Otherwise the window keeps the old picture.

## Size

`redplot.ui.show` draws at the size you pass as `w` and `h`, or at the prepared size without them. When they differ, the next pointer or key input on the chart sends `.Resized`, unless it already sends a hover change or a click. Answer with `resize`. Until then the chart works, but is laid out again in every frame.

`v.width()` is the width of the window. If the chart shares the window with something else, pass the size of its own place.

## Several charts

Give each chart its own key, its own `Live` and `hover` in the state, and its own message, or one message with a number that says which chart it was.
