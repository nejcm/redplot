---
description: Build custom chart types in Blood using redplot public Mark, Pos and Target primitives, illustrated by the candlestick package.
---

# Custom layers

::: warning Experimental
Everything on this page may change before version 1.0.
:::

You can add a type of chart that redplot does not have. A layer is a list of marks at positions on the axes. redplot does the rest: axes, legend, tooltip, keyboard, SVG and live drawing. The built-in charts are made in the same way.

## Example: candlesticks

The `candle` package in the repository draws share prices: a thin line from the lowest to the highest price, and a box from the first to the last. To use it, copy the `redplot` line in your `package.blood`, and change its name and its `path` to `candle`.

<<< ../../candle/src/candle.blood#candle

Add the layer to a chart with `add`. The box shows the opening and closing prices. The thin line shows the day’s high and low.

<Chart name="candles" alt="Five daily candlesticks, with prices ranging from a low on Monday to a high on Thursday" />

<<< ../../demo/src/look.blood#candles

## Marks

A mark is one thing to draw:

| Function | Draws |
|---|---|
| `Mark.box(x0, x1, y0, y1)` | a filled box between two x and two y positions |
| `Mark.path(points)` | a line through points |
| `Mark.area(upper, lower)` | a filled band between two edges, with a line along the upper one |
| `Mark.band(upper, lower)` | a filled band between two edges, with a thin line along both |
| `Mark.point(at)` | a dot |
| `Mark.bubble(at, z)` | a circle whose area shows `z` |
| `Mark.cell(at, z)` | a cell of a grid whose colour shows `z`. Put a cell first in a layer so the chart gives the y axis categories |
| `Mark.slice(z, hole)` | a slice of a circle whose angle shows `z`. Each slice is its own layer, and `hole` defaults to 0 |
| `Mark.quartiles(x, five)` | a box from `five[1]` to `five[3]` with a median line at `five[2]` and whiskers out to `five[0]` and `five[4]`. A layer that holds one can only hold others and points, and stands beside other grouped layers |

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

`Target.new(at, row)` is a target at one point. Add `.z(pos)` for a bubble or a cell, so that its size or value appears in the tooltip and sets its pick radius or colour. For a slice, give `Target.new` the slice's name as x (`Pos.cat`) and its value as y (`Pos.num`).

`Target.box(x0, x1, y0, y1, rows)` covers a box and can stand for several rows, as a bin of a histogram does. Its dot is halfway between `x0` and `x1`, at `y1`. The tooltip gives both ends along x if they are different numbers or times, and both along y (once if they read the same) if any target of the layer starts away from zero.

Add `.values(named)` to list named numbers in the tooltip in place of the value at the target's dot, as box plots and candlesticks do. With `.SharedX` they are listed, without the name of their layer, together with the values of other layers at the same x.

`Pick` says how the pointer finds targets: `.SharedX` by x only, as bars and lines do, `.Nearest` in both directions, as dots do, or `.Inside` for a cell, slice or box that contains the pointer. On a grid (category y), arrow keys step along the row or column across all `.Inside` layers; on a pie, they go round the circle; on a numeric y axis, `.Inside` boxes use the usual arrow keys.

With `.SharedX`, boxes turn paler when another x is picked, as [bars](./tooltips-and-clicks#what-the-pointer-changes) do, and so do paths that stay at one x or within one category, such as the thin line of a candle and its flat body on a day that closes where it opened. With `.Nearest` and `.Inside` nothing turns paler.

[`.bar_values()`](../charts/bar#values-on-bars) skips targets whose tooltip lists named numbers. If every bar target has such a list, you get the “no room” warning. A list with no usable numbers leaves the usual tooltip and bar value.

To show a value on an overlaid bar, a `Target.new` point must match the box at the same index. The box must run from zero to the point's value. It must span the whole category or have the point's number or time at both x ends. For any other bar, use `Target.box` or redplot leaves out all bar values with a warning.

Use `Target.box` to keep values off overlaid boxes that would otherwise have no target or a `Target.new` point with its own list.

## Place

`.place(.Grouped)`, `.Stacked` or `.Percent` puts the layer beside or on top of the [other bars or areas](../charts/bar#groups-and-stacks). It works for two kinds of layers:

- boxes over a whole category (`shift` from -0.5 to 0.5), or with the same number or time as `x0` and `x1`
- areas whose lower edge is 0, which cannot be grouped

Boxes that start away from 0 can be grouped, but not stacked. Use a `Target.box` with the same ends to show both numbers on the bar and in the tooltip. A `Target.new` point shows only the end value.

All of the layer's marks must be of one kind. Any other layer is drawn as it is, with a [warning](./missing-data#warnings). The values come from the marks, and the row numbers from the targets with a value at the same x.

## Look

`color`, `dash`, `marker`, `step` and `horizontal` change a finished layer. `step` turns lines and the edges of areas into [steps](../charts/line#steps). Without a dash of its own, a layer with lines takes the next free pattern. Candlesticks call `.dash(.Solid)` to avoid that.

## Your own renderer

A scene’s shapes are ready to draw, with their final coordinates and colours. Append a shape before export to draw it on top. The example leaves extra room under the axis for a source note.

<<< ../../demo/src/docs.blood#scene-annotation

If you draw a `Scene` yourself, `Scene.hover` gives three lists. Draw `under` behind the chart and `over` in front of it. `changed` holds pairs of a place in `Scene.shapes` and the shape to draw there instead while the selection lasts. Use `Scene.pick` to get a selection from pixel coordinates, or `Scene.step` to move it by an arrow key. Call `Scene.glow` with the shape index to get the optional glow for that shape. See [selection and shape types](../api/redplot#scenes-and-selections).

## Warnings

`.warn("skipped 2 without a price")` adds a text to the scene's [warnings](./missing-data#warnings), after the layer's name. Use it for data your layer leaves out.

All functions are in the [API reference](../api/redplot#custom-layers).
