# Publish a chart as SVG

Start with the [SVG example](../get-started#your-first-svg-chart) and save its output as `chart.svg`. Keep that file with the page or README that uses it. The same steps work with [any chart](../charts/).

## In a README

Put `chart.svg` next to `README.md` and use a relative path:

```markdown
![Revenue passed its goal in February and April](chart.svg)
```

Write alt text that tells the reader what the chart shows. For exact values, include a table or link to the data.

## On a web page

If the page and the SVG are in the same folder, use an image:

```html
<img src="chart.svg" alt="Revenue passed its goal in February and April"
     width="640" height="320" style="max-width: 100%; height: auto">
```

Use the width and height you passed to `Chart.svg` so the browser can reserve space before the file loads. To make the SVG itself request the full width of its container, pass `resize: true`:

<<< ../../demo/src/docs.blood#svg-resize

Both approaches scale the labels with the picture. Check them on a phone. If the text is too small, lay the chart out at a smaller width or give it a container that scrolls sideways.

## Light and dark pages

Pass a second style as `dark` to put both looks in one file. See [how an SVG chooses its colours](./themes#one-svg-for-light-and-dark). If you have two files, HTML can choose between them:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="chart-dark.svg">
  <img src="chart.svg" alt="Revenue passed its goal in February and April">
</picture>
```

## Before you publish

- Read the [scene warnings](./missing-data#warnings) for skipped values, ignored settings or labels that ran out of room.
- Open the exported file and check the page in both themes and at the width your readers will use.
- When the data changes, run the export again and replace the SVG. An SVG is a picture. For live tooltips and clicks in an app, use [Blood UI](../get-started#your-first-live-chart).
