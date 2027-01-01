---
description: Keyboard focus and arrow-key navigation for accessible live redplot charts in Blood UI and interactive HTML.
---

# Keyboard

Live charts work without a pointer, and you do not have to add anything: handle `.Hover` and `.Click` [as usual](./tooltips-and-clicks).

A chart gets the keys when it is clicked or reached with Tab.

| Key | What it does |
|---|---|
| Left, Right | Selects the previous or next value of the same layer |
| Up, Down | Selects the nearest higher or lower value at the same x, in any layer. A layer without a value there offers its closest one |
| Enter, Space | Sends `.Click` for the selected value |
| Escape | Clears the selection |

<Chart name="bar-line" alt="Bars of monthly revenue with a line for the goal" />

Click the chart above or reach it with Tab to try the keys. The arrows and Escape work the same as in an app, and a click here also selects the value. For web pages made with `Chart.html`, see [Keyboard on a web page](./publishing-svg#keyboard).

- In a horizontal chart the arrows swap: Up and Down go from bar to bar.
- In a [group or stack](../charts/bar#groups-and-stacks), Up and Down go through the bars or parts at the same x, in order of their ends.
- In a [range band](../charts/range-band) or [bubble](../charts/bubble) chart, the arrows move as in a line or scatter chart.
- In a [box plot](../charts/box-plot), Left and Right step from box to box, and Up and Down reach its outliers and the boxes of other series at the same x.
- In a [heatmap](../charts/heatmap), Left and Right move along the same row, Up and Down move along the same column, and both jump over missing cells.
- In a [pie or donut](../charts/pie), Right and Down step clockwise to the next slice and Left and Up step back, going round the circle without stopping at an end. Without a selection, Right and Down start at the first slice, and Left and Up at the last.
- Without a selection, an arrow starts at an end of the first layer that has values.
- Keys pressed together with Command, Control, Alt or Shift go to your app.
- A click does not move the keyboard's place. The next arrow continues from the last value that was hovered.

## Screen readers

Every chart has a description in words, which is generated from its type, series and axes. In an SVG it is the `<desc>` element. `Chart.html` puts it in `aria-label` and writes each selected value to a `role="status"` element (not tested with screen readers yet). In a live chart, screen readers get it together with the selected value. Replace it when you can say it better:

<<< ../../demo/src/docs.blood#describe

Blood UI does not support screen readers on Linux yet.
