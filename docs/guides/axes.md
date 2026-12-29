# Axes and dates

## The type of x decides the axis

You do not choose the kind of an axis. The type that your x function returns does:

| x is | Axis |
|---|---|
| `f64`, `i64`, `u64`, `i32`, `u32` | numbers |
| `str` | categories, in the order they first occur |
| `std.time.Timestamp` | time |
| `std.time.Date` | time, by calendar day |

To get another kind, return another type. Here the same `u64` years are numbers in the first chart and categories in the second:

<<< ../../demo/src/docs.blood#axis-kind

The y axis has numbers, except in a [heatmap](../charts/heatmap), where it has categories.

::: tip
A function that returns a constant needs its type: write `{ r => 4.0f64 }`, not `{ r => 4.0 }`.
:::

## Titles, ends and ticks

`x_axis` and `y_axis` take the same options, and `margins` sets the space around the plot:

<<< ../../demo/src/docs.blood#axis-settings

| Option | Meaning | Without it |
|---|---|---|
| `title` | A text beside the axis | no title |
| `min`, `max` | Where the axis starts and ends. They cannot cut off values | chosen from the values |
| `ticks` | About how many labels to draw, up to 50 | chosen by the chart |
| `log` | Use a [logarithmic scale](#logarithmic-scale) (base 10) | `false` |
| `utc_offset` | The time zone of a time axis, in seconds east of UTC | UTC |
| `format`, `prefix`, `suffix`, `decimals` | How the axis writes [its numbers](#numbers) | as they are |

- A second call to `x_axis` or `y_axis` replaces everything the first one set.
- `x_axis` belongs to your x values, also in a horizontal chart, where it is on the left.
- A setting that cannot be used is ignored with a [warning](./missing-data#warnings), such as `min` on a category axis.
- Margins you leave out fit the labels.

## Values off the axes

`z_axis` takes the same options for values that lie on neither axis: the colours of a [heatmap](../charts/heatmap), the sizes of a [bubble chart](../charts/bubble) and the values of a [pie or donut](../charts/pie):

<<< ../../demo/src/docs.blood#z-axis

- `title`, `format`, `prefix`, `suffix` and `decimals` shape the colour strip or size line below the legend, cell numbers, the total in a donut, tooltips and the description.
- `min` and `max` widen a heatmap's colour scale; `max` widens a bubble chart's size scale so two charts can share one.
- `ticks`, `log`, `utc_offset`, `min` on a bubble chart, `min` and `max` on a pie, or any `z_axis` setting on a chart without colours, sizes or slices, are ignored with a [warning](./missing-data#warnings).

## Logarithmic scale

Set `log: true` on `y_axis` or `x_axis` for values that span several powers of ten, or when steady growth in percent should appear as a straight line:

<Chart name="log" alt="Two lines of growing case numbers on a logarithmic y axis with a dashed reference line for beds at 1000" />

<<< ../../demo/src/gallery.blood#log

Equal steps along a logarithmic axis multiply the value by the same factor, so there is no place for zero or negative numbers.

- **Which layers can use it:** lines, scatter dots, bubbles and range bands work on both x and y. Range bars, box plots and custom boxes that do not start at zero work on y, but not on x because they have a width along x. Areas and stacked areas work on x, not on y.
- **Not allowed:** bars, histograms, areas and stacks start at zero, so they cannot use a log y axis; bars, histograms, range bars, box plots and heatmaps cannot use a log x axis; category, time and `z_axis` scales have no log scale. One layer that cannot use it decides for the whole axis, which stays linear with a [warning](./missing-data#warnings).
- **Zero and negative values:** skipped with a warning, leaving a gap in a line and no selectable point. In a box plot, a low outlier loses its dot; if a whisker is not above zero, the whole box is skipped. A range bar with an end that is not above zero is skipped with a warning; if a bar starts at zero and no bar has both ends above zero, the axis stays linear with a warning. A `min`, `max` or reference line that is not above zero is ignored with a warning.
- **Ticks:** 1, 2 and 5 of each power of ten over a few decades, then powers of ten, then every second or third power. When the labels do not all fit side by side, only the powers of ten are labelled if at least two fit; otherwise overlapping labels are left out. If fewer than two ticks lie among the values, which only happens under one decade, round linear steps are placed on the log scale. `format`, `prefix`, `suffix` and `decimals` work as on linear axes.

## Numbers

`format`, `prefix`, `suffix` and `decimals` shape an axis's labels, its values in tooltips and its ends in the description:

<<< ../../demo/src/docs.blood#number-formats

| Option | 0.25 | 1500 | -40 |
|---|---|---|---|
| none | 0.25 | 1500 | -40 |
| `format: .Percent` | 25% | 150,000% | -4000% |
| `format: .Compact` | 0.25 | 1.5k | -40 |
| `prefix: "$", format: .Compact` | $0.25 | $1.5k | -$40 |
| `suffix: " km"` | 0.25 km | 1500 km | -40 km |
| `decimals: .Some(2)` | 0.25 | 1500.00 | -40.00 |
| `prefix: "$", format: .Compact, decimals: .Some(1)` | $0.3 | $1.5k | -$40.0 |
| `format: .Percent, decimals: .Some(1)` | 25.0% | 150,000.0% | -4000.0% |

- Numbers from five digits on get a thousands mark (`12,345`), while four-digit numbers stay together so years read `2026`. On an x or y axis where any label has one, four-digit labels, tooltips, description ends and reference words for that axis get one too (`$2,469.14` beside `$2,000.00`); a heatmap's cells and colour strip can mix both styles.
- `.Compact` uses k, M, B and T for thousands, millions, billions and trillions. From 1000 trillion on, it writes numbers as without a format.
- `format` never rounds: 1234567 reads 1.234567M. `decimals` does, up to 10 (numbers from 10<sup>15</sup> on and scientific labels stay as they are), rounding tooltips once from the full value, but never an axis label: first the step becomes wider, and if no wider step leaves at least two labels (for example with fixed `min` and `max`, or on a log axis), the labels keep the decimals they need with a [warning](./missing-data#warnings). Bars on a number axis keep a label at each bar, so there the step does not widen.
- On a linear x axis with at least two whole numbers and no fractions, when `decimals` is not set, ticks stay on whole numbers (`2018 2019 2020`, not `2018.5`). Set `decimals: .Some(1)` to bring halves back.
- A category or time axis has no numbers, so it ignores all four with a [warning](./missing-data#warnings).

### Decimal comma and thousands

Call `numbers` on the chart to change the decimal and thousands marks in every number of the chart, including shares:

<<< ../../demo/src/docs.blood#number-marks

- `thousands_mark: ""` turns thousands grouping off (`10000`).
- Both marks must be two different single characters and neither a digit nor `-` (only `thousands_mark` may be empty); otherwise `numbers` is ignored with a [warning](./missing-data#warnings).

## Dates and times

Return a `Date` for calendar days and a `Timestamp` for moments:

<Chart name="time" alt="A line of weekly orders from October to March" />

<<< ../../demo/src/gallery.blood#time

Labels sit on round times: full hours, days, Mondays, months or years. A few bars, or a single point, are labelled with their own times.

### Time zones

Times are shown in UTC unless you give an offset. This chart shows them two hours ahead:

<<< ../../demo/src/docs.blood#time-zone

- The offset is fixed. It does not follow daylight saving.
- It moves a `Timestamp`, but never a `Date`: 5 March stays 5 March.
- `min` and `max` on a time axis are seconds since 1970-01-01 UTC. If every x is a `Date`, use the midnight of a day as if it were UTC.
- If your times are plain numbers of seconds, return `std.time.Timestamp { ns: (seconds * 1000000000.0).to_i64() }`, with the seconds as an `f64`.
