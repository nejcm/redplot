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

If your app has a `workspace.blood`, put the `toolchain` line there instead.

## Your first SVG chart

Replace `main.blood` with this, then build and run it:

<!--@include: ../README.md#svg-->

Open `chart.svg` in a browser. What the parts do:

- `.bar(...)` and `.line(...)` take your records, a function that gives the x value and one that gives the y value.
- Text needs `.clone()`, because Blood does not let these functions return borrowed text. Numbers do not.
- The x value is text here, so the axis has categories. A number or a date gives [another kind of axis](./guides/axes).
- `redplot.light()` is the look. There are also `redplot.dark()`, `redplot.neon()` and [your own colours](./guides/themes). One file can also [follow the reader's light or dark setting](./guides/themes#one-svg-for-light-and-dark).

### SVGs that resize with the page

Pass `resize: true` to make the picture as wide as its container on a page while keeping its proportions:

<<< ../demo/src/docs.blood#svg-resize

This writes `width="100%"` with no `height` and keeps the `viewBox`. Text grows and shrinks with the picture (a chart laid out at 640 px and shown at 390 px has text of about 7 px), so pick `w` near the width most readers see and set a `max-width` in your page's CSS.

## Your first live chart

On **macOS** you need the Xcode Command Line Tools, 16.3 or newer.

On **Linux** you need `wgpu-native` v29 and the other packages in [Blood UI's list](https://github.com/anomalyco/blood/blob/v0.0.25/pkg/ui/README.md). Without them the program builds, but exits with status 2 instead of opening a window.

Add `live.blood` beside `main.blood`, then build and run it:

<!--@include: ../README.md#live-->

::: details wgpu-native on Linux x86-64
A clone of redplot can download it for you. Run `scripts/install-wgpu.sh` in the clone, then use this in place of the build command above:

```sh
BLOOD_CC=<clone>/.wgpu/bin/wgpu-cc blood build charts.live.main -o live
```
:::

Move the pointer over the bars to see the tooltip. What the parts do:

- `redplot.ui.prepare` lays the chart out once. Keep the result in your state. Moving the pointer does not lay it out again.
- `redplot.ui.show` draws it. Your state holds what is selected, and you pass it in as `s.hover`.
- `.Hover` arrives when another value is selected, and `.Resized` after the chart's size changed, with the next pointer or key input on it that sends nothing else.
- The `_ => {}` arm is required, because later versions may send more events.
- The chart does not [paint the page](./guides/themes#paint-the-page) behind it.

## Where to go next

- [All charts](./charts/), each with its picture and code
- [Tooltips and clicks](./guides/tooltips-and-clicks), to react to a click and to show new data
- [Known limits](./known-limits)
