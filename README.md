<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="logo/redplot-dark.png">
    <img src="logo/redplot-light.png" alt="redplot" width="360">
  </picture>
</h1>

<p align="center">
  A charts library for <a href="https://github.com/anomalyco/blood">Blood</a>.<br>
  Put layers over your own records, then save the chart as SVG or show it live in an app.
</p>

### Default style

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="gallery/bar-stacked-dark.svg">
    <img src="gallery/bar-stacked.svg" alt="Monthly revenue stacked by shop, with a line for the plan" width="400">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="gallery/donut-dark.svg">
    <img src="gallery/donut.svg" alt="Costs of the month as a donut, with salaries just over half" width="400">
  </picture>
</p>

<p align="center">Use light or dark colours, or match your app’s theme.</p>

### Neon style

<p align="center">
  <img src="gallery/neon-bar.svg" alt="The same revenue chart with glowing bars and a bright plan line" width="400">
  <img src="gallery/neon-pie.svg" alt="The same donut with glowing slices" width="400">
</p>

<p align="center">Choose <code>redplot.neon()</code> for this look.</p>

<p align="center"><b><a href="https://nejcm.github.io/redplot/charts/">See all charts</a></b></p>

The documentation site has every chart with its code, guides, the API and the known limits. It goes online with the first release. Until then, run `npm ci` and `npm run dev` in `docs/` of a clone.

- **Charts** · Bars, stacks and waterfalls, lines and steps, areas, scatter and bubbles, histograms, box plots, heatmaps, pies and donuts, and range bars and bands.
- **Options** · Mix layers and add error bars, sparklines or labelled reference lines and bands. Choose number, category, time or log axes and custom formats.
- **Output** · Save a responsive SVG or show live tooltips, clicks, arrow keys and series highlighting. Set themes in Blood or JSON. The SVG package has no dependencies and needs no system access.

## Install

redplot 0.7 needs [Blood](https://github.com/anomalyco/blood#get-started) 0.0.25. Make an app with `blood new charts`, then run `cd charts`. Replace `package.blood` with this. For SVG alone, omit the last two dependencies.

<details>
<summary>package.blood</summary>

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

</details>

Before the first release, use `rev: "<full commit id>"` in place of both tag fields. You need access to the repository. If your app has a `workspace.blood`, put `toolchain` there.

Resolve the dependencies:

```sh
blood pkg lock
```

## Save a chart as SVG

Replace `main.blood` with this example. The bar and line read different fields from the same records.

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

Open `chart.svg` in a browser, or [add it to a web page or README](https://nejcm.github.io/redplot/guides/publishing-svg).

## Show it live

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/live-hover-dark.png">
    <img src="docs/images/live-hover.png" alt="Live chart with the April tooltip showing revenue 610 and goal 600" width="640">
  </picture>
</p>

Show monthly revenue against the goal in a window. Add `live.blood` beside `main.blood` and include the two live dependencies from the install step.

<details>
<summary>Live example and build commands</summary>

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

</details>

Move the pointer or use the arrow keys to read values. Handle a click to find the original rows, or call `Live.update` when your data changes. The [live chart guide](https://nejcm.github.io/redplot/guides/tooltips-and-clicks) shows both.

On macOS, live charts need Xcode Command Line Tools 16.3 or newer. On Linux, see the [wgpu-native and build setup](https://nejcm.github.io/redplot/get-started#your-first-live-chart).

## Documentation

- [Get started](https://nejcm.github.io/redplot/get-started) with an SVG and a live chart.
- [Axes and dates](https://nejcm.github.io/redplot/guides/axes), [themes](https://nejcm.github.io/redplot/guides/themes) and [missing data](https://nejcm.github.io/redplot/guides/missing-data).
- [redplot API](https://nejcm.github.io/redplot/api/redplot) and [redplot.ui API](https://nejcm.github.io/redplot/api/redplot-ui).

Export is SVG. Live charts run in Blood UI, and zoom and a second y axis are unavailable. Time axes use UTC or a fixed offset. See [known limits](https://nejcm.github.io/redplot/known-limits) for the full list.

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT licence](LICENSE)
