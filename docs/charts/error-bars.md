---
description: Add low and high error bar intervals to bar, line, area and scatter layers in Blood with redplot.
---

# Error bars

An error bar shows an interval around a value. Say in the title or series name what it means, such as a 95% confidence interval or one standard deviation.

<Chart name="error-bars" alt="Mean response and one standard deviation for two groups at each dose" />

<<< ../../demo/src/gallery.blood#error-bars

## Options

Give `error_bar` a function that returns `.Some((low, high))` in y-axis units. The ends can be different distances from the value. Return `.None` for a row without an interval. The default is no interval for any row.

Each error bar runs through the middle of its own bar, even in a group. The line is 1.5 pixels thick. Its caps are 8 pixels wide at most and stay within the bar's width. On horizontal charts the interval runs left to right. The axis includes both ends.

On bars, [`.bar_values()`](./bar#values-on-bars) writes the bar's value beyond the interval.

## Plus or minus one amount

Subtract the amount from the value for the low end and add it for the high end.

<Chart name="error-dots" alt="Mean response at each dose, with one standard deviation above and below each dot" />

<<< ../../demo/src/gallery.blood#error-dots

The same option works on lines and plain areas. The interval sits at the row's x, behind the line or dot. If two series of dots share an x, their intervals overlap. Shift their x values slightly or use grouped bars. For many points a [range band](./range-band) is easier to read.

## Missing and unusual values

- A missing or unusable value has no error bar. Reversed ends are swapped. Equal ends give one cap.
- A NaN, infinite or too large end leaves out the interval, as does an end at or below zero on a logarithmic y axis. The value stays.
- If the value lies outside the interval, redplot draws the ends as given and warns. Check that you gave two ends instead of a distance.
- Overlapping bars keep one interval per row. When a grouped bar adds up several rows, redplot leaves out their intervals with a warning.
- Stacks, including 100% stacks, range bars, range bands, box plots and bubbles ignore intervals with a warning. Heatmaps, pies and histograms have no `error_bar` option.

## Check before you publish

- The title or the series name says what the interval means: standard deviation, standard error, confidence interval or range.
- Every series uses the same kind of interval.

## Reference

API: [`Options`](../api/redplot#options).
