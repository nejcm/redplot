---
description: "Complete API reference for redplot.ui: prepare, show, Live updates, hover and click events, and Blood UI window integration."
---

# API: redplot.ui

Draws a `redplot.Chart` live in a [Blood UI](https://github.com/anomalyco/blood/blob/v0.0.27/pkg/ui/README.md) window. `ui.` in the signatures is Blood's own package. For the chart itself, see [redplot](./redplot).

## Preparing

[Your first live chart](../get-started#your-first-live-chart) shows how to prepare, store and draw a chart.

### Live

```blood
pub struct Live { priv ... }
```

A chart laid out and ready to draw. Keep it in your app's state.

### prepare

```blood
pub fn prepare(move c: redplot.Chart, w: f64, h: f64, style: redplot.Style, f: redplot.ui.Fonts) -> redplot.ui.Live
```

Lays a chart out for a size in pixels. It needs no window, so you can call it in `on` too.

### Live.update

```blood
pub fn Live.update(mut l: redplot.ui.Live, move c: redplot.Chart)
```

Replaces the chart and lays it out again at the current size, with the current style and fonts. See [updating data](../guides/tooltips-and-clicks#other-data).

### Live.resize

```blood
pub fn Live.resize(mut l: redplot.ui.Live, w: f64, h: f64)
```

Lays the chart out for another size. Call it for `Event.Resized`.

### Live.restyle

```blood
pub fn Live.restyle(mut l: redplot.ui.Live, style: redplot.Style)
```

Lays the chart out again with the new style. See [following a Blood UI theme](../guides/themes#follow-the-theme-of-a-blood-ui-app).

### Live.scene

```blood
pub fn Live.scene(l: redplot.ui.Live) -> view redplot.Scene from { l }
```

Gives the scene being drawn, to read `rows` of a selection or the `warnings`.

## Drawing

### show

```blood
pub fn show<Msg>(l: redplot.ui.Live, mut v: ui.View<Msg>, key: str, hover: Option<redplot.Selection>,
                 on: |redplot.ui.Event| -> Msg from { on }, o: redplot.ui.Show = .{})
```

Draws the chart with what `hover` changes, such as paler bars, a stripe and the tooltip. `key` names the chart among its neighbours, and `on` turns an event into your app's message.

### Show

```blood
pub struct Show { pub w: f64 = 0.0, pub h: f64 = 0.0, pub highlight: bool = false }
```

Each dimension uses the prepared size when it is zero, negative, NaN or infinite. See [resizing a live chart](../guides/tooltips-and-clicks#size). Set `highlight: true` to [fade the other series](../guides/tooltips-and-clicks#highlight-a-series) while a selection is active. With a selection and more than one series, highlighting lays the chart out again for each frame.

### Event

```blood
pub enum Event {
    Hover(Option<redplot.Selection>)
    Click(redplot.Selection)
    Resized { w: f64, h: f64 }
}
```

What happened on a chart. See [the event handler](../guides/tooltips-and-clicks). End every `match` on it with `_ =>`, because later versions may add events.

- `Hover`: the pointer or an arrow key selected something else, or nothing. Store it and pass it to `show`.
- `Click`: the left button was pressed on a value, or Enter or Space while one was selected.
- `Resized`: the chart is drawn at another size than the prepared one. It arrives with the next pointer or key input on the chart that sends no other event. Answer with `Live.resize`.

## Fonts and themes

### Fonts

```blood
pub struct Fonts { priv ... }
```

The widths of a window's characters, which decide how much room labels get.

### fonts

```blood
pub fn fonts(sh: ui.Window) -> redplot.ui.Fonts needs { ui.WindowHost }
```

Measures the fonts of an open window. Call it once, because it takes tens of milliseconds.

### estimated

```blood
pub fn estimated() -> redplot.ui.Fonts
```

Gives estimated widths where there is no window, as in tests and with `ui.run`.

To prepare a chart in a test, use estimated fonts:

<<< ../../demo/src/docs.blood#ui-estimated

### style

```blood
pub fn style(t: ui.Theme) -> redplot.Style
```

Uses the Blood UI theme’s background and text colours as inputs to `redplot.themed`. See [following a Blood UI theme](../guides/themes#follow-the-theme-of-a-blood-ui-app).
