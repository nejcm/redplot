# Custom layers

::: warning Experimental
Everything on this page may change before version 1.0.
:::

You can add a type of chart that redplot does not have. A layer is a list of marks at positions on the axes. redplot does the rest: axes, legend, tooltip, keyboard, SVG and live drawing. The built-in charts are made in the same way.

## Example: candlesticks

The `candle` package in the repository draws share prices: a thin line from the lowest to the highest price, and a box from the first to the last. To use it, copy the `redplot` line in your `package.blood`, and change its name and its `path` to `candle`.

<<< ../../candle/src/candle.blood#candle

Add the layer to a chart with `add`:

<<< ../../demo/src/docs.blood#candle-use

## Marks

A mark is one thing to draw:

| Function | Draws |
|---|---|
| `Mark.box(x0, x1, y0, y1)` | a filled box between two x and two y positions |
| `Mark.path(points)` | a line through points |
| `Mark.area(upper, lower)` | a filled band between two edges, with a line along the upper one |
| `Mark.point(at)` | a dot |

## Positions

| Function | Position |
|---|---|
| `Pos.num(n)` | a number |
| `Pos.cat(name, shift)` | a category. `shift` moves within its band, from -0.5 at its start to 0.5 at its end |
| `Pos.time(seconds)` | a moment, in seconds since 1970-01-01 UTC |
| `Pos.day(date)` | a calendar day |
| `Pos.missing()` | the y of a row without a value |

`At.new(x, y)` makes a point from two positions.

## Targets

A target is a place that can be selected, together with the number of its row. Add one for each row, also for rows without a value, with `Pos.missing()` as their y. Then a selection stays on the same row when the data changes.

`Pick` says how the pointer finds targets: `.SharedX` by x only, as bars and lines do, or `.Nearest` in both directions, as dots do.

## Look

`color`, `dash`, `marker` and `horizontal` change a finished layer. Without a dash of its own, a layer with lines takes the next free pattern. Candlesticks call `.dash(.Solid)` to avoid that.

All functions are in the [API reference](../api/redplot#custom-layers).
