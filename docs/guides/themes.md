# Themes

A style holds the colours and sizes of a chart. You pick one when you make the SVG or the live chart, so one chart can have several looks.

## Light and dark

`redplot.light()` and `redplot.dark()` are ready to use. The pictures on this site show both: switch the site's theme to compare them. Both use the same six series colours in this order: violet, coral, sky blue, pink, amber and teal. A few of them are slightly darker or lighter in one of the two.

<Chart name="scatter" alt="Dots of trip time by distance, for bus and bicycle" />

## Your own colours

Give `redplot.themed` the colours of your page and your text. It mixes the grid, labels and tooltip from them, and picks the light or dark series colours and [heatmap](../charts/heatmap) scales by whether the text is brighter than the page:

<<< ../../demo/src/docs.blood#themed

To change just one layer, set its `color` option.

## A theme in Blood

Start with light or dark and set only what you want to change. Here the lines are 3 pixels wide:

<<< ../../demo/src/docs.blood#theme-blood

Use the same style in `redplot.ui.prepare` or pass it to `Live.restyle` to change a live chart.

In Blood, `background`, `text`, `muted` and `grid` count as opaque. Translucent `series` colours mix with the background just like a layer’s `color`.

## A theme in JSON

Your app can read the settings from a file. Here they are in a string:

<<< ../../demo/src/docs.blood#theme-json

To read a file, add `.Fs` to the `caps` in your app's `package.blood`. This function changes a live chart, or keeps the old look and returns the message to show if the settings are wrong:

<<< ../../demo/src/docs.blood#theme-file

Colours are `#rrggbb`, with six hex digits and no opacity. An empty object gives the light style. The fields of [Theme](../api/redplot#theme) work in this order, however you write them:

1. `base` picks `"light"` or `"dark"`.
2. If you set `background` or `text`, the other comes from the base unless you set both. The pair works like `themed` above. A dark `background` on the light base needs a light `text` too, or the text stays dark. The same goes for a light `background` on the dark base.
3. `muted` replaces the colour of axis labels and legend text, and `grid` replaces the grid colour. A list of one or more colours in `series` replaces the whole set of series colours. An empty list keeps the set. A pie with more slices than colours [repeats them in its own way](../charts/pie#own-colours).

`line_width` and `bar_radius` are in pixels. A width of zero or less, a negative radius or either size above 10,000,000 leaves the setting alone. `area_opacity` runs from 0 (clear) to 1 (solid). Values outside that range stop at the nearer end. A NaN in Blood leaves the setting alone.

`font` sets the SVG font family. An empty string keeps the default. A live chart uses the fonts you give it separately.

`bar_radius` is the most that a corner is rounded: never more than a quarter of a bar's width or half its height, so tiny bars keep their true height. It also rounds the boxes of box plots, the slices of pies and the keys in the legend. 0 makes them square. Heatmap cells keep their small corners.

`area_opacity` is the fill at the highest point of a plain [area](../charts/area), which fades to clear at zero. Stacked areas and range bands have it everywhere.

You can leave out any field. For fields marked `Option`, `null` also leaves them unset. Unknown or repeated keys, wrong types, unknown bases, bad colours, comments and trailing commas give a `std.json.Bad` error. Call `bad.format_in(text)` on the error to see the line, column and, when known, the field.

## One SVG for light and dark

Give `Chart.svg` a second style as `dark`, and one file follows the reader's light or dark setting:

<<< ../../demo/src/docs.blood#svg-auto

Any two styles work. Only the colours come from the second style. The font, sizes and area opacity stay the same. This picture is such a file:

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

Heatmaps use two colour-blind-safe scales: a one-way violet scale when all values are on one side of zero, and a two-way orange-to-blue scale meeting at neutral zero when values lie on both sides. Both scales invert in dark styles so larger values always stand out from the page.
