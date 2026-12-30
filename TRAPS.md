# Traps

Things that went wrong in this repository and that neither the compiler nor the code tells you. What `scripts/blood guide traps`, `language` and `ownership` already say is not repeated here. Delete a line when it is no longer true.

## Blood 0.0.25

- `.{}` is refused as the default of a generic struct. Use a helper, as in `o: redplot.Opts<T> = opts()`.
- A tuple is refused as the default of a field. Use two fields.
- A struct that callers fill in, such as `Axis`, cannot have a `priv` field: they could no longer build it.
- The closures that callers put into `Opts`, such as `by` and `error_bar`, are stored, so they cannot use outside variables. Say so in the docs of any new one.
- A call with labelled options takes no closure after its brackets. Put the closure inside, before the labels: `g(1, { x => x }, n: 2)`.
- `.count()` on `chars()` or a view fails with a message about the number of arguments. Count in a loop.
- `==` works on tuples of up to four. Nest longer ones.
- `let .Some(n) = … else` does not work on functions that fail, such as `parse_f64` and `split_once`. Use `?` in a test and `?? fallback` in code.
- A list bound with `let` is an array. Write `let v: Vec<u64> = …` when a function wants a `Vec`.
- A `test` cannot have `needs`.
- All files of a package's namespace share their names, tests too. Look for a test helper in the other `*_tests.blood` files before you write one.
- A failed `blood build` leaves the old program in place. Read its output before you run the result.
- Run `blood check` and `blood test` one after the other. At the same time in one checkout, one can stop the other.
- `blood lint` is not a check here. It reports the documentation's examples as unused.

## Numbers and axes

- Test a caller's number with `usable(n)` before any arithmetic. It is false for NaN, infinite and absurdly large ones.
- Write every number a reader sees with `said(…)`, which follows the axis's settings. `"$n"` and `written(brief(…))` lose some of them.
- Test the step of an axis on the range that is drawn, with the caller's `min` and `max` in it. Otherwise an axis can end up without a tick.
- `y.labels` is empty when no tick fits, which happens in a sparkline because its range is not rounded. Do not read `y.labels[0]` there.
- What takes room above the plot must be known before the layout. What depends on the width of a category is only known after it.
- `turn(p, x, y)` swaps the axes of a horizontal chart. Use it instead of testing `p.flip`.

## Shapes

- `columns`, `labels`, `from` and `to` of a `Scene` are places in `shapes`. Whatever moves, adds or removes shapes afterwards must move them too, as `add_scanlines` does.
- `parted` lays out a copy without the layers it dropped, so a layer's index changes. `orig` maps it back for names and warnings.
- `Chart.svg` with `dark` lays out both looks and pairs their shapes by index. An effect that only one look has must be laid out in both and hidden in the other.
- Both edges of a pie slice need the same angles for their points. Otherwise the triangles between them fold over, and live charts show dark splinters.

## SVG

- `docs/.vitepress/theme/live.js` finds shapes by their line in the SVG. Keep one shape to a line, and write definitions right before their first use, never at the top.
- A blur needs `filterUnits="userSpaceOnUse"` with the picture's size. Otherwise a level line vanishes, because its box has no height.

## Live charts

- `Hover.over` may hold only rectangles and texts. A `Path` or an `Area` there is not drawn above the tooltip's box.
- Blood UI blends in linear light, SVG does not. Pass a translucent colour through `tint` with the colour behind it, and mix a pale colour in a tooltip with `tip_fill`. Black is the exception: it darkens everything alike.
- macOS smooths the edges of triangles, Linux does not. Anything drawn from triangles needs a soft rim of its own, and a look on Linux.
