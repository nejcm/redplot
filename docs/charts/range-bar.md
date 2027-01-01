---
description: Plot low-to-high interval bars for each row in Blood with redplot range_bar charts, such as daily temperature ranges.
---

# Range bar

`.range_bar` draws a bar from one value to another for each row, such as the lowest and the highest.

<Chart name="bar-range" alt="Bars from the lowest to the highest temperature of each day of a week" />

<<< ../../demo/src/gallery.blood#bar-range

It takes three functions: x, the value where the bar starts, and the value where it ends. Either value may be the larger one.

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, for [many series from one table](./combined#one-table-many-series) | one series |
| `place` | `.Grouped` puts the bars of several layers [side by side](./bar#side-by-side) | `.Overlaid`: over each other |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

Range bars do not stack, and have no lines or dots. So `.Stacked`, `.Percent`, `step`, `dash` and `marker` are ignored with a [warning](../guides/missing-data#warnings).

A colour of your own:

<<< ../../demo/src/docs.blood#range-bar-color

## Waterfall

A waterfall shows how an amount grows and shrinks from step to step. Each bar starts where the one before it ended, and `by` gives rises and falls their own colour and name:

<Chart name="waterfall" alt="A waterfall of the cash in the bank, from an opening amount through five months of rises and falls" />

<<< ../../demo/src/gallery.blood#waterfall

## Good to know

- [`.bar_values()`](./bar#values-on-bars) and the tooltip show both ends, once if they read the same. If every bar in the layer starts at zero, both show only the other end.
- The y axis does not have to include zero. Set `min: .Some(0.0)` on [the y axis](../guides/axes#titles-ends-and-ticks) if it should.
- The tooltip keeps the order you give, as in `10 to 40`.
- A row without one of its two values has no bar.
- Several rows at the same x keep a bar each. Nothing is added up.

## Check before you publish

- The title or the series name says what the two ends are, such as lowest and highest.
- In a waterfall, the first bar shows the opening amount, so the steps have something to start from.

## Reference

API: [`Chart.range_bar`](../api/redplot#chart-range-bar). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
