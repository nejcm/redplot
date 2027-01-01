---
description: Configure number, category, date, timestamp and log axes in redplot, including strftime date patterns, prefixes, suffixes and number marks.
---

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
| `date_format` | How a time axis writes [its dates](#date-formats), such as `"%Y-%m-%d"` | chosen by the chart |
| `format`, `prefix`, `suffix`, `decimals` | How the axis writes [its numbers](#numbers) | as they are |

- A second call to `x_axis` or `y_axis` replaces everything the first one set.
- `x_axis` belongs to your x values, also in a horizontal chart, where it is on the left.
- A setting that cannot be used is ignored with a [warning](./missing-data#warnings), such as `min` on a category axis.
- Margins you leave out fit the labels.

## Values off the axes

`z_axis` takes the same options for values that lie on neither axis: the colours of a [heatmap](../charts/heatmap), the sizes of a [bubble chart](../charts/bubble) and the values of a [pie or donut](../charts/pie):

<<< ../../demo/src/docs.blood#z-axis

- `title`, `format`, `prefix`, `suffix` and `decimals` shape the colour strip or example circles below the legend, cell numbers, the total in a donut, tooltips and the description.
- `min` and `max` widen a heatmap's colour scale; `max` widens a bubble chart's size scale so two charts can share one.
- `ticks`, `log`, `utc_offset`, `date_format`, `min` on a bubble chart, `min` and `max` on a pie, or any `z_axis` setting on a chart without colours, sizes or slices, are ignored with a [warning](./missing-data#warnings).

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

`format`, `prefix`, `suffix` and `decimals` shape an axis's labels, its values in tooltips and its ends in the description. The y axis also sets the format of [values on bars](../charts/bar#values-on-bars). In a [100% stack](../charts/bar#shares-of-100), these options apply to the amounts in the tooltip. The bars and the axis show shares.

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

- Numbers from five digits on get a thousands mark (`12,345`), while four-digit numbers stay together so years read `2026`. On an x or y axis where any label has one, four-digit labels, values on bars, tooltips, description ends and reference words for that axis get one too (`$2,469.14` beside `$2,000.00`). A heatmap's cells and colour strip can mix both styles, and a bubble chart's example circles can read `2,000` where the tooltip reads `1500`.
- `.Compact` uses k, M, B and T for thousands, millions, billions and trillions. From 1000 trillion on, it writes numbers as without a format.
- `format` never rounds. With `.Compact`, 1234567 reads 1.234567M. `decimals` rounds numbers in tooltips and on bars once from the full value, to at most 10 decimal places. Numbers from 10<sup>15</sup> on and scientific labels stay as they are. The ends of a heatmap's colour strip are rounded too, without a warning.
- Instead of rounding axis labels, redplot widens the step. If no wider step leaves at least two labels (for example with fixed `min` and `max`, or on a log axis), the labels keep the decimals they need with a [warning](./missing-data#warnings). Labels under bars on a number axis stand at the bars, so there the step does not widen.
- On a linear x axis with at least two whole numbers and no fractions, when `decimals` is not set and `format` is not `.Percent`, ticks stay on whole numbers (`2018 2019 2020`, not `2018.5`). Set `decimals: .Some(1)` to bring halves back.
- A category or time axis has no numbers, so it ignores all four with a [warning](./missing-data#warnings).

### Decimal comma and thousands

Call `numbers` on the chart to change the decimal and thousands marks in every number of the chart, including shares:

<<< ../../demo/src/docs.blood#number-marks

- `thousands_mark: ""` turns thousands grouping off (`10000`).
- Both marks must be two different single characters and neither a digit nor a minus sign (only `thousands_mark` may be empty); otherwise `numbers` is ignored with a [warning](./missing-data#warnings).

## Dates and times

Return a `Date` for calendar days and a `Timestamp` for moments:

<Chart name="time" alt="A line of weekly orders from October to March" />

<<< ../../demo/src/gallery.blood#time

Labels sit on round times: full hours, days, Mondays, months or years. A few bars, or a single point, are labelled with their own times.

### Date formats

Set `date_format` on `x_axis` to write every date of the chart by a pattern: axis labels, tooltips, both ends in the description, and the words for reference lines in the description (a reference line's own `label` stays as you wrote it):

<Chart name="formats" alt="A line of weekly revenue with ISO dates on the x axis and euro amounts with a decimal comma on the y axis" />

<<< ../../demo/src/gallery.blood#formats

| Part | Meaning | Example |
|---|---|---|
| `%Y` | four-digit year | `2026` |
| `%y` | two-digit year | `26` |
| `%m` | month number | `03` |
| `%b` | short English month name | `Mar` |
| `%B` | full English month name | `March` |
| `%d` | day of the month | `05` |
| `%a` | short English weekday name | `Thu` |
| `%A` | full English weekday name | `Thursday` |
| `%F` | same as `%Y-%m-%d` | `2026-03-05` |
| `%H` | hour on a 24-hour clock | `14` |
| `%M` | minute | `05` |
| `%S` | second | `09` |
| `%T` | same as `%H:%M:%S` | `14:05:09` |
| `%%` | a percent sign | `%` |

- Put `-` after `%` (`%-d`, `%-m`, `%-H` and so on) to drop a leading zero. Everything else is copied as it stands, including letters with accents.
- Month and weekday names are always English.
- **Finer data than the pattern:** the tick step is never finer than the pattern's smallest unit (hourly data over three days under `%Y-%m-%d` gets one label per day), unless fewer than two labels would be left. If two neighbouring labels still read the same (such as hours of one day under `%Y-%m-%d`), the repeated ones are left out with a [warning](./missing-data#warnings). Equal labels that are not neighbours (such as `%H:%M` over three days) all stay; add `%d` if you want the day shown.
- **Coarser data than the pattern:** the whole pattern is always written (`2026-01-01` even across years). When labels are too wide to fit, a coarser step is used until they do.
- **Tooltips and descriptions:** when the data has times of day and the pattern has no clock part, the time is added (`2026-12-28, 14:00`) in tooltips, and in the description when the chart covers a few days; if the pattern has a clock part, nothing is added. Otherwise the pattern is taken at its word, so `%b %Y` on daily data writes `Jan 2027` in tooltips too, without the day.
- Dates passed as `str` live on a category axis and are not changed.
- A pattern without a `%` date part (such as `yyyy-MM-dd`), with an unknown `%` part, or ending with `%` is ignored with a [warning](./missing-data#warnings), and the default labels are used.

### Time zones

Times are shown in UTC unless you give an offset. This chart shows them two hours ahead:

<<< ../../demo/src/docs.blood#time-zone

- The offset is fixed. It does not follow daylight saving.
- It moves a `Timestamp`, but never a `Date`: 5 March stays 5 March.
- `min` and `max` on a time axis are seconds since 1970-01-01 UTC. If every x is a `Date`, use the midnight of a day as if it were UTC.
- If your times are plain numbers of seconds, return `std.time.Timestamp { ns: (seconds * 1000000000.0).to_i64() }`, with the seconds as an `f64`.
