---
description: Plot plain, stepped, stacked and 100% share area charts in Blood with redplot.
---

# Area

`.area` fills the space between zero and y, with a line along the values.

<Chart name="area" alt="A filled area of signups per week" />

<<< ../../demo/src/gallery.blood#area

## Options

| Option | Meaning | Without it |
|---|---|---|
| `name` | The name in the legend, the tooltip and the description | no name |
| `by` | A function that names the series of a row, for [many series from one table](./combined#one-table-many-series) | one series |
| `place` | [`.Stacked`](#stacked) puts the areas of several layers on top of each other, and `.Percent` does so as shares of 100% | `.Overlaid`: over each other |
| `color` | The colour of the layer, as `.Some(redplot.Rgba { ... })` | the next colour of the style |
| `dash` | How the line along the values is broken up: `.Solid`, `.Dashed`, `.Dotted` or `.DashDot` | `.Auto`: a pattern no earlier layer has, the first one solid |
| `marker` | The shape of a lone dot, which is a value with a gap on both sides | a circle |
| `step` | [Steps](#steps) instead of slanted edges | `false` |
| `error_bar` | The two ends of an [error bar](./error-bars) for each row, except on stacked and 100% areas | none |
| `horizontal` | Runs x down the left side; the first layer decides for the whole chart | `false` |

<<< ../../demo/src/docs.blood#area-line

## Stacked

With `place: .Stacked` on each layer, every area starts at the upper edge of the one before it, and the top edge shows the sum:

<Chart name="area-stacked" alt="Weekly visits from search, social media and direct links on top of each other" />

<<< ../../demo/src/gallery.blood#area-stacked

- `.Percent` shows shares of 100% instead, as [bars](./bar#shares-of-100) do.
- A missing value counts as zero, so a stacked area has no gaps. The same goes for an x that only another layer has.
- Points are connected along the axis, whatever the order of the rows, and several rows of one series at the same x are added up.
- If values change between positive and negative, use stacked bars. Areas can overlap where they cross zero.

## Shares of 100%

Use `place: .Percent` to show how the shares change over time. The rules are the same as for [100% bars](./bar#shares-of-100). The picture uses `three_areas(.Percent, false)`.

<Chart name="area-percent" alt="Three regions’ shares of daily sales add up to 100% each day" />

<<< ../../demo/src/look.blood#area-modes

## Steps

With `step: true` a value holds until the next x, as in a [stepped line](./line#steps):

<<< ../../demo/src/docs.blood#area-step

Hovering shows the nearest point, so past the middle of a flat part it is the next one.

Here is the same data as above with `three_areas(.Stacked, true)`.

<Chart name="area-stacked-steps" alt="Stepped areas for three regions stacked to show daily total sales" />

In a stack, the first area decides for all of them, because they share their edges. A later area that asks for steps by itself gets a [warning](../guides/missing-data#warnings).

## Good to know

- The y axis always includes zero.
- Rows are connected in the order you give them, and a missing value leaves a gap. [Stacked](#stacked) areas do neither.
- Without `place`, an area fades from its point furthest from zero to clear at zero. Stacked areas do not fade.
- Without `place`, areas overlap. They are translucent, so you can see one through another.

## Check before you publish

- Overlaid areas are few, two or three, so that each can still be followed.
- In a stack, no missing value passes for a real zero.

## Reference

API: [`Chart.area`](../api/redplot#chart-area). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
