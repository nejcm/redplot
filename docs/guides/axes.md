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
| `utc_offset` | The time zone of a time axis, in seconds east of UTC | UTC |
| `format`, `prefix`, `suffix` | How the axis writes [its numbers](#numbers) | as they are |

- A second call to `x_axis` or `y_axis` replaces everything the first one set.
- `x_axis` belongs to your x values, also in a horizontal chart, where it is on the left.
- A setting that cannot be used is ignored with a [warning](./missing-data#warnings), such as `min` on a category axis.
- Margins you leave out fit the labels.

## Values off the axes

`z_axis` takes the same options for values that lie on neither axis: the colours of a [heatmap](../charts/heatmap), the sizes of a [bubble chart](../charts/bubble) and the values of a [pie or donut](../charts/pie):

<<< ../../demo/src/docs.blood#z-axis

- `title`, `format`, `prefix` and `suffix` shape the colour strip or size line below the legend, cell numbers, tooltips and the description.
- `min` and `max` widen a heatmap's colour scale; `max` widens a bubble chart's size scale so two charts can share one.
- `ticks`, `utc_offset`, `min` on a bubble chart, `min` and `max` on a pie, or any `z_axis` setting on a chart without colours, sizes or slices, are ignored with a [warning](./missing-data#warnings).

## Numbers

`format`, `prefix` and `suffix` shape an axis's labels, its values in tooltips and its ends in the description:

<<< ../../demo/src/docs.blood#number-formats

| Option | 0.25 | 1500 | -40 |
|---|---|---|---|
| none | 0.25 | 1500 | -40 |
| `format: .Percent` | 25% | 150000% | -4000% |
| `format: .Compact` | 0.25 | 1.5k | -40 |
| `prefix: "$", format: .Compact` | $0.25 | $1.5k | -$40 |
| `suffix: " km"` | 0.25 km | 1500 km | -40 km |

- `.Compact` uses k, M, B and T for thousands, millions, billions and trillions. From 1000 trillion on, it writes numbers as without a format.
- A format never rounds: 1234567 reads 1.234567M.
- A category or time axis has no numbers, so it ignores all three with a [warning](./missing-data#warnings).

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
