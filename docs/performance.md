---
description: Benchmarks for redplot live chart hover latency, SVG export and interactive HTML export sizes up to 10,000 points.
---

# Performance

How long a live chart takes to answer the pointer: the time from a pointer move until the frame with the new tooltip, and the paler bars or the stripe, is ready. And how long [SVG](#svg-export) and [HTML](#html-export) export take.

## macOS

Measured on 2026-12-30 at commit `befade9` (0.5.0), with Blood 0.0.25 in a release build, on an Apple M5 with macOS 27.2.1 on mains power. Each chart is 1000 × 300, drawn in memory at scale 2, with moves sent by the program. Three runs, 100 moves each after 10 warm-up moves. All times are in milliseconds.

| Chart | Lay out once | Encoded p50 | Encoded p95 | Encoded max | p95 with the GPU's work |
|---|---|---|---|---|---|
| Line, 10,000 points | 0.6 to 1.0 | 3.9 to 4.0 | 4.0 to 4.1 | 4.1 to 4.2 | 19.8 to 20.0 |
| Scatter, 10,000 points | 1.1 to 1.2 | 2.9 | 3.1 | 3.1 to 3.3 | 7.4 to 7.6 |
| Heatmap, 100 × 100 cells | 2.2 to 2.5 | 4.3 to 4.6 | 4.7 to 4.8 | 4.8 to 5.4 | 9.4 to 9.5 |

"Encoded" is when the frame's drawing commands are ready. The last column also waits for the GPU to finish. For the 10,000-point line it is above the 16 ms of a 60 Hz frame.

These times can swing. In later runs at 0.6.0, the encoded p95 of single runs was often several times lower than here, for reasons not checked. Read the table as the slow case.

The glow of the [neon look](./guides/themes#neon) takes more time. In one run before the 0.7.0 release, on the same Mac, the encoded p95 was 11.4 ms for a jagged line of 1,200 points, about the most glow a live chart draws, and 5.2 ms for moving over 120 bars. `scripts/bench.sh` has no neon chart.

## SVG export

Measured on 2026-12-30 at commit `6fdb344` (0.6.0), on the same Mac and with the same build and charts as above. The time of one `Chart.svg` call, which lays the chart out and writes the text. Five runs, 100 calls each after 10 warm-up calls. All times are in milliseconds. Linux is not measured yet.

| Chart | p50 | p95 | Size of the SVG |
|---|---|---|---|
| Line, 10,000 points | 0.5 to 0.6 | 0.5 to 1.1 | 48 KB |
| Scatter, 10,000 points | 2.2 | 2.2 to 2.3 | 746 KB |
| Heatmap, 100 × 100 cells | 3.0 | 3.0 to 3.1 | 604 KB |

The line's file is small because long lines are [drawn with fewer points](#keeping-charts-fast).

## HTML export

Measured on 2026-12-30 with the changes that follow version 0.11.0, with Blood 0.0.27 in a release build, on an Apple M5 with macOS 27.2.1 on mains power. The time of one `Chart.html` call (light style) for random values: three runs of `scripts/bench.sh`'s HTML program, 3 calls each after 1 warm-up call. For smaller charts, compressed sizes and the script, see the [size table](./guides/publishing-svg#sizes).

| Chart | Size (px) | Time (ms) | Size of the HTML |
|---|---:|---:|---:|
| Scatter, 2,000 dots | 640 × 320 | 517 to 528 | 481 KB |
| Line, 10,000 points | 640 × 320 | 59 to 60 | 92 KB |
| Line, 10,000 points | 1920 × 1080 | 315 to 320 | 203 KB |
| Line, 50,000 points | 640 × 320 | 293 to 301 | 112 KB |

The 2,000 dots take the longest: up to 2,000 values the hit map has steps of 1 or 2 px and every value gets its tooltip. Above that, steps are at least 4 px.

## Linux

Measured on 2026-12-28, before 0.1.0, on a Ryzen 9 8945HS (`powersave` governor, on mains power) in a headless sway, at scale 1 and 1.6667. The times run from the pointer event until the frame was submitted. Three runs.

| Chart | Moves from | p50 | p95 | Max |
|---|---|---|---|---|
| Line, 10,000 points | the program | 3.4 to 3.6 | 4.4 to 6.1 | 6.5 |
| Line, 10,000 points | a virtual pointer | 3.4 to 3.5 | 4.1 to 5.8 | 8.2 |
| Scatter, 10,000 points | the program | 2.0 to 2.1 | 2.2 to 2.7 | 3.0 |
| Scatter, 10,000 points | a virtual pointer | 1.7 to 1.9 | 2.1 to 2.4 | 2.9 |

- The line was then drawn with three times as many triangles as today, because long lines were not yet reduced.
- The p95 of the line moved by more than 20 % between runs, probably because the processor changed its clock speed.
- With a pointer move every 4 ms, frames waited for the display: p95 was about 23 ms, and many positions were merged into one move.

The macOS and Linux numbers stop the clock at different points, so do not compare them.

## What these numbers leave out

The time before the app receives the event, and the time until the screen shows the frame. They are not the delay a person sees.

## Keeping charts fast

- Keep the `redplot.ui.Live` in your app's state. It lays the chart out on `prepare`, `update`, `resize` and `restyle`, not on hover.
- `highlight: true` is the exception: with more than one series, it lays the chart out again in every frame while a series is picked. In one run before the 0.6.0 release, on the Mac above, highlighting two lines of 5,000 points each raised the encoded p95 from 6.3 to 10.3 ms. `scripts/bench.sh` has no two-line chart.
- Answer `Event.Resized` with `Live.resize`. Until then the chart is laid out again in every frame.
- A line or area with many points per pixel is drawn with fewer: the first, lowest, highest and last of each pixel column. Tooltips still use all the data.
- Charts are made for up to about 10,000 points; see [Known limits](./known-limits).

## Measure it yourself

In a clone of the repository:

```sh
scripts/bench.sh
```

On Linux it needs `sway`, `clang` and `scripts/install-wgpu.sh`.
