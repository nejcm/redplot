<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="logo/redplot-dark.png">
    <img src="logo/redplot-light.png" alt="redplot" width="480">
  </picture>
</h1>

A charts library for [Blood](https://github.com/anomalyco/blood). Build a chart by adding layers over your own records, then save it as SVG or show it live in a Blood UI app, with tooltips, clicks and arrow keys.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="gallery/bar-line-dark.svg">
  <img src="gallery/bar-line.svg" alt="Bars of monthly revenue with a line for the goal" width="640">
</picture>

- Bars, horizontal bars, lines, areas, scatter dots and bubbles, which can share one chart.
- Bars side by side, stacked or as shares of 100%, and stacked areas.
- Step lines, histograms, box plots, heatmaps, pies and donuts, range bands, and bars between two values, which also make waterfalls.
- Error bars for values with a low and a high end, and sparklines for table cells.
- In a live chart, highlight a series with the pointer or arrow keys using `highlight: true`.
- Reference lines and shaded bands with labels, and SVGs that resize with the page.
- Number, category and time axes, chosen by the type of your x values, with formats for dates and numbers and a logarithmic scale.
- Light, dark, neon, or matched to your app's theme, and changed with a few settings or a JSON file.
- The core package has no dependencies and no access to files, network or anything else outside.

## Install

redplot 0.7 needs Blood 0.0.25. Make an app with `blood new charts`, go into its folder and replace `package.blood` with:

<!-- #region package -->
<!-- install-check: package.blood -->
```blood
Package {
    name: "charts"
    entry: "charts.main"
    toolchain: "0.0.25"
    deps: [
        Dep { name: "redplot", source: .Git { url: "https://github.com/nejcm/redplot.git", tag: "v0.7.0", path: "core" } }
        // Only for live charts:
        Dep { name: "redplot.ui", source: .Git { url: "https://github.com/nejcm/redplot.git", tag: "v0.7.0", path: "ui" }, allow_ffi: true }
        Dep { name: "ui", source: .Blood, allow_ffi: true, allow_callbacks: ["blood_ui_live_relayout_cb"] }
    ]
}
```
<!-- #endregion package -->

Then run `blood pkg lock`. In an app that has a `workspace.blood`, `toolchain` goes there instead.

## Save a chart as SVG

Replace `main.blood` with:

<!-- #region svg -->
<!-- install-check: main.blood -->
```blood
namespace charts

struct Month { name: str, revenue: f64, goal: f64 }

fn chart() -> redplot.Chart {
    let months: Vec<Month> = [
        Month { name: "Jan", revenue: 420.0, goal: 450.0 }, Month { name: "Feb", revenue: 515.0, goal: 475.0 },
        Month { name: "Mar", revenue: 480.0, goal: 500.0 }, Month { name: "Apr", revenue: 610.0, goal: 600.0 },
    ]
    redplot.new()
        .bar(months, { r => r.name.clone() }, { r => r.revenue }, name: "Revenue")
        .line(months, { r => r.name.clone() }, { r => r.goal }, name: "Goal")
        .title("Revenue against goal")
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out(chart().svg(640.0, 320.0, redplot.light()))?
}
```

```sh
blood build charts.main -o chart
./chart > chart.svg
```
<!-- #endregion svg -->

Each layer takes its own records, a function for x and a function for y. Range bars and range bands take two for y, bubbles and heatmaps also take a value for size or colour, pies take a name and a value, and a histogram takes one for the value it counts. Text needs `.clone()`. An x that is a number gives a number axis, text gives categories, and a `std.time.Date` or `std.time.Timestamp` gives a time axis. A y may be an `Option` of a number, where `.None` leaves a gap. If one table holds many series, `by: { r => r.shop.clone() }` draws one for each name, and `place: .Stacked` or `place: .Grouped` puts their bars on top of each other or side by side. `.y_axis(prefix: "$", format: .Compact)` writes 1500 as $1.5k. Pass `resize: true` to `.svg(...)` for a picture that fills the width of its place on a page.

## Show it live

Add `live.blood` beside it:

<!-- #region live -->
<!-- install-check: live.blood -->
```blood
namespace charts.live

struct State { chart: redplot.ui.Live, hover: Option<redplot.Selection> }
@derive(Copy, Eq) enum Msg { Chart(redplot.ui.Event) }

fn draw(s: State, mut v: ui.View<Msg>) {
    let (w, h) = (v.width().to_f64(), v.height().to_f64())
    redplot.ui.show(s.chart, mut v, "chart", s.hover, { e => Msg.Chart(e) }, w: w, h: h)
}

fn on(mut s: State, move msg: Msg, move cmds: ui.Cmds<Msg>) -> ui.Cmds<Msg> {
    match msg { .Chart(e) => match e {
        .Hover(sel) => { s.hover = sel }
        .Resized { w, h } => { s.chart.resize(w, h) }
        _ => {}
    } }
    move cmds
}

pub fn main() -> u8 needs { std.sys.Stdio } {
    provide { ui.WindowHost } {
        let window = ui.Window.open(800.0, 400.0, "Charts", .Light, ui.SurfaceMode.Standard {})
        if !window.is_open() { return 2u8 }
        let scene = ui.Scene.open<Msg>(64, 800.0, 400.0)
        let chart = redplot.ui.prepare(charts.chart(), 800.0, 400.0, redplot.light(), redplot.ui.fonts(window))
        for w in chart.scene().warnings { std.sys.Stdio.eprintln(w) }
        let state = State { chart: move chart, hover: .None }
        window.run_with(mut scene, mut state, 16u64, draw, on)
        window.close()
        0u8
    }
}
```

```sh
blood build charts.live.main -o live
./live
```
<!-- #endregion live -->

- `warnings` names the values and settings redplot could not use, such as a NaN. The chart itself never shows them. In a program without a live chart, read `chart().scene(640.0, 320.0, redplot.light(), redplot.estimate).warnings`.
- When your data changes, call `s.chart.update(new_chart)`. When your theme changes, call `s.chart.restyle(redplot.ui.style(theme))` with your `ui.Theme`.
- `.Click(sel)` arrives for a click, Enter or Space. `s.chart.scene().rows(sel)` gives the row numbers in your records.

**macOS** needs Xcode Command Line Tools 16.3 or newer for live charts.

**Linux** needs `wgpu-native` v29 and the packages in [Blood's list](https://github.com/anomalyco/blood/blob/v0.0.25/pkg/ui/README.md). Without them the program builds, then exits with status 2. On x86-64, `scripts/install-wgpu.sh` in a clone of this repository downloads `wgpu-native` into that clone. Then build with `BLOOD_CC=<clone>/.wgpu/bin/wgpu-cc blood build charts.live.main -o live`.

## Known limits

- Only Blood 0.0.25 works.
- Not included yet: zoom and PNG files.
- Blood UI has no screen reader support on Linux.
- Time axes are in UTC or at a fixed offset, without daylight saving.
- Overlapping bar layers differ only by colour, and in groups and stacks a series' name is written on a bar only where it fits.
- In sparse scatter charts with three or more series, the arrow keys may not reach every dot.
- Two charts in one app each need their own message and their own state.
- A node of your own over a chart also covers its tooltip.
- With about nine heavy charts in one window, a tooltip can end up under a line.
- Data changed outside `on` shows only after `invalidate()` on your `ui.Scene`.
- A function that returns a constant needs its type: `{ r => 4.0f64 }`.
- A `match` on `redplot.ui.Event` must end with `_ =>`, because later versions may add events.

## More

The documentation site has every chart with its code, guides, the API and the full list of limits, and its charts can be tried in the browser. Its source is in [`docs/`](docs/). [CHANGELOG.md](CHANGELOG.md) lists what is new in each version.

redplot's charts are inspired by other libraries, such as TanStack Charts and Apache ECharts.

## Working on redplot

In a fresh clone, on macOS, or on Linux with Clang 19 or newer:

```sh
scripts/install-blood.sh    # Blood 0.0.25, into this folder only
scripts/blood pkg fetch
scripts/blood check && scripts/blood test
```

- `scripts/snapshots.sh` compares the pictures and hover tables in `gallery/` with new ones, checks the documentation site's hover script against the library, and `--accept` replaces `gallery/`. It needs Node.
- `scripts/check-maths.py` works out groups, stacks, shares, histograms, pies, bubbles, heatmaps, range bands, box plots, log axes and reference lines again in Python and compares them with the charts.
- `node docs/check-api.js` compares the API reference with the code.
- `scripts/check-release.sh vX.Y.Z` checks, before a release is tagged, that the packages, the changelog, the README and the docs name that version and that the commit is on `main`. A pushed tag is checked again, with everything else, by the `Release check` workflow.
- `scripts/look.sh` puts every chart, SVG and live, on one page; with `--against <commit>` it also lists the live pictures that differ from that commit's. On Linux, run `scripts/install-wgpu.sh` first.

MIT licence.
