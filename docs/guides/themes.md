# Themes

A style holds the colours of a chart. You pick one when you make the SVG or the live chart, so one chart can have several looks.

## Light and dark

`redplot.light()` and `redplot.dark()` are ready to use. The pictures on this site show both: switch the site's theme to compare them.

<Chart name="scatter" alt="Dots of trip time by distance, for bus and bicycle" />

## Your own colours

Give `redplot.themed` the colours of your page and your text. It mixes the grid, labels and tooltip from them, and picks the light or dark series colours and [heatmap](../charts/heatmap) scales by whether the text is brighter than the page:

<<< ../../demo/src/docs.blood#themed

The colour of one layer is its `color` option. Other parts of the look, such as line widths and fonts, cannot be changed yet.

## Follow the theme of a Blood UI app

`redplot.ui.style` makes a style from a `ui.Theme`. Blood UI does not announce a change of theme, so call `restyle` where your app changes it:

<<< ../../demo/src/docs.blood#restyle

## Paint the page

An SVG has its own background. A live chart does not: paint the page in the style's background colour, or the grid and the labels look too faint or too strong.

<<< ../../demo/src/docs.blood#page

## Differences between series

Colour is not the only difference between series. Lines and range bands also get their own dash, and scatter and bubble layers their own marker. Bars in a [group or stack](../charts/bar#groups-and-stacks) have the name of their series written on them where it fits, [heatmaps](../charts/heatmap) write values into cells where they fit and show six significant digits (or more when the range is narrow) in the tooltip, and [pies and donuts](../charts/pie) write names on slices where they fit and list shares in the legend where they fit. The exceptions are bars and histograms that overlap, and slices and heatmap cells too small for their text: see [Known limits](../known-limits#look).

Heatmaps use two colour-blind-safe scales: a one-way blue scale when all values are on one side of zero, and a two-way orange-to-blue scale meeting at neutral zero when values lie on both sides. Both scales invert in dark styles so larger values always stand out from the page.
