---
description: Plot quartiles, medians, Tukey whiskers and outliers horizontally or grouped by series in Blood with redplot box plots.
---

# Box plot

`.box_plot` summarises all rows at each x into one box: the box runs from the first to the third quartile, the thick line inside it is the median, the whiskers reach the furthest ordinary values, and dots mark the outliers beyond.

<Chart name="box-plot" alt="Box plot of waiting time by day from Monday to Thursday, with one outlier on Wednesday at 61 minutes" />

<<< ../../demo/src/gallery.blood#box-plot

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, putting boxes side by side at each x | one series |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `marker` | The shape of outlier dots: `.Circle`, `.Square`, `.Ring` or `.Frame` | `.Auto`: a shape no earlier layer with dots has |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

Box plots have no lines and do not stack, so `step`, `dash` and `place: .Stacked` or `.Percent` are ignored with a [warning](../guides/missing-data#warnings).

## Quartiles and whiskers

- Quartiles use linear interpolation between sorted values (the "type 7" rule used by NumPy, R and `QUARTILE.INC`): for `n` values, share `p` sits at position `p * (n - 1)`.
- Whiskers extend to the furthest real value within 1.5 times the box's height of its edges (Tukey's rule), and any value beyond is drawn as a dot.

If an interpolated quartile lies past the furthest value within reach, the whisker has no length and ends at the box.

## Side by side

With [`by`](./combined#one-table-many-series), each name gets its own box beside the others, and its name is written once past a whisker where it fits and covers no outlier:

<Chart name="box-plot-grouped" alt="Waiting time by day for North and South side by side, with outliers on Tuesday and Wednesday" />

<<< ../../demo/src/gallery.blood#box-plot-grouped

## Horizontal

Set `horizontal: true` on the first layer to turn the boxes on their side:

<<< ../../demo/src/docs.blood#box-horizontal

## Good to know

- With only a few rows per category, a box hides how many values there are; use [Scatter](./scatter) instead.
- One value draws a flat line at that value; two values draw a box between the interpolated quartiles with no outliers.
- The box has round corners, like [bars](./bar#good-to-know). If the first and third quartiles are equal, there is only the median line.
- The y axis does not have to include zero.
- `.None` as y is left out without a warning, and the category keeps its place.
- Hovering a box shows all five numbers from upper whisker to lower whisker, and clicking it gives every row of that x and series, outliers included. Clicking an outlier gives its own row.
- Numbers and dates work as x as well. Boxes also take a seat beside `.Grouped` [bars](./bar#side-by-side) in the same chart.
- Add the box plot after bars that lie at the same place, or it is painted behind them.

## Check before you publish

- Each box stands for enough rows to make quartiles meaningful.
- The reader knows what a box shows, or the text around the chart says it.

## Reference

API: [`Chart.box_plot`](../api/redplot#chart-box-plot). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
