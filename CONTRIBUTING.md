# Contributing to redplot

## Set up a clone

Use macOS on Apple silicon, or Linux on x86-64 with Clang 19 or newer. From a fresh clone:

```sh
scripts/install-blood.sh
scripts/blood pkg fetch
scripts/blood check && scripts/blood test
```

The installer puts Blood 0.0.27 inside the clone. Use `scripts/blood` so the compiler matches `workspace.blood`. For live rendering on Linux, run `scripts/install-wgpu.sh` in the clone first. To work on the site, run `npm ci` and then `npm run dev` in `docs/`.

## Find your way around

- [core/](core/) builds a chart from layers, lays it out as a scene in pixels and exports it as SVG. It has no dependencies and uses no system capabilities, such as file or network access.
- [ui/](ui/) draws the same scene in Blood UI and sends events for selections, clicks and size changes.
- [candle/](candle/) shows how to build a candlestick layer with the public API.
- [demo/](demo/) holds chart examples, gallery generators and benchmarks.
- [docs/](docs/) holds the site, and [gallery/](gallery/) holds generated SVGs, chart HTML and `redplot.js`.

See [project conventions](AGENTS.md) and [Blood pitfalls](TRAPS.md) when editing the library.

## Add or change a chart

A custom chart can start with the [candlestick example](docs/guides/custom-layers.md). For a built-in chart, add an example to `demo/src/gallery.blood` and include its region on the chart page. Show the result in light and dark, explain the options and defaults, and record the layout rules. Add a test for the new behaviour and update the API reference for public changes.

## Check your change

| Change | Check |
| --- | --- |
| Blood code | `scripts/blood check`, then `scripts/blood test path/to/file.blood` for the affected files |
| Chart layout or maths | `scripts/snapshots.sh` and `python3 scripts/check-maths.py` |
| The page script or chart HTML | `scripts/snapshots.sh`, then `python3 scripts/check-dom.py` |
| Public declarations, examples or docs | `node docs/check-api.js`, plus `npm run build` in `docs/` for site changes |
| Live drawing or appearance | `scripts/look.sh`, then inspect `build/look/index.html` |
| Drawing or hover speed | `scripts/bench.sh` with other work stopped |
| README example or the API it uses | `scripts/install-check.sh` once the code it installs is committed |

`scripts/snapshots.sh` needs Node. It compares the gallery files and checks `redplot.script()` against the library. Inspect `build/snapshots` before running it with `--accept` to update the gallery. Leave the generated files to the script. The Python check independently works out groups, stacks, shares, histograms, pies, bubbles, heatmaps, range bands, box plots, log axes and reference lines.

`scripts/check-dom.py` needs Chrome or Chromium. It opens the gallery's HTML charts in a headless browser and checks their answers to the pointer, clicks and keys.

The New seeds workflow runs the random-chart test on 1,000 other seeds every week. When it fails, its log names the seed. Repeat it with `scripts/blood test core/src/random_tests.blood --seed <seed>`.

To see how large charts are reduced, build and run `scripts/blood build demo.dump.main --release -o build/dump`. It prints the layout time, shapes, path points and number of warnings of charts with up to 100,000 rows.

`scripts/look.sh` draws every chart in memory, for both SVG and Blood UI. Use `--against <commit>` to list live pictures that differ. On a pull request, the Install check workflow does this against the base, warns about differences without failing, and uploads the new pictures as the artifact `look`. On Linux, set up wgpu first. The README’s light and dark tooltip PNGs come from the `bar-line` chart at 640 × 320, scale 1, with a pointer move to (300, 150) in the headless `build/shots` program built by that script.

The chart designs draw inspiration from TanStack Charts and Apache ECharts.

## Commits and releases

Commit subjects follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), such as `feat: show values on bars` or `fix(ui): keep the tooltip inside the window`. A pull request with any other subject fails its checks. If you squash it, its title becomes the subject, so the title must follow them too.

| Commit | Version | Changelog |
| --- | --- | --- |
| `feat` | minor | Added |
| `fix` | patch | Fixed |
| `perf`, `revert` | patch | Changed |
| any type with `!`, such as `feat!`, or a `BREAKING CHANGE:` footer | major | Changed, with the text of the footer |
| `docs`, `test`, `ci`, `build`, `chore`, `style`, `refactor` | none | none |

Every push to `main` runs the Release workflow. When the checks pass and a commit since the last tag asks for a release, `scripts/release.py` sets the versions, writes the [changelog](CHANGELOG.md) from the commit subjects, pushes the commit and its tag, and publishes the GitHub release. Then the site is deployed. Run `scripts/release.py` to see the next version and its notes without changing anything. If a run fails, run its failed jobs again: that finishes a release that was left half done, and never makes a second one.
