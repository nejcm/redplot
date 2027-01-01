---
description: Add horizontal or vertical reference lines and shaded target bands to redplot charts in Blood.
---

# Reference lines and bands

Add a line or a shaded band at a value on either axis to mark a goal, a usual range or an event.

<Chart name="reference-lines" alt="Bars of monthly revenue with a dashed line for the goal at 700, a shaded band from 400 to 500, and a vertical dashed line at March for a new shop" />

This uses `sales()` from [Bar](../charts/bar):

<<< ../../demo/src/gallery.blood#reference-lines

## The four calls

| Call | Draws |
|---|---|
| `.y_line(at)` | A line across the chart at `at` on the y axis |
| `.y_band(from, to)` | A shaded band between `from` and `to` on the y axis |
| `.x_line(at)` | A line at a category, number or time on the x axis |
| `.x_band(from, to)` | A shaded band between two places on the x axis |

All four take the same options:

| Option | Meaning | Without it |
|---|---|---|
| `label` | A text outside the plot beside the line or band | no label |
| `color` | The colour of the line or band, as `.Some(redplot.Rgba { ... })`. A band draws it at 15% opacity | the text colour for lines, muted for bands |
| `dash` | `.Solid`, `.Dashed`, `.Dotted`, `.DashDot`, or `.Auto` (solid). Ignored by bands | `.Dashed` |

## Categories, numbers and dates

On a category axis, `x_line` sits in the middle of the category, and `x_band` covers the whole width of every category from the first to the second. A category that no row has is ignored with a [warning](./missing-data#warnings).

`x_line` and `x_band` accept any x type: text, numbers, `std.time.Date` or `std.time.Timestamp`. Because they are generic, a bare number needs its type: write `.x_line(3.0f64)` or `.x_line(6u64)`. `y_line` and `y_band` always take `f64`, so `.y_line(700.0)` needs no suffix.

<<< ../../demo/src/docs.blood#reference-numbers

Dates and times use the same type as the x values, and follow `utc_offset` on a time axis:

<<< ../../demo/src/docs.blood#reference-dates

A band between two dates runs from midnight to midnight; to shade whole days, end it at the next day.

## Labels

Labels stand outside the plot so they never cover data: to the right for lines and bands across the screen, and in a row above the plot for those running down it.

- Long labels are cut with `…` at a quarter of the chart's width, or at the room left in a fixed right margin.
- A label near an edge is moved so that it stays inside the chart.
- If two labels would overlap, or a fixed margin (`margins(right: ...)`) leaves no room, the later label is left out with a [warning](./missing-data#warnings). The line or band stays, and the chart's description still names every one in call order.

## Good to know

- Every usable line and band widens its axis so it is never cut off.
- Bands are drawn under the grid, and lines over all layers with a background edge over bars and box plots.
- Reference lines and bands do not appear in the legend, tooltips or arrow-key navigation.
- In a [horizontal chart](../charts/horizontal-bar), lines and bands turn with their axis.
- On a [100% stacked chart](../charts/bar#shares-of-100), the y axis counts shares, so half is `0.5`.
- On a [heatmap](../charts/heatmap) or a [pie](../charts/pie), all four are ignored with a warning.
- A chart without data stays "No data" and shows no reference lines or bands.
