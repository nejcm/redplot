# Changelog

## 0.2.0 (not released yet)

Compared with 0.1, which never had a tag.

### New

- Bars side by side, stacked or as shares of 100%, and stacked areas: `place: .Grouped`, `.Stacked` or `.Percent`. In groups and stacks, the name of each series is written on a bar where it fits.
- Many series from one table: `by: { r => r.shop.clone() }`.
- Step lines and areas: `step: true`.
- Histograms: `.histogram(rows, value, bin_width: 5.0)`.
- Bars between two values, also for waterfalls: `.range_bar(rows, x, from, to)`.
- Number formats for both axes, tooltips and descriptions: `format: .Percent` or `.Compact`, `prefix` and `suffix`.
- An `Option` of any number type as y, such as `Option<i64>`. Before, only `Option<f64>` worked.
- For custom layers: `Layer.place`, `Layer.step`, `Layer.warn` and `Target.box`.

### Changed

- `redplot.Opts` is now `redplot.Opts<T>`, where `T` is your record. Only code that names the type has to change, not calls such as `.bar(rows, x, y, name: "Revenue")`.
- `Scene.rows` can give more than one row, for a bin or for a bar that adds up several rows. Go through the list instead of taking the first.
- `Target` has a private field. Build it with `Target.new` or `Target.box`.

### Fixed

- A live chart clears its tooltip when a press is cancelled, for example because the window loses focus.
- `Chart.scene` with a width or height that is NaN, infinite or negative counts it as 0, and gives no shapes with infinite positions.
