# AGENTS.md

redplot is a charts library written in [Blood](https://github.com/anomalyco/blood). [README.md](README.md) shows how it is used and how to set up a clone. `docs/` is the source of the documentation site.

- `core/`: the package `redplot`. A `Chart` holds layers of marks in data values. `Chart.scene` lays it out as a `Scene` of shapes in pixels, which `Scene.svg` writes as text.
- `ui/`: the package `redplot.ui`. It draws the same `Scene` live in a Blood UI window, with tooltips, clicks and keys.
- `candle/`: a candlestick layer made only with public functions. It proves that custom layers work from outside.
- `demo/`: the gallery, the examples in the docs, the benchmarks and the programs behind the scripts.

## Blood

Blood is new and can change with every version, so do not write it from memory or by analogy with Rust. This repository uses 0.0.25 only. Always run `scripts/blood`, never a `blood` from elsewhere. In a new clone or worktree, run `scripts/install-blood.sh` and `scripts/blood pkg fetch` first.

The compiler has its guide built in: `scripts/blood guide <topic>` prints these pages offline; for `packages` it also lists Blood's own packages.

| Topic | Read it for |
| --- | --- |
| [`language`](https://github.com/anomalyco/blood/blob/v0.0.25/docs/guide/language.md) | Syntax, types, `match`, loops, closures, `pub` and `priv`. Read it first. |
| [`ownership`](https://github.com/anomalyco/blood/blob/v0.0.25/docs/guide/ownership.md) | `mut`, `move`, views, `.clone()`, and what each refusal means |
| [`traps`](https://github.com/anomalyco/blood/blob/v0.0.25/docs/guide/traps.md) | Common compiler errors with their fix, calls that copy, what Blood does not have |
| `std` (no page, only the command) | Signatures of the everyday standard library |
| [`effects`](https://github.com/anomalyco/blood/blob/v0.0.25/docs/guide/effects.md) | `needs`, `fails`, `provide`, `?` and `catch` |
| [`testing`](https://github.com/anomalyco/blood/blob/v0.0.25/docs/guide/testing.md) | `test` blocks and the options of `blood test` |
| [`packages`](https://github.com/anomalyco/blood/blob/v0.0.25/docs/guide/packages.md) | `package.blood`, `workspace.blood`, the lock file |
| [`ui`](https://github.com/anomalyco/blood/blob/v0.0.25/docs/guide/ui.md) and the [Blood UI README](https://github.com/anomalyco/blood/blob/v0.0.25/pkg/ui/README.md) | Before you change `ui/`; the README is the longer one |

To look up code: `scripts/blood map --sig core/src` lists signatures, `scripts/blood show --docs std.Vec.get` explains one name, and `scripts/blood show --callers <name>` finds its uses.

Traps met in this repository:

- A closure that uses outside variables can only be passed straight into a call. In a variable or a field, use one that captures nothing, or write a function.
- `.{}` is refused as the default of a generic struct. Use a helper, as in `o: redplot.Opts<T> = opts()`.
- A tuple is refused as the default of a field. Use two fields.
- All files of a package's namespace share their names, tests too. Look for a test helper in the other `*_tests.blood` files before you write one.
- A failed `blood build` leaves the old program in place. Read its output before you run the result.
- Run `blood check` and `blood test` one after the other. At the same time in one checkout, one can stop the other.
- `blood lint` is not a check here. It reports the documentation's examples as unused.

## Rules

- `core` and `candle` keep `caps: []` and no dependency besides `redplot` itself: no files, clock, network or printing. `blood check` does not catch a function with `needs`.
- Every colour, width, size and distance of a chart's look belongs in `core/src/style.blood`.
- SVG and live charts must look the same, apart from the differences `scripts/look.sh` describes. Blood UI paints and blends differently, so read the comments in `ui/src/live.blood` before changing how shapes are drawn or ordered. `scripts/look.sh --against <commit>` lists the live pictures your change moved.
- A chart never fails on bad data. It skips the value and adds a text to `warnings`.
- `gallery/` (pictures and hover tables) is generated. Never edit it by hand, and accept new pictures only after you looked at them. A picture that changed without being meant to is a bug.
- `scripts/check-maths.py` follows the rules in `docs/charts/`, never the library's code. Keep it independent.
- Where a docs page includes a `#region`, its code lives in `demo/`, `candle/` or the README and is compiled. Change it there, and prefer this over typing code into a page.
- A change that users notice needs its page in `docs/`, a line in [CHANGELOG.md](CHANGELOG.md) and, for a public declaration, `docs/api/`.
- Never open a window to test. `scripts/look.sh` draws every chart in memory, and a program with a live chart takes `--headless-render out.png --frames 20`.
- Comments say only what the code cannot: a reason, a link or a trap, in one line. Exported functions get one `///` line, unless the signature says it all.
- Ask before you add or upgrade a dependency or Blood itself, change a workflow, or do anything public or permanent, such as a tag, a release or a force push.

## Checks

Run only the checks your change can affect. Those must pass before you call it done:

- Changed `.blood` files: `scripts/blood check`, then `scripts/blood test` with those files, such as `scripts/blood test core/src/pie.blood`. That runs their tests and those of their direct callers. A file that no test reaches exits 2 (`no matching tests`) when it is the only one.
- Run the whole suite (`scripts/blood test` alone, or `--all-reaching`, which is nearly all of it) only after changing a `package.blood`, `workspace.blood`, the lock file or Blood itself. Otherwise it is the `Checks` workflow's job.
- Changed `core/`, `candle/`, `demo/`, `gallery/` or `docs/.vitepress/theme/live.js`: `scripts/snapshots.sh`. After looking at `build/snapshots`: `--accept`.
- Changed `core/`, `candle/`, `demo/src/maths.blood` or a rule in `docs/charts/` or `docs/guides/`: `python3 scripts/check-maths.py`.
- Changed a public declaration, a `#region` or anything in `docs/`: `node docs/check-api.js`.
- Changed `ui/` or the look: also `scripts/look.sh`, then look at `build/look/index.html`.
- Changed the speed of drawing or hovering: also `scripts/bench.sh`, with nothing else running.
- Changed the README's code or a public function it uses: also `scripts/install-check.sh`, which reads the README as it is, installs the committed `core` and `ui`, and stops if either has uncommitted changes.
- Changed the site: also `npm ci` once and `npm run build`, both in `docs/`.

Never change a test, picture or check only to get a pass. If a check could not run, say so.
