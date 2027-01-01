---
description: Guide to choosing the right redplot chart type in Blood based on your data and the question you want to answer.
---

# Which chart?

Start from the question the reader has.

| The question | Use | Take instead when |
|---|---|---|
| Which category is largest? | [Bar](../charts/bar) | names are long or there are many: [horizontal bar](../charts/horizontal-bar) |
| How has it changed over time? | [Line](../charts/line) | there are only a few dates: [bar](../charts/bar). The amount under the line matters: [area](../charts/area) |
| What is the total made of? | [Stacked bar](../charts/bar#stacked) | only the shares matter: [100% bars](../charts/bar#shares-of-100). One total with a few parts: [pie or donut](../charts/pie) |
| How did we get from one amount to another? | [Waterfall](../charts/range-bar#waterfall) | |
| What are the lowest and highest? | [Range bar](../charts/range-bar) | it is a band over time, such as a forecast: [range band](../charts/range-band) |
| Do two numbers go together? | [Scatter](../charts/scatter) | a third number matters too: [bubble](../charts/bubble) |
| How are the values spread? | [Histogram](../charts/histogram) | you compare several groups: [box plot](../charts/box-plot) |
| When or where is it busy? | [Heatmap](../charts/heatmap) | |
| How sure are we? | [Error bars](../charts/error-bars) | there are many points: [range band](../charts/range-band) |
| How did a price open and close, and what were its extremes? | [Candlestick](./custom-layers#example-candlesticks) | A custom layer from the example package |
| What is the trend, in a table cell? | [Sparkline](./sparklines) | |

[Layers can share a chart](../charts/combined), such as bars with a line for the goal.

## A few limits

- More than about four lines are hard to follow, and the [dash patterns repeat](../charts/line#good-to-know) after four. Split them into several charts.
- More than about five slices are hard to compare. Use bars, or [merge the small ones](./sorting-and-other#merge-small-values-into-other).
- A chart is good at showing shape and poor at exact values. If readers need the exact numbers, such as to copy them, show a table next to it.
