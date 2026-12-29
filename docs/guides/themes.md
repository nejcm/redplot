# Themes

A style holds the colours of a chart. You pick one when you make the SVG or the live chart, so one chart can have several looks.

## Light and dark

`redplot.light()` and `redplot.dark()` are ready to use. The pictures on this site show both: switch the site's theme to compare them.

<Chart name="scatter" alt="Dots of trip time by distance, for bus and bicycle" />

## Your own colours

Give `redplot.themed` the colours of your page and your text. It mixes the grid, labels and tooltip from them, and picks the light or dark series colours and [heatmap](../charts/heatmap) scales by whether the text is brighter than the page:

<<< ../../demo/src/docs.blood#themed

The colour of one layer is its `color` option. Other parts of the look, such as line widths and fonts, cannot be changed yet.

## One SVG for light and dark

Give `Chart.svg` a second style as `dark`, and one file follows the reader's light or dark setting:

<<< ../../demo/src/docs.blood#svg-auto

Any two styles work, also your own from `redplot.themed`. This picture is such a file:

![Bars of monthly revenue with a line for the goal, in the colours of the reader's setting](../../gallery/bar-line-auto.svg)

Use it like any other picture, in an `<img>` or in Markdown, such as a README. Which look the reader sees:

- **In an `<img>`:** the one for the reader's system setting. If the page sets `color-scheme` in its CSS, newer browsers follow the page instead. So a page with its own light and dark switch needs both: `color-scheme: light` while it is light and `color-scheme: dark` while it is dark.
- **As inline SVG in the page:** always the one for the system setting. If your page has its own switch, use an `<img>`, or make two files and show the right one.
- **In a program that does not read CSS:** the light one, or whatever style you gave first.

A live chart does not need this: your app picks the style and calls `restyle`, as below.

## Follow the theme of a Blood UI app

`redplot.ui.style` makes a style from a `ui.Theme`. Blood UI does not announce a change of theme, so call `restyle` where your app changes it:

<<< ../../demo/src/docs.blood#restyle

## Paint the page

An SVG has its own background. A live chart does not: paint the page in the style's background colour, or the grid and the labels look too faint or too strong.

<<< ../../demo/src/docs.blood#page

## Differences between series

Colour is not the only difference between series. Lines and range bands also get their own dash, and scatter and bubble layers their own marker. Bars in a [group or stack](../charts/bar#groups-and-stacks) have the name of their series written on them where it fits, [heatmaps](../charts/heatmap) write values into cells where they fit and show six significant digits (or more when the range is narrow) in the tooltip, and [pies and donuts](../charts/pie) write names on slices where they fit and list shares in the legend where they fit. The exceptions are bars and histograms that overlap, and slices and heatmap cells too small for their text: see [Known limits](../known-limits#look).

Heatmaps use two colour-blind-safe scales: a one-way blue scale when all values are on one side of zero, and a two-way orange-to-blue scale meeting at neutral zero when values lie on both sides. Both scales invert in dark styles so larger values always stand out from the page.
