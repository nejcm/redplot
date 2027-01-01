---
description: Build pie and donut charts in Blood with redplot, with thin-slice spacing, centre totals and percentage legends.
---

# Pie and donut

`.pie` draws a circle with a slice for each name, running clockwise from the top in the order in which the names first appear.

<Chart name="pie" alt="A pie chart of visits by browser: Chrome 64%, Safari 19%, Edge 8%, Firefox 6%, Other 3%" />

<<< ../../demo/src/gallery.blood#pie

Each slice's angle is its share of the total. Rows with the same name are added up, and clicking a slice returns all of its rows.

## Options

Pass `hole` as a share of the radius, from 0 up to 1, excluding 1. The default of 0 draws a solid pie.

## Donut

Set `hole` above 0 to leave a hole in the middle. The total of the drawn slices stands in the hole. [`z_axis`](../guides/axes#values-off-the-axes) formats it and the slice values in tooltips, and `z_axis(title: ...)` names it below the number; if only the total fits, the title is left out, and if neither fits, nothing is drawn:

<Chart name="donut" alt="A donut chart of monthly costs in thousands of dollars: Salaries 52%, Rent 21%, Tools 15%, Travel 12%" />

<<< ../../demo/src/gallery.blood#donut

## Own colours

A pie uses the [theme's series colours](../guides/themes#a-theme-in-blood) in order, six by default. When it runs out, it repeats the list without the first colour. With just one colour, every slice gets it. You can also give each slice its own colour as a [custom layer](../guides/custom-layers):

<<< ../../demo/src/docs.blood#pie-custom

## When a bar chart is better

Pies work best for a few parts of one whole whose shares are far apart. Prefer a [bar](./bar) or [horizontal bar](./horizontal-bar) chart when:

- there are more than five or six categories
- several slices have nearly the same size, which angles make hard to compare
- you want to compare values across groups or over time, or show negative numbers

## Good to know

- Slice names and shares stand on each slice where they fit, falling back to the name alone or nothing. The legend appears from two slices on and lists as many slices with their share to one decimal as fit; a very long name is cut at the end.
- Zero rows draw no slice and cannot be selected, but stay in the legend as `0%`. Negative values are skipped with a [warning](../guides/missing-data#warnings), and `.None` adds nothing.
- A pie has no axes and cannot share its chart with other chart types. Two `.pie` calls combine into one circle.
- Slices are 2 pixels apart. Their outer corners are round, and in a donut the inner ones too. Small slices get smaller corners, and a single full circle has none.
- The gaps on both sides of a thin slice narrow to keep its colour visible at the outer edge. A slice thinner than a pixel may look faint.

## Check before you publish

- The slices are parts of one whole, so their sum means something.
- There are no more than about five, with [the rest as "Other"](../guides/sorting-and-other#merge-small-values-into-other).

## Reference

API: [`Chart.pie`](../api/redplot#chart-pie). Colours, line width and corners for the whole chart are in [Themes](../guides/themes).
