# Get started

This page takes you from an empty app to a chart saved as SVG, and then to a live chart in a window.

## Install

redplot 0.7 needs [Blood](https://github.com/anomalyco/blood#get-started) **0.0.25**. Make an app:

```sh
blood new charts
cd charts
```

Replace its `package.blood` with this. If you only want SVG, leave out the last two packages:

<!--@include: ../README.md#package-->

Then fetch them:

```sh
blood pkg lock
```

::: warning Before the first release
You need access to the repository until it is public. There is no `v0.7.0` tag yet: until then, use `rev: "<full commit id>"` in place of `tag: "v0.7.0"`.
:::

If your app has a `workspace.blood`, put the `toolchain` line there instead. If dependency resolution fails, check the ref and your access to the repository, then check that `blood --version` reports 0.0.25.

## Your first SVG chart

Replace `main.blood` with this, then build and run it:

<!--@include: ../README.md#svg-->

Open `chart.svg` in a browser. What the parts do:

- `.bar(...)` and `.line(...)` take your records, a function that gives the x value and one that gives the y value. [Range bars](./charts/range-bar) and [range bands](./charts/range-band) take two y values. [Bubbles](./charts/bubble) take a size as well, and [heatmaps](./charts/heatmap) take a value for each cell’s colour. [Pies](./charts/pie) take a name and a value, and [histograms](./charts/histogram) take the value to count.
- Text needs `.clone()`, because Blood does not let these functions return borrowed text. Numbers do not.
- The x value is text here, so the axis has categories. Numbers, `std.time.Date` and `std.time.Timestamp` give [other kinds of axes](./guides/axes). An optional y value of `.None` [leaves a gap](./guides/missing-data).
- Use [`by`](./charts/combined#one-table-many-series) to split one set of records by a field, and add `place: .Grouped` or `.Stacked` for [side-by-side or stacked bars](./charts/bar#side-by-side).
- `redplot.light()` is the look. There are also `redplot.dark()`, `redplot.neon()` and [your own colours](./guides/themes). One file can also [follow the reader's light or dark setting](./guides/themes#one-svg-for-light-and-dark).

### SVGs that resize with the page

[Publish the SVG](./guides/publishing-svg#on-a-web-page) in a README or web page, with sizing and light and dark options.

## Your first live chart

On **macOS** you need the Xcode Command Line Tools, 16.3 or newer.

On **Linux** you need `wgpu-native` v29 and the other packages in [Blood UI's list](https://github.com/anomalyco/blood/blob/v0.0.25/pkg/ui/README.md). Without them the program builds, but exits with status 2 instead of opening a window.

Add `live.blood` beside `main.blood`, then build and run it:

<!--@include: ../README.md#live-->

::: details wgpu-native on Linux x86-64
A clone of redplot can download it for you. Run `scripts/install-wgpu.sh` in the clone, then use this in place of the build command above:

```sh
BLOOD_CC="/path/to/redplot/.wgpu/bin/wgpu-cc" blood build charts.live.main -o live
```
:::

Move the pointer over the bars to see the tooltip. What the parts do:

- `redplot.ui.prepare` lays the chart out once. Keep the result in your state. Moving the pointer does not lay it out again.
- `redplot.ui.show` draws it. Your state holds what is selected, and you pass it in as `s.hover`.
- `.Hover` arrives when another value is selected, and `.Resized` after the chart's size changed, with the next pointer or key input on it that sends nothing else.
- The `_ => {}` arm is required, because later versions may send more events.
- The chart does not [paint the page](./guides/themes#paint-the-page) behind it.

## Where to go next

- [Choose a chart](./guides/choosing-a-chart) or [browse all examples](./charts/).
- [Themes](./guides/themes), [axes](./guides/axes) and [missing data](./guides/missing-data) for styling and checking your chart.
- [Tooltips and clicks](./guides/tooltips-and-clicks), to react to a click and to show new data
- [Known limits](./known-limits)
- [Contributing](https://github.com/nejcm/redplot/blob/main/CONTRIBUTING.md) explains how to set up a clone and check changes.
