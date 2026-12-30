# Contributing to redplot

## Set up a clone

Use macOS on Apple silicon, or Linux on x86-64 with Clang 19 or newer. From a fresh clone:

```sh
scripts/install-blood.sh
scripts/blood pkg fetch
scripts/blood check && scripts/blood test
```

The installer puts Blood 0.0.25 inside the clone. Use `scripts/blood` so the compiler matches `workspace.blood`. For live rendering on Linux, run `scripts/install-wgpu.sh` in the clone first. To work on the site, run `npm ci` and then `npm run dev` in `docs/`.

## Find your way around

- [core/](core/) builds a chart from layers, lays it out as a scene in pixels and exports it as SVG. It has no dependencies and uses no system capabilities, such as file or network access.
- [ui/](ui/) draws the same scene in Blood UI and sends events for selections, clicks and size changes.
- [candle/](candle/) shows how to build a candlestick layer with the public API.
- [demo/](demo/) holds chart examples, gallery generators and benchmarks.
- [docs/](docs/) holds the site, and [gallery/](gallery/) holds generated SVGs and hover tables.

See [project conventions](AGENTS.md) and [Blood pitfalls](TRAPS.md) when editing the library.

## Add or change a chart

A custom chart can start with the [candlestick example](docs/guides/custom-layers.md). For a built-in chart, add an example to `demo/src/gallery.blood` and include its region on the chart page. Show the result in light and dark, explain the options and defaults, and record the layout rules. Add a test for the new behaviour, update the API reference for public changes and add a changelog entry for changes users can see.

## Check your change

| Change | Check |
| --- | --- |
| Blood code | `scripts/blood check`, then `scripts/blood test path/to/file.blood` for the affected files |
| Chart layout or maths | `scripts/snapshots.sh` and `python3 scripts/check-maths.py` |
| Public declarations, examples or docs | `node docs/check-api.js`, plus `npm run build` in `docs/` for site changes |
| Live drawing or appearance | `scripts/look.sh`, then inspect `build/look/index.html` |
| Drawing or hover speed | `scripts/bench.sh` with other work stopped |
| README example or the API it uses | `scripts/install-check.sh` once the code it installs is committed |

`scripts/snapshots.sh` needs Node. It compares gallery pictures and hover tables and checks the site's hover script against the library. Inspect `build/snapshots` before running it with `--accept` to update the gallery. Leave the generated files to the script. The Python check independently works out groups, stacks, shares, histograms, pies, bubbles, heatmaps, range bands, box plots, log axes and reference lines.

`scripts/look.sh` draws every chart in memory, for both SVG and Blood UI. Use `--against <commit>` to list live pictures that differ. On Linux, set up wgpu first. The README’s light and dark tooltip PNGs come from the `bar-line` chart at 640 × 320, scale 1, with a pointer move to (300, 150) in the headless `build/shots` program built by that script.

The chart designs draw inspiration from TanStack Charts and Apache ECharts.

## Prepare a release

Set the version in both packages, the first heading in [CHANGELOG.md](CHANGELOG.md), the dependency tags and version in [README.md](README.md), and the version in [Get started](docs/get-started.md). Mark the versions since the last tag as released with this one. On the committed checkout on `main`, run `scripts/check-release.sh vX.Y.Z` before tagging. The Release check workflow checks the pushed tag again. When it passes, publish a GitHub release for the tag with the text from the changelog.
