#!/usr/bin/env python3
"""Works out every part of grouped, stacked, 100%, histogram, pie, bubble, heatmap, range-band, box-plot, log-axis and reference-line charts, sparklines, their bar values, error bars, dates, numbers and example circles again from their rows, and compares it with the SVG. Exits 1 on any difference.

The rules come from docs/charts and docs/guides, never from the library's code: a mistake copied from there would go unseen.
"""
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from decimal import Decimal
from fractions import Fraction
from math import asin, atan2, ceil, floor, hypot, log10, log2, pi, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEAR = 0.02  # an SVG has two decimals
NEAR_X = 0.05  # places along x are worked out from several of them
NEAR_ARC = 0.07  # pie arcs stay within 0.05 px of the circle plus two SVG decimals
CORNER = 5  # the most a slice's corners are rounded
GAP = 2  # the most a part is shortened where it meets the one before it
INSET = 1  # the most a bar is narrower than its place, on each side
WIDTH_FACTOR = Fraction("1.6")
BASELINE = Fraction("0.35")  # a text stands this share of its size below its middle

errors = []
counts = {
    "bars": 0,
    "bar values": 0,
    "error bars": 0,
    "sparkline points": 0,
    "area corners": 0,
    "bins": 0,
    "slices": 0,
    "bubbles": 0,
    "cells": 0,
    "band corners": 0,
    "boxes": 0,
    "outliers": 0,
    "log marks": 0,
    "references": 0,
    "dates": 0,
    "described dates": 0,
    "numbers": 0,
    "example circles": 0,
    "axis labels": 0,
}


def expect(ok, text):
    if not ok:
        errors.append(f"{case}: {text}")


def close(a, b, by=NEAR):
    return abs(a - b) <= by


def line_through(labels, rising, log=False):
    """The axis as a function from value to pixel, from its first and last label. Every other label must lie on it, and pixels rise with the values or fall."""
    if len({v for v, _ in labels}) < 2:
        raise ValueError("an axis has fewer than two labels")
    labels = sorted(labels)
    (v0, p0), (v1, p1) = labels[0], labels[-1]
    expect(p1 > p0 if rising else p1 < p0, f"the axis from {float(v0)} to {float(v1)} runs the wrong way")
    if log:
        if any(v <= 0 for v, _ in labels):
            raise ValueError("a log axis has a label that is not above zero")
        t0, t1 = log10(float(v0)), log10(float(v1))
        pixel = lambda v: float(p0) + (log10(float(v)) - t0) * float(p1 - p0) / (t1 - t0)
    else:
        pixel = lambda v: p0 + (v - v0) * (p1 - p0) / (v1 - v0)
    for v, p in labels:
        counts["axis labels"] += 1
        expect(close(p, pixel(v)), f"the label {float(v)} is at {float(p)}, not {float(pixel(v)):.2f}")
    return pixel


def number(text):
    text = text.replace(",", "")
    return Fraction(text[:-1]) / 100 if text.endswith("%") else Fraction(text)


def read(svg, across, legend=True):
    """Both axes' labels as (text, pixel), each series' name and shapes, and the drawn shapes after the page and legend keys."""
    texts, shapes = [], []
    for e in ET.fromstring(svg):
        tag, get = e.tag.split("}")[1], lambda key: Fraction(e.get(key))
        if tag == "text":
            texts.append((e.get("text-anchor"), get("x"), get("y") - get("font-size") * BASELINE, e.text))
        elif tag == "rect":
            x, y = (get("x"), get("x") + get("width")), (get("y"), get("y") + get("height"))
            rx = get("rx") if e.get("rx") is not None else Fraction(0)
            sw = get("stroke-width") if e.get("stroke-width") is not None else Fraction(0)
            shapes.append(("rect", e.get("fill"), (y, x) if across else (x, y), True, rx, sw, e.get("stroke"), e.get("fill-opacity")))
        elif tag == "path":
            corners = [tuple(map(Fraction, p.split())) for p in re.split("[ML]", e.get("d").rstrip("Z"))[1:]]
            filled = e.get("fill") != "none"
            colour = e.get("fill") if filled else e.get("stroke")
            sw = get("stroke-width") if e.get("stroke-width") is not None else Fraction(0)
            shapes.append(("path", colour, [(y, x) for x, y in corners] if across else corners, filled, Fraction(0), sw, e.get("stroke"), e.get("fill-opacity")))
    lowest = max((y for _, _, y, _ in texts), default=Fraction(0))
    left_x = min((x for anchor, x, _, _ in texts if anchor == "end"), default=Fraction(0))
    left = [(text, y) for anchor, x, y, text in texts if anchor == "end" and x == left_x]
    below = [(text, x) for anchor, x, y, text in texts if anchor == "middle" and y == lowest]
    top_y = min((y for anchor, _, y, _ in texts if anchor is None), default=Fraction(0))
    names = [text for anchor, _, y, text in texts if anchor is None and (not legend or y == top_y)]
    # The page's background comes first, then one legend key for each series when a legend is shown.
    skip = len(names) if legend else 0
    keys, drawn = shapes[1 : 1 + skip], shapes[1 + skip :]
    series = [(name, [s[2] for s in drawn if s[1] == key[1] and s[3]]) for name, key in zip(names, keys)]
    key_colours = [key[1] for key in keys]
    return (left, below, series, drawn, key_colours) if across else (below, left, series, drawn, key_colours)


def seen(items):
    return list(dict.fromkeys(items))


def ends_of_parts(rows, names, places, place):
    """(series, x) -> where a part starts and ends, as values. Several rows at one x are summed. Missing ones add nothing."""
    sums = {}
    for name, x, y in rows:
        if y is not None:
            sums[name, x] = sums.get((name, x), 0) + y
    # The zeros of a series with only negative values lie on their side of the axis.
    below = {n for n in names if min((v for (s, _), v in sums.items() if s == n), default=0) < 0 and max(v for (s, _), v in sums.items() if s == n) <= 0}
    ends = {}
    for x in places:
        whole = sum(abs(sums.get((n, x), 0)) for n in names)
        top = {True: Fraction(0), False: Fraction(0)}
        for n in names:
            v = Fraction(sums.get((n, x), 0))
            if place == "Percent":
                v = v / whole if whole else v
            down = v < 0 or (v == 0 and n in below)
            start = Fraction(0) if place == "Grouped" else top[down]
            top[down] = start + v
            ends[n, x] = (start, start + v)
    return ends


def check_bars(names, series, places, ends, at, pixel, grouped):
    middles = sorted(at[x] for x in places)
    seat, gap = None, min((b - a for a, b in zip(middles, middles[1:])), default=float("inf"))
    for i, (name, bars) in enumerate(series):
        # A bar without height is not drawn.
        wanted = sorted((at[x], *ends[name, x], x) for x in places if ends[name, x][0] != ends[name, x][1])
        if len(bars) != len(wanted):
            expect(False, f"{name} has {len(bars)} bars, not {len(wanted)}")
            continue
        for ((left, right), (low, high)), (middle, start, end, x) in zip(sorted(bars), wanted):
            counts["bars"] += 1
            what, a, b = f"{name} at {x}", pixel(start), pixel(end)
            outer, inner = (high, low) if b > a else (low, high)
            expect(close(outer, b), f"{what} ends at {float(outer)}, not {float(b):.2f}")
            short = (inner - a) * (1 if b > a else -1)
            most = 0 if start == 0 else min(GAP, abs(b - a) / 2)
            expect(-NEAR <= short <= most + NEAR, f"{what} starts at {float(inner)}, not {float(a):.2f}")
            offset, step = (left + right) / 2 - middle, i - Fraction(len(names) - 1, 2) if grouped else 0
            if step and seat is None:
                seat = offset / step
                expect(0 < seat * len(names) <= gap + NEAR_X, f"the places in a group are {float(seat):.2f} wide, and the next x is {float(gap):.2f} away")
            expect(right - left <= (seat or gap) + NEAR_X, f"{what} is wider than its place")
            expect(close(offset, step * (seat or 0), NEAR_X), f"{what} is {float(offset):.2f} from the middle of its x")


def check_areas(series, places, ends, at, pixel, kind="area corners"):
    for name, areas in series:
        if len(areas) != 1 or len(areas[0]) != 2 * len(places):
            expect(False, f"{name} has {[len(a) for a in areas]} corners, not {2 * len(places)}")
            continue
        order = sorted(places, key=lambda x: at[x])
        wanted = [(x, ends[name, x][1]) for x in order] + [(x, ends[name, x][0]) for x in reversed(order)]
        for (along, value), (x, v) in zip(areas[0], wanted):
            counts[kind] += 1
            expect(close(along, at[x], NEAR_X) and close(value, pixel(v)), f"{name} at {x}: a corner at {float(value)}, not {float(pixel(v)):.2f}")


def check_values(svg, across, place, names, series, places, ends, at, pixel):
    texts = []
    for e in ET.fromstring(svg):
        if not e.tag.endswith("}text") or e.text in names or e.text in places:
            continue
        x = Fraction(e.get("x"))
        y = Fraction(e.get("y")) - Fraction(e.get("font-size")) * BASELINE
        texts.append((e.text.split()[-1], y if across else x, x if across else y))
    # The value axis is outside the first and last bars, on the left or below them.
    edge = max(t[1] for t in texts) if across else min(t[1] for t in texts)
    texts = [t for t in texts if t[1] != edge]

    def take(value, middle, start, end, inside):
        sign = 1 if end > start else -1
        for i, (text, along, level) in enumerate(texts):
            if not close(along, middle, NEAR_X):
                continue
            if inside:
                if not min(start, end) < level < max(start, end):
                    continue
            elif not 0 < sign * (level - end) <= 22:
                continue
            if text.endswith("%") == (place == "Percent") and close(number(text), value, 0.000001):
                counts["bar values"] += 1
                texts.pop(i)
                return
        expect(False, f"missing {float(value)} at {float(middle):.2f} near {float(end):.2f}")

    for name, bars in series:
        wanted = sorted((at[x], *ends[name, x]) for x in places if ends[name, x][0] != ends[name, x][1])
        for ((left, right), (low, high)), (_, start, end) in zip(sorted(bars), wanted):
            value = end - start
            if place == "Percent":
                value = round(value, 3)
            # These wide bars have room across for every number.
            if place == "Grouped" or high - low >= 14:
                take(value, (left + right) / 2, pixel(start), pixel(end), place != "Grouped")
    if place == "Stacked":
        for x in places:
            values = [ends[name, x][1] for name in names]
            for total in [min(0, *values), max(0, *values)]:
                if total:
                    take(total, at[x], pixel(0), pixel(total), False)
    expect(not texts, f"extra bar values: {texts}")


def check_bins(rows, bins, asked, at, pixel):
    values = [y for _, _, y in rows if y is not None]
    width = asked
    if not width:
        # The docs promise only a round width that suits the number of rows, so take it from the picture and see whether it is one.
        (left, right), _ = min(bins)
        seen_width = (right - left + 2 * INSET) / (at(Fraction(1)) - at(Fraction(0)))
        width = min((Fraction(d) * Fraction(10) ** e for d in (1, 2, 5) for e in range(-6, 7)), key=lambda w: abs(w - seen_width))
        expect(abs(seen_width - width) < width / 50, f"bins are {float(seen_width):.4f} wide, which is not round")
        good = (max(values) - min(values)) / (ceil(log2(len(values))) + 1)
        if all(v.denominator == 1 for v in values) or not good:
            good = max(good, Fraction(1))
        # Some round width always lies within this factor, as neighbours are at most 2.5 times apart. The tables put `good` near a round one, so that its neighbours do not.
        expect(good / WIDTH_FACTOR < width < good * WIDTH_FACTOR, f"bins {float(width)} wide do not suit {len(values)} rows")
    found = {}
    for v in values:
        found[floor(v / width)] = found.get(floor(v / width), 0) + 1
    if len(bins) != len(found):
        expect(False, f"{len(bins)} bins, not {len(found)}")
        return
    for (along, (low, high)), (k, count) in zip(sorted(bins), sorted(found.items())):
        counts["bins"] += 1
        what, edges = f"bin {float(k * width)} to {float((k + 1) * width)}", sorted((at(k * width), at((k + 1) * width)))
        fits = -NEAR <= along[0] - edges[0] <= INSET + NEAR and -NEAR <= edges[1] - along[1] <= INSET + NEAR
        expect(fits, f"{what} is drawn from {float(along[0])} to {float(along[1])}")
        ends = sorted((pixel(0), pixel(count)))
        expect(close(low, ends[0]) and close(high, ends[1]), f"{what} is {float(high - low)} high, not {float(ends[1] - ends[0]):.2f} for {count} rows")


def circle_through(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    if d == 0:
        raise ValueError("three outer points of the largest slice lie on one line")
    s1, s2, s3 = x1 * x1 + y1 * y1, x2 * x2 + y2 * y2, x3 * x3 + y3 * y3
    cx = float((s1 * (y2 - y3) + s2 * (y3 - y1) + s3 * (y1 - y2)) / d)
    cy = float((s1 * (x3 - x2) + s2 * (x1 - x3) + s3 * (x2 - x1)) / d)
    return cx, cy, hypot(float(x1) - cx, float(y1) - cy)


def split_slice(corners):
    jump = max(
        range(len(corners) - 1),
        key=lambda i: hypot(float(corners[i + 1][0] - corners[i][0]), float(corners[i + 1][1] - corners[i][1])),
    )
    return corners[: jump + 1], corners[jump + 1 :]


def check_pie(lines, svg, hole):
    _, _, series, drawn, key_colours = read(svg, False, legend=True)
    sums = {}
    for line in lines:
        _, name, val = line.split("\t")
        v = None if val in ("none", "NaN") else Fraction(val)
        if v is not None and v >= 0:
            sums[name] = sums.get(name, Fraction(0)) + v
    legend_names = list(sums.keys())
    total = sum(sums.values())
    legend_texts = [name for name, _ in series]
    key_by_name = dict(zip(legend_names, key_colours))
    if len(legend_texts) != len(legend_names):
        expect(False, f"legend has {legend_texts}, not {legend_names}")
    else:
        for text, name in zip(legend_texts, legend_names):
            got_name, pct = text.rsplit(" ", 1)
            expect(got_name == name and pct.endswith("%"), f"legend entry {text!r} does not match {name}")
            want_pct = Fraction(100) * sums[name] / total
            expect(abs(Fraction(pct[:-1]) - want_pct) <= Fraction(1, 20), f"legend share for {name} is {pct}, not {float(want_pct):.2f}%")
    active = [(name, sums[name]) for name in legend_names if sums[name] > 0]
    slices = [(s[1], s[2]) for s in drawn if s[0] == "path" and s[3]]
    if len(slices) != len(active):
        expect(False, f"{len(slices)} slices drawn, not {len(active)}")
        return
    parts = [(colour, *split_slice(c)) for colour, c in slices]
    biggest = max(parts, key=lambda p: len(p[1]))[1]
    cx, cy, radius = circle_through(*(biggest[len(biggest) * k // 4] for k in (1, 2, 3)))
    cw = lambda pt: atan2(float(pt[0]) - cx, -(float(pt[1]) - cy)) % (2 * pi)
    angle_err = lambda got, want: abs((got - want + pi) % (2 * pi) - pi) * radius
    cum = Fraction(0)
    for (name, val), (colour, outer, inner) in zip(active, parts):
        counts["slices"] += 1
        if name in key_by_name:
            expect(colour == key_by_name[name], f"{name} slice has colour {colour}, not legend key {key_by_name[name]}")
        a0 = 2 * pi * float(cum / total)
        a1 = 2 * pi * float((cum + val) / total)
        # A round corner touches the side of its slice and the circle, and lies between them.
        for what, edge, points, far in (("outer", radius, outer, radius - CORNER), ("inner", float(hole) * radius, inner, float(hole) * radius + CORNER)):
            bend = asin(CORNER / far) if edge and len(active) > 1 else 0
            low, high = sorted((edge, sqrt(far**2 - CORNER**2) if bend else edge))
            for pt in points:
                r, side = hypot(float(pt[0]) - cx, float(pt[1]) - cy), min(cw(pt) - a0, a1 - cw(pt))
                near_corner = bend and (side < bend or side > a1 - a0 - bend)
                fits = low - NEAR_ARC <= r <= high + NEAR_ARC if near_corner else abs(r - edge) <= NEAR_ARC
                expect(fits, f"{name} {what} point at radius {r:.2f}, not {edge:.2f}")
        expect(angle_err(cw(outer[0]), a0) <= 0.1, f"{name} starts at {cw(outer[0]):.4f} rad, not {a0:.4f}")
        expect(angle_err(cw(outer[-1]), a1) <= 0.1, f"{name} ends at {cw(outer[-1]):.4f} rad, not {a1:.4f}")
        mid_sweep = (cw(outer[len(outer) // 2]) - a0) % (2 * pi)
        expect(0 < mid_sweep < a1 - a0, f"{name} midpoint sweeps {mid_sweep:.4f} rad, outside (0, {a1 - a0:.4f})")
        cum += val


def check_bubble(lines, svg, across):
    x_labels, y_labels, _, drawn, _ = read(svg, across, legend=False)
    along = line_through([(number(t), p) for t, p in x_labels], True)
    pixel = line_through([(number(t), p) for t, p in y_labels], across)
    valid = []
    for line in lines:
        _, xs, ys, zs = line.split("\t")
        z = None if zs in ("none", "NaN") else Fraction(zs)
        if z is not None and z >= 0:
            valid.append((Fraction(xs), Fraction(ys), z))
    circles = [
        s for s in drawn
        if s[0] == "rect" and s[4] > 0 and close(2 * s[4], s[2][0][1] - s[2][0][0])
    ]
    if len(circles) != len(valid):
        expect(False, f"{len(circles)} circles drawn, not {len(valid)}")
        return
    remaining = list(circles)
    matched = []
    for x, y, z in valid:
        tx, ty = along(x), pixel(y)
        best_i = min(
            range(len(remaining)),
            key=lambda i: hypot(float((remaining[i][2][0][0] + remaining[i][2][0][1]) / 2 - tx), float((remaining[i][2][1][0] + remaining[i][2][1][1]) / 2 - ty)),
        )
        s = remaining.pop(best_i)
        (a0, a1), (v0, v1) = s[2]
        w, h = a1 - a0, v1 - v0
        expect(close(w, h), f"bubble at ({float(x)}, {float(y)}) is {float(w)} x {float(h)}, not round")
        expect(close((a0 + a1) / 2, tx, NEAR_X) and close((v0 + v1) / 2, ty, NEAR_X), f"bubble at ({float(x)}, {float(y)}) sits at ({float((a0 + a1) / 2):.2f}, {float((v0 + v1) / 2):.2f}), not ({float(tx):.2f}, {float(ty):.2f})")
        matched.append((x, y, z, w + s[5]))
    z_max = max(z for _, _, z, _ in matched)
    d_max = max(d for _, _, z, d in matched if z == z_max)
    for x, y, z, full in matched:
        counts["bubbles"] += 1
        want_d = float(d_max) * sqrt(float(z / z_max))
        expect(abs(float(full) - want_d) <= 0.05, f"bubble at ({float(x)}, {float(y)}) for z={float(z)} has width {float(full):.2f}, not {want_d:.2f}")


def rgb(colour):
    h = colour.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def luma(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def dist_to_strip(c, strip_rgbs, share):
    pos = float(share) * (len(strip_rgbs) - 1)
    lo = max(0, floor(pos) - 1)
    hi = min(len(strip_rgbs) - 1, ceil(pos) + 1)
    best = float("inf")
    for i in range(lo, hi):
        a, b = strip_rgbs[i], strip_rgbs[i + 1]
        d = tuple(b[k] - a[k] for k in range(3))
        denom = sum(v * v for v in d)
        t = 0.0 if denom == 0 else max(0.0, min(1.0, sum((c[k] - a[k]) * d[k] for k in range(3)) / denom))
        err = max(abs(c[k] - (a[k] + t * d[k])) for k in range(3))
        best = min(best, err)
    return best


two_way_seen = {}


def check_heatmap(lines, svg):
    x_labels, y_labels, _, drawn, _ = read(svg, False, legend=False)
    rows = []
    for line in lines:
        _, col, row_name, val = line.split("\t")
        rows.append((col, row_name, None if val in ("none", "NaN") else Fraction(val)))
    cols = seen(c for c, _, _ in rows)
    row_names = seen(r for _, r, _ in rows)
    cells_data = {}
    for col, r, v in rows:
        if v is not None and (col, r) not in cells_data:
            cells_data[col, r] = v
    rects = [s for s in drawn if s[0] == "rect"]
    strip, cell_rects = sorted(rects[:30], key=lambda s: s[2][0][0]), rects[30:]
    if len(strip) != 30:
        expect(False, f"colour strip has {len(strip)} rects, not 30")
        return
    strip_bottom = max(s[2][1][1] for s in strip)
    y_labels = [(t, p) for t, p in y_labels if p > strip_bottom]
    expect([t for t, _ in sorted(x_labels, key=lambda l: l[1])] == cols, "heatmap columns are not in table order")
    expect([t for t, _ in sorted(y_labels, key=lambda l: l[1])] == row_names, "heatmap rows are not top to bottom in table order")
    col_x, row_y = dict(x_labels), dict(y_labels)
    if len(cell_rects) != len(cells_data):
        expect(False, f"{len(cell_rects)} cells drawn, not {len(cells_data)}")
        return
    values = list(cells_data.values())
    lo, hi = min(values), max(values)
    two_ways = lo < 0 < hi
    share_of = lambda v: (v - lo) / (hi - lo)
    strip_rgbs = [rgb(s[1]) for s in strip]
    expect(len(set(strip_rgbs)) > 1, "the colour strip has only one colour")
    lumas = [luma(c) for c in strip_rgbs]
    if not two_ways:
        expect(lumas[0] > lumas[-1] + 30, "a one-way scale in light mode does not run from light to dark")
        expect(all(a >= b for a, b in zip(lumas, lumas[1:])), "the lightness of a one-way scale does not fall monotonically")
    remaining = list(cell_rects)
    by_value = {}
    for (col, r), v in cells_data.items():
        tx, ty = col_x[col], row_y[r]
        best_i = min(
            range(len(remaining)),
            key=lambda i: hypot(float((remaining[i][2][0][0] + remaining[i][2][0][1]) / 2 - tx), float((remaining[i][2][1][0] + remaining[i][2][1][1]) / 2 - ty)),
        )
        s = remaining.pop(best_i)
        counts["cells"] += 1
        mx, my = (s[2][0][0] + s[2][0][1]) / 2, (s[2][1][0] + s[2][1][1]) / 2
        expect(abs(mx - tx) <= 1 and abs(my - ty) <= 1, f"cell ({col}, {r}) sits at ({float(mx):.2f}, {float(my):.2f}), not ({float(tx):.2f}, {float(ty):.2f})")
        err = dist_to_strip(rgb(s[1]), strip_rgbs, share_of(v))
        expect(err <= 6, f"cell ({col}, {r}) with value {float(v)} has colour {s[1]} (off strip by {err:.1f})")
        by_value[v] = s[1]
    if two_ways:
        zero_pos = float(share_of(Fraction(0))) * (len(strip_rgbs) - 1)
        neutral_i = min(range(len(strip_rgbs)), key=lambda i: max(strip_rgbs[i]) - min(strip_rgbs[i]))
        expect(abs(neutral_i - zero_pos) <= 1.5, f"the neutral colour of the strip is at step {neutral_i}, not at zero ({zero_pos:.1f})")
        for v, colour in by_value.items():
            cr, _, cb = rgb(colour)
            if v < 0:
                expect(cr > cb, f"negative value {float(v)} has colour {colour}, not on the orange side")
            elif v > 0:
                expect(cb > cr, f"positive value {float(v)} has colour {colour}, not on the blue side")
            if v > 0 and -v in by_value:
                expect(colour != by_value[-v], f"values {float(v)} and {float(-v)} share colour {colour}")
            if v in two_way_seen:
                expect(colour == two_way_seen[v], f"value {float(v)} has colour {colour}, not {two_way_seen[v]} from the earlier two-way chart")
            else:
                two_way_seen[v] = colour


def check_band(lines, svg, across, axis):
    x_labels, y_labels, _, drawn, _ = read(svg, across, legend=False)
    pixel = line_through([(number(t), p) for t, p in y_labels], across)
    rows = []
    for line in lines:
        _, xs, lo, hi = line.split("\t")
        x = f"x{xs}" if axis == "category" else Fraction(xs)
        rows.append((x, Fraction(lo), Fraction(hi)))
    places = seen(x for x, _, _ in rows)
    if axis == "category":
        at = dict(x_labels)
        expect([t for t, _ in sorted(x_labels, key=lambda l: l[1])] == places, "the categories are not in the order of the table")
    else:
        along = line_through([(number(t), p) for t, p in x_labels], True)
        at = {x: along(x) for x in places}
    areas = [s[2] for s in drawn if s[0] == "path" and s[3]]
    ends = {("Band", x): (lo, hi) for x, lo, hi in rows}
    check_areas([("Band", areas)], places, ends, at, pixel, kind="band corners")


def quartile(vs, share):
    pos = share * (len(vs) - 1)
    lo, hi = floor(pos), ceil(pos)
    return vs[lo] + (pos - lo) * (vs[hi] - vs[lo])


def box_summary(values):
    vs = sorted(values)
    q1, q2, q3 = quartile(vs, Fraction(1, 4)), quartile(vs, Fraction(1, 2)), quartile(vs, Fraction(3, 4))
    iqr = q3 - q1
    lo_fence, hi_fence = q1 - Fraction(3, 2) * iqr, q3 + Fraction(3, 2) * iqr
    inside = [v for v in vs if lo_fence <= v <= hi_fence]
    lo_w = min(q1, min(inside))
    hi_w = max(q3, max(inside))
    outliers = [v for v in vs if v < lo_fence or v > hi_fence]
    return (lo_w, q1, q2, q3, hi_w), outliers


def check_box(lines, svg, across):
    x_labels, y_labels, series, drawn, key_colours = read(svg, across, legend=True)
    pixel = line_through([(number(t), p) for t, p in y_labels], across)
    rows = []
    for line in lines:
        _, name, cat, ys = line.split("\t")
        rows.append((name, cat, None if ys in ("none", "NaN") else Fraction(ys)))
    names = seen(name for name, _, _ in rows)
    places = seen(cat for _, cat, _ in rows)
    if [name for name, _ in series] != names:
        raise ValueError(f"the legend shows {[name for name, _ in series]}, not {names}")
    at = dict(x_labels)
    expect([t for t, _ in sorted(x_labels, key=lambda l: l[1])] == places, "the categories are not in the order of the table")
    grouped = {}
    for name, cat, y in rows:
        if y is not None:
            grouped.setdefault((name, cat), []).append(y)
    middles = sorted(at[c] for c in places)
    gap = min((b - a for a, b in zip(middles, middles[1:])), default=float("inf"))
    seat = None
    for i, (name, colour) in enumerate(zip(names, key_colours)):
        medians = [s[2] for s in drawn if s[0] == "path" and not s[3] and s[1] == colour and s[5] == Fraction("2.5")]
        boxes = [s[2] for s in drawn if s[0] == "rect" and s[6] == colour and s[5] == Fraction(1)]
        whiskers = [s[2] for s in drawn if s[0] == "path" and not s[3] and s[1] == colour and s[5] == Fraction(1) and len(s[2]) == 2]
        dots = [s[2] for s in drawn if s[0] == "rect" and (s[1] == colour or s[6] == colour) and s[2] not in boxes]
        wanted = sorted((at[c], c, *box_summary(grouped[name, c])) for c in places if (name, c) in grouped)
        if len(medians) != len(wanted):
            expect(False, f"{name} has {len(medians)} boxes, not {len(wanted)}")
            continue
        medians.sort(key=lambda pts: (pts[0][0] + pts[1][0]) / 2)
        used_whiskers = 0
        expected_dots = []
        for pts, (middle, cat, (lo_w, q1, q2, q3, hi_w), outliers) in zip(medians, wanted):
            counts["boxes"] += 1
            what = f"{name} at {cat}"
            a0, a1 = sorted((pts[0][0], pts[1][0]))
            mid_a = (a0 + a1) / 2
            step = i - Fraction(len(names) - 1, 2)
            if step and seat is None:
                seat = (mid_a - middle) / step
                expect(0 < seat * len(names) <= gap + NEAR_X, f"box seats are {float(seat):.2f} wide, gap is {float(gap):.2f}")
            expect(close(mid_a - middle, step * (seat or 0), NEAR_X), f"{what} sits {float(mid_a - middle):.2f} from category centre")
            expect(close(pts[0][1], pixel(q2)) and close(pts[1][1], pixel(q2)), f"{what} median is at {float(pts[0][1])}, not {float(pixel(q2)):.2f}")
            want_box = sorted((pixel(q1), pixel(q3)))
            near_boxes = [b for b in boxes if close((b[0][0] + b[0][1]) / 2, mid_a, NEAR_X)]
            if q1 != q3:
                if len(near_boxes) != 1:
                    expect(False, f"{what} has {len(near_boxes)} boxes, not 1")
                else:
                    ba, bv = near_boxes[0]
                    expect(close(ba[0], a0) and close(ba[1], a1), f"{what} box width does not match median")
                    expect(close(bv[0], want_box[0]) and close(bv[1], want_box[1]), f"{what} box runs {float(bv[0])}..{float(bv[1])}, not {float(want_box[0]):.2f}..{float(want_box[1]):.2f}")
            else:
                expect(not near_boxes, f"{what} has a box, though its quartiles are equal")
            want_w = []
            if lo_w < q1:
                want_w.append(sorted((pixel(lo_w), pixel(q1))))
            if hi_w > q3:
                want_w.append(sorted((pixel(q3), pixel(hi_w))))
            want_w.sort()
            near_w = [w for w in whiskers if close((w[0][0] + w[1][0]) / 2, mid_a, NEAR_X)]
            used_whiskers += len(near_w)
            if len(near_w) != len(want_w):
                expect(False, f"{what} has {len(near_w)} whiskers, not {len(want_w)}")
            else:
                got_w = sorted(sorted((w[0][1], w[1][1])) for w in near_w)
                for w_pts in near_w:
                    expect(close(w_pts[0][0], mid_a, NEAR_X) and close(w_pts[1][0], mid_a, NEAR_X), f"{what} whisker is off centre")
                for (g0, g1), (w0, w1) in zip(got_w, want_w):
                    expect(close(g0, w0) and close(g1, w1), f"{what} whisker runs {float(g0)}..{float(g1)}, not {float(w0):.2f}..{float(w1):.2f}")
            for v in outliers:
                expected_dots.append((mid_a, pixel(v), cat, v))
        expect(used_whiskers == len(whiskers), f"{name} has {len(whiskers)} whiskers total, matched {used_whiskers}")
        if len(dots) != len(expected_dots):
            expect(False, f"{name} has {len(dots)} outlier dots, not {len(expected_dots)}")
        else:
            remaining = list(dots)
            for tx, ty, cat, v in expected_dots:
                counts["outliers"] += 1
                best_i = min(
                    range(len(remaining)),
                    key=lambda k: hypot(float((remaining[k][0][0] + remaining[k][0][1]) / 2 - tx), float((remaining[k][1][0] + remaining[k][1][1]) / 2 - ty)),
                )
                d = remaining.pop(best_i)
                mx, my = (d[0][0] + d[0][1]) / 2, (d[1][0] + d[1][1]) / 2
                expect(close(mx, tx, NEAR_X) and close(my, ty), f"{name} at {cat} outlier {float(v)} is at ({float(mx):.2f}, {float(my):.2f}), not ({float(tx):.2f}, {float(ty):.2f})")


def check_log(lines, svg, mark, which, across):
    legend = mark == "range_bar"
    x_labels, y_labels, series, drawn, key_colours = read(svg, across, legend=legend)
    log_x, log_y = "x" in which, "y" in which
    along = line_through([(number(t), p) for t, p in x_labels], True, log=log_x)
    pixel = line_through([(number(t), p) for t, p in y_labels], across, log=log_y)
    y_vals = [number(t) for t, _ in y_labels]
    y_span = (min(y_vals), max(y_vals))
    y_px_span = (min(p for _, p in y_labels), max(p for _, p in y_labels))
    parse = lambda s: None if s in ("none", "NaN") else Fraction(s)
    if mark == "line":
        runs, cur = [], []
        for line in lines:
            _, xs, ys = line.split("\t")
            x, y = parse(xs), parse(ys)
            ok = x is not None and y is not None and (not log_x or x > 0) and (not log_y or y > 0)
            if ok:
                cur.append((x, y))
            elif cur:
                runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        all_ys = [y for r in runs for _, y in r]
        if log_y and all_ys:
            expect(y_span[0] <= min(all_ys) and max(all_ys) <= y_span[1], f"log y labels {float(y_span[0])}..{float(y_span[1])} do not cover data {float(min(all_ys))}..{float(max(all_ys))}")
        want_paths = [r for r in runs if len(r) >= 2]
        want_dots = [r[0] for r in runs if len(r) == 1]
        got_paths = [s[2] for s in drawn if s[0] == "path" and not s[3]]
        got_dots = [s[2] for s in drawn if s[0] == "rect" and s[4] > 0]
        if len(got_paths) != len(want_paths):
            expect(False, f"{len(got_paths)} line paths drawn, not {len(want_paths)}")
        else:
            for got, want in zip(got_paths, want_paths):
                if len(got) != len(want):
                    expect(False, f"line path has {len(got)} points, not {len(want)}")
                    continue
                for (ga, gv), (x, y) in zip(got, want):
                    counts["log marks"] += 1
                    expect(close(ga, along(x)) and close(gv, pixel(y)), f"point ({float(x)}, {float(y)}) at ({float(ga)}, {float(gv)}), not ({float(along(x)):.2f}, {float(pixel(y)):.2f})")
                    if log_y:
                        expect(y_px_span[0] - NEAR <= gv <= y_px_span[1] + NEAR, f"point ({float(x)}, {float(y)}) at {float(gv)} lies outside log y axis {float(y_px_span[0])}..{float(y_px_span[1])}")
        if len(got_dots) != len(want_dots):
            expect(False, f"{len(got_dots)} lone dots drawn, not {len(want_dots)}")
        else:
            remaining = list(got_dots)
            for x, y in want_dots:
                counts["log marks"] += 1
                tx, ty = along(x), pixel(y)
                best_i = min(range(len(remaining)), key=lambda k: hypot(float((remaining[k][0][0] + remaining[k][0][1]) / 2 - tx), float((remaining[k][1][0] + remaining[k][1][1]) / 2 - ty)))
                d = remaining.pop(best_i)
                mx, my = (d[0][0] + d[0][1]) / 2, (d[1][0] + d[1][1]) / 2
                expect(close(mx, tx) and close(my, ty), f"lone point ({float(x)}, {float(y)}) at ({float(mx):.2f}, {float(my):.2f}), not ({float(tx):.2f}, {float(ty):.2f})")
    elif mark == "scatter":
        valid = []
        for line in lines:
            _, xs, ys = line.split("\t")
            x, y = parse(xs), parse(ys)
            if x is not None and y is not None and (not log_x or x > 0) and (not log_y or y > 0):
                valid.append((x, y))
        if log_y and valid:
            ys = [y for _, y in valid]
            expect(y_span[0] <= min(ys) and max(ys) <= y_span[1], f"log y labels {float(y_span[0])}..{float(y_span[1])} do not cover data {float(min(ys))}..{float(max(ys))}")
        got_dots = [s[2] for s in drawn if s[0] == "rect" and s[4] > 0]
        if len(got_dots) != len(valid):
            expect(False, f"{len(got_dots)} dots drawn, not {len(valid)}")
            return
        remaining = list(got_dots)
        for x, y in valid:
            counts["log marks"] += 1
            tx, ty = along(x), pixel(y)
            best_i = min(range(len(remaining)), key=lambda k: hypot(float((remaining[k][0][0] + remaining[k][0][1]) / 2 - tx), float((remaining[k][1][0] + remaining[k][1][1]) / 2 - ty)))
            d = remaining.pop(best_i)
            mx, my = (d[0][0] + d[0][1]) / 2, (d[1][0] + d[1][1]) / 2
            expect(close(mx, tx) and close(my, ty), f"dot ({float(x)}, {float(y)}) at ({float(mx):.2f}, {float(my):.2f}), not ({float(tx):.2f}, {float(ty):.2f})")
    elif mark == "range_bar":
        valid = []
        for line in lines:
            _, xs, los, his = line.split("\t")
            x, lo, hi = parse(xs), parse(los), parse(his)
            if x is not None and lo is not None and hi is not None and (not log_x or x > 0) and (not log_y or (lo > 0 and hi > 0)):
                valid.append((x, lo, hi))
        if log_y and valid:
            lo_all, hi_all = min(lo for _, lo, _ in valid), max(hi for _, _, hi in valid)
            expect(y_span[0] <= lo_all and hi_all <= y_span[1], f"log y labels {float(y_span[0])}..{float(y_span[1])} do not cover data {float(lo_all)}..{float(hi_all)}")
        bars = series[0][1]
        if len(bars) != len(valid):
            expect(False, f"{len(bars)} range bars drawn, not {len(valid)}")
            return
        for ((a0, a1), (v0, v1)), (x, lo, hi) in zip(sorted(bars), sorted(valid, key=lambda r: along(r[0]))):
            counts["log marks"] += 1
            want_v = sorted((pixel(lo), pixel(hi)))
            expect(close((a0 + a1) / 2, along(x), NEAR_X), f"range bar at {float(x)} centred at {float((a0 + a1) / 2):.2f}, not {float(along(x)):.2f}")
            expect(close(v0, want_v[0]) and close(v1, want_v[1]), f"range bar at {float(x)} runs {float(v0)}..{float(v1)}, not {float(want_v[0]):.2f}..{float(want_v[1]):.2f}")


def check_ref(lines, svg, across, axis):
    x_labels, y_labels, _, drawn, _ = read(svg, across, legend=False)
    pixel = line_through([(number(t), p) for t, p in y_labels], across)
    if axis == "category":
        ordered = sorted(x_labels, key=lambda l: l[1])
        at = dict(ordered)
        step = (ordered[-1][1] - ordered[0][1]) / (len(ordered) - 1)
        for (_, p0), (_, p1) in zip(ordered, ordered[1:]):
            expect(close(p1 - p0, step, NEAR_X), "category labels are not evenly spaced")
        x_at = lambda s: at[s]
        x_span = lambda a, b: (min(at[a], at[b]) - step / 2, max(at[a], at[b]) + step / 2)
    else:
        along = line_through([(number(t), p) for t, p in x_labels], True)
        x_at = lambda s: along(Fraction(s))
        x_span = lambda a, b: tuple(sorted((along(Fraction(a)), along(Fraction(b)))))
    want_yl, want_xl, want_yb, want_xb = [], [], [], []
    for line in lines:
        parts = line.split("\t")
        kind = parts[1]
        if kind == "y_line":
            want_yl.append((parts[2], pixel(Fraction(parts[2]))))
        elif kind == "x_line":
            want_xl.append((parts[2], x_at(parts[2])))
        elif kind == "y_band":
            want_yb.append((f"{parts[2]}..{parts[3]}", tuple(sorted((pixel(Fraction(parts[2])), pixel(Fraction(parts[3])))))))
        elif kind == "x_band":
            want_xb.append((f"{parts[2]}..{parts[3]}", x_span(parts[2], parts[3])))
    # Plot span from grid lines (1 px thick rects) checks line ends and separates y bands from x bands.
    grid = [s[2] for s in drawn if s[0] == "rect" and close(s[2][1][1] - s[2][1][0], 1)]
    plot_a = (min(g[0][0] for g in grid), max(g[0][1] for g in grid))
    plot_v = (min(g[1][0] for g in grid), max(g[1][0] for g in grid))
    ref_lines = [s[2] for s in drawn if s[0] == "path" and not s[3] and len(s[2]) == 2 and s[5] == Fraction("1.5")]
    ref_bands = [s[2] for s in drawn if s[0] == "path" and s[3] and len(s[2]) == 4]
    got_yl, got_xl = [], []
    for (a0, v0), (a1, v1) in ref_lines:
        if close(v0, v1):
            got_yl.append(((v0 + v1) / 2, sorted((a0, a1))))
        elif close(a0, a1):
            got_xl.append(((a0 + a1) / 2, sorted((v0, v1))))
    if len(got_yl) != len(want_yl):
        expect(False, f"{len(got_yl)} y reference lines drawn, not {len(want_yl)}")
    else:
        for (gp, span), (label, wp) in zip(sorted(got_yl), sorted(want_yl, key=lambda item: item[1])):
            counts["references"] += 1
            expect(close(gp, wp), f"y_line {label} is at {float(gp)}, not {float(wp):.2f}")
            expect(close(span[0], plot_a[0], 1) and close(span[1], plot_a[1], 1), f"y_line {label} spans {float(span[0])}..{float(span[1])}, not {float(plot_a[0]):.2f}..{float(plot_a[1]):.2f}")
    if len(got_xl) != len(want_xl):
        expect(False, f"{len(got_xl)} x reference lines drawn, not {len(want_xl)}")
    else:
        for (gp, span), (label, wp) in zip(sorted(got_xl), sorted(want_xl, key=lambda item: item[1])):
            counts["references"] += 1
            expect(close(gp, wp, NEAR_X), f"x_line {label} is at {float(gp)}, not {float(wp):.2f}")
            expect(close(span[0], plot_v[0], 1) and close(span[1], plot_v[1], 1), f"x_line {label} spans {float(span[0])}..{float(span[1])}, not {float(plot_v[0]):.2f}..{float(plot_v[1]):.2f}")
    if len(ref_bands) != len(want_yb) + len(want_xb):
        expect(False, f"{len(ref_bands)} reference bands drawn, not {len(want_yb) + len(want_xb)}")
        return
    got_yb, got_xb = [], []
    for corners in ref_bands:
        aspan = (min(p[0] for p in corners), max(p[0] for p in corners))
        vspan = (min(p[1] for p in corners), max(p[1] for p in corners))
        full_a = close(aspan[0], plot_a[0], 1) and close(aspan[1], plot_a[1], 1)
        full_v = close(vspan[0], plot_v[0], 1) and close(vspan[1], plot_v[1], 1)
        if full_a and not full_v:
            got_yb.append(vspan)
        elif full_v and not full_a:
            got_xb.append(aspan)
        else:
            expect(False, f"reference band span {aspan} x {vspan} does not match plot {plot_a} x {plot_v}")
    if len(got_yb) != len(want_yb):
        expect(False, f"{len(got_yb)} y bands drawn, not {len(want_yb)}")
    else:
        for (g0, g1), (label, (w0, w1)) in zip(sorted(got_yb), sorted(want_yb, key=lambda item: item[1])):
            counts["references"] += 1
            expect(close(g0, w0) and close(g1, w1), f"y_band {label} runs {float(g0)}..{float(g1)}, not {float(w0):.2f}..{float(w1):.2f}")
    if len(got_xb) != len(want_xb):
        expect(False, f"{len(got_xb)} x bands drawn, not {len(want_xb)}")
    else:
        for (g0, g1), (label, (w0, w1)) in zip(sorted(got_xb), sorted(want_xb, key=lambda item: item[1])):
            counts["references"] += 1
            expect(close(g0, w0, NEAR_X) and close(g1, w1, NEAR_X), f"x_band {label} runs {float(g0)}..{float(g1)}, not {float(w0):.2f}..{float(w1):.2f}")


def through_rows(rows, log=False):
    """The axis as a function from value to pixel, from the smallest and largest drawn row."""
    turn = (lambda v: log10(float(v))) if log else (lambda v: v)
    (v0, p0), (v1, p1) = min(rows), max(rows)
    return lambda v: p0 + (turn(v) - turn(v0)) * (p1 - p0) / (turn(v1) - turn(v0))


def line_corners(drawn, count):
    lines = [s[2] for s in drawn if s[0] == "path" and not s[3]]
    if len(lines) != 1 or len(lines[0]) != count:
        raise ValueError(f"lines with {[len(l) for l in lines]} corners, not one with {count}")
    return lines[0]


FIRST_DAY = datetime(1970, 1, 1)


def rounds_of_time(first, last):
    """Every row of round times that an axis can have between two moments: parts of an hour, full hours, days, Mondays, months or years. Each comes with its step in seconds."""
    midnight = first.replace(hour=0, minute=0, second=0)
    monday = midnight - timedelta(days=first.weekday())
    starts = [(minutes, midnight) for minutes in (15, 30, 60, 120, 180, 360, 720, 1440, 2880)] + [(2880, midnight + timedelta(days=1)), (7 * 1440, monday)]
    for minutes, start in starts:
        step = timedelta(minutes=minutes)
        if (last - first) / step > 100:
            continue  # an axis has at most about 50 labels
        yield minutes * 60, [t for t in (start + i * step for i in range((last - start) // step + 1)) if t >= first]
    for months in 1, 3, 6, 12, 24, 60:
        starts = [datetime(m // 12, m % 12 + 1, 1) for m in range(first.year * 12, last.year * 12 + 12) if m % months == 0]
        yield months * 30 * 86400, [t for t in starts if first <= t <= last]


def finest_part(pattern):
    units = {"Y": 360 * 86400, "y": 360 * 86400, "m": 30 * 86400, "b": 30 * 86400, "B": 30 * 86400, "H": 3600, "M": 60, "S": 1, "T": 1}
    return min(units.get(part, 86400) for part in re.findall("%-?([A-Za-z])", pattern.replace("%%", "")))


def check_dates(lines, svg, kind):
    _, pattern, offset = lines[0].split("\t")
    # The offset moves moments, but never calendar days.
    shift = int(offset) if kind == "moments" else 0
    x_labels, _, _, drawn, _ = read(svg, False, legend=False)
    times = [int(line.split("\t")[1]) + shift for line in lines[1:]]
    pixel = through_rows([(t, x) for t, (x, _) in zip(times, line_corners(drawn, len(times)))])
    first, last = (FIRST_DAY + timedelta(seconds=t) for t in (times[0], times[-1]))
    labels = sorted(x_labels, key=lambda l: l[1])
    counts["dates"] += len(labels)

    # A step finer than the pattern is only for an axis that would have fewer than two times without it.
    steps = [(step, row) for step, row in rounds_of_time(first, last) if len(row) > 1]
    steps = [s for s in steps if s[0] >= finest_part(pattern)] or steps
    rows = []
    for _, row in steps:
        texts = [t.strftime(pattern) for t in row]
        rows.append([(text, pixel((t - FIRST_DAY) // timedelta(seconds=1))) for i, (t, text) in enumerate(zip(row, texts)) if i == 0 or text != texts[i - 1]])
    fits = any(len(row) == len(labels) and all(a == b and close(p, q, NEAR_X) for (a, p), (b, q) in zip(labels, row)) for row in rows)
    expect(fits, f"{pattern} {offset}: the labels {[(text, float(p)) for text, p in labels]} from {first} to {last} are not all round times of one step, each at its place")

    counts["described dates"] += 2
    found = re.search(r"x axis: (.*), y axis", svg)
    # Over a few days the time of day follows, where the pattern has none.
    clock = "" if kind == "days" or last - first > timedelta(days=7) or finest_part(pattern) < 86400 else ", %H:%M"
    a, b = first.strftime(pattern + clock), last.strftime(pattern + clock)
    want = a if a == b else f"{a} to {b}"
    expect(found and found[1] == want, f"{pattern} {offset}: the description says {found and found[1]!r}, not {want!r}")


class Format:
    """How an axis writes its numbers, from a line that `format_line` printed and the marks of the chart."""

    def __init__(self, fields, decimal, thousands):
        self.kind, self.prefix, self.suffix, decimals, scale, ends = fields
        self.kind = self.kind.removeprefix("Format.")
        self.decimals = None if decimals == "none" else min(10, int(decimals))
        self.log, self.kept = scale == "log", ends == "kept"
        self.decimal, self.thousands = decimal, thousands

    def value(self, text):
        """The number that a reader takes from a label."""
        minus, rest = text.startswith("-"), text.removeprefix("-")
        if not rest.startswith(self.prefix) or not rest.endswith(self.suffix):
            raise ValueError(f"{text!r} is not between {self.prefix!r} and {self.suffix!r}")
        digits = rest[len(self.prefix) : len(rest) - len(self.suffix)]
        power = {"%": -2, "k": 3, "M": 6, "B": 9, "T": 12}.get(digits[-1:], 0)
        whole, _, part = (digits[:-1] if power else digits).partition(self.decimal)
        plain = whole.replace(self.thousands, "") if self.thousands else whole
        if not re.fullmatch("[0-9]+", plain) or not re.fullmatch("[0-9]*", part):
            raise ValueError(f"{text!r} cannot be read with the marks {self.decimal!r} and {self.thousands!r}")
        value = Decimal(f"{plain}.{part or 0}").scaleb(power)
        return -value if minus else value

    def sized(self, value):
        """A value without its sign in the unit that the format gives it, and the sign of this unit."""
        size = abs(value)
        if self.kind == "Percent":
            return size.scaleb(2), "%"
        if self.kind == "Compact" and size < Decimal("1e15"):
            for power, letter in (12, "T"), (9, "B"), (6, "M"), (3, "k"):
                if size >= Decimal(10) ** power:
                    return size.scaleb(-power), letter
        return size, ""

    def write(self, value, decimals, least):
        """The label of a value, with thousands marked from `least` digits on."""
        size, letter = self.sized(value)
        whole, _, part = f"{size:.{decimals}f}".partition(".")
        if len(whole) >= least:
            whole = f"{int(whole):,}".replace(",", self.thousands)
        return ("-" if value < 0 else "") + self.prefix + whole + (self.decimal + part if part else "") + letter + self.suffix


def check_labels(texts, form):
    """The values of an axis's labels. Each is written as the format asks for."""
    values = [form.value(text) for text in texts]
    sizes = [form.sized(value)[0] for value in values]
    least = 4 if any(size >= 10000 for size in sizes) else 5
    needed = [max(0, -size.normalize().as_tuple().exponent) for size in sizes]
    if not form.log:
        needed = [max(needed, default=0)] * len(needed)
    if form.decimals is not None:
        enough = max(needed, default=0) <= form.decimals
        expect(enough or form.kept, f"{texts} have more than {form.decimals} decimals, though the step is free")
        if enough:
            needed = [form.decimals] * len(needed)
    for text, value, decimals in zip(texts, values, needed):
        want = form.write(value, decimals, least)
        expect(text == want, f"the label {text!r} should read {want!r}")
    return values


def is_full(values, low, high, log):
    """Whether labels are all the round numbers of one step from one end of the rows to the other."""
    values = sorted(Fraction(v) for v in values)
    if log:
        powers = range(-12, 20)
        grids = [[d * Fraction(10) ** e for e in powers for d in (1, 2, 5)]] + [[Fraction(10) ** e for e in powers if e % n == k] for n in (1, 2, 3) for k in range(n)]
        return any(set(values) <= set(grid) and {v for v in grid if low <= v <= high} <= set(values) for grid in grids)
    step = values[1] - values[0]
    even = all(b - a == step for a, b in zip(values, values[1:])) and (values[0] / step).denominator == 1
    return even and round_below(step) == step and values[0] - step < low and values[-1] + step > high


def check_numbers(lines, svg, across):
    fields = [line.split("\t")[1:] for line in lines]
    marks, x_form, y_form = fields[0], Format(fields[1], *fields[0]), Format(fields[2], *fields[0])
    rows = [(Fraction(x), Fraction(y)) for x, y in fields[3:]]
    x_labels, y_labels, _, drawn, _ = read(svg, across, legend=False)
    corners = line_corners(drawn, len(rows))
    for side, labels, form in (0, x_labels, x_form), (1, y_labels, y_form):
        pixel = through_rows([(row[side], corner[side]) for row, corner in zip(rows, corners)], form.log)
        texts = [text for text, _ in labels]
        values = check_labels(texts, form)
        ends = [row[side] for row in rows]
        expect(len(set(values)) == len(values) > 1 and is_full(values, min(ends), max(ends), form.log), f"{marks}: the labels {texts} are not all round numbers of one step from {float(min(ends))} to {float(max(ends))}")
        for value, (text, p) in zip(values, labels):
            counts["numbers"] += 1
            want = pixel(Fraction(value))
            expect(close(p, want, NEAR_X), f"the label {text!r} is at {float(p)}, not {float(want):.2f}")
        if side == 0 and form.decimals is None:
            # Every x of these rows is a whole number.
            expect(all(value % 1 == 0 for value in values), f"whole x values have the labels {texts}")


def round_below(v):
    return max(d * Fraction(10) ** e for e in range(-12, 16) for d in (1, 2, 5) if d * Fraction(10) ** e <= v)


def check_sizes(lines, svg, kind):
    header = lines[0].split("\t")[1:]
    form = Format(header[:6], *header[6:])
    sizes = sorted(Fraction(line.split("\t")[1]) for line in lines[1:])
    page, circles, texts = None, [], []
    for e in ET.fromstring(svg):
        tag, get = e.tag.split("}")[1], lambda key: Fraction(e.get(key))
        if tag == "rect":
            page = page or e.get("fill")
            if e.get("rx") is not None:
                border = get("stroke-width") if e.get("stroke-width") else 0
                circles.append((e.get("fill") == page, get("width") + border, get("x") + get("width"), get("y") + get("height") / 2))
        elif tag == "text" and e.get("text-anchor") is None:
            texts.append((get("x"), get("y") - get("font-size") * BASELINE, e.text))
    bubbles = sorted(width for hollow, width, _, _ in circles if not hollow)
    if len(bubbles) != len(sizes):
        raise ValueError(f"{len(bubbles)} bubbles drawn, not {len(sizes)}")
    across = lambda size: float(bubbles[-1]) * sqrt(float(size / sizes[-1]))
    for width, size in zip(bubbles, sizes):
        expect(abs(float(width) - max(5, across(size))) <= 0.05, f"the bubble of {float(size)} is {float(width):.2f} wide, not {across(size):.2f}")
    hollow = sorted((c for c in circles if c[0]), key=lambda c: c[2])
    names = [min((t for t in texts if t[0] > right and close(t[1], middle)), default=(0, 0, ""))[2] for _, _, right, middle in hollow]
    keys = [Fraction(value) for value in check_labels(names, form)]
    for (_, width, _, _), text, value in zip(hollow, names, keys):
        counts["example circles"] += 1
        expect(abs(float(width) - across(value)) <= 0.05, f"the example circle {text!r} is {float(width):.2f} wide, not {across(value):.2f}")
    # A circle no wider than the smallest dot is left out, and a narrow chart leaves out the small ones first.
    wanted = [v for v in (round_below(sizes[-1] / share) for share in (25, 5, 1)) if across(v) > 5]
    fits = keys == wanted if kind == "all" else 0 < len(keys) < len(wanted) and keys == wanted[-len(keys) :]
    expect(fits, f"the example circles are {[float(k) for k in keys]}, not {[float(v) for v in wanted]}")


def check_error(lines, svg, kind, across):
    xs, ys, _, drawn, _ = read(svg, across, legend=False)
    along = line_through([(number(t), p) for t, p in xs], True)
    labels = [(number(t), p) for t, p in ys]
    pixel = line_through(labels, across, log=kind == "log")
    values = [v for v, _ in labels]
    rows = [line.split("\t")[1:] for line in lines]
    if kind == "grouped":
        # Rows are in x order, with both groups at every x. Grid lines are one pixel thick.
        bars = sorted(sum(bounds[0]) / 2 for tag, _, bounds, *_ in drawn if tag == "rect" and bounds[1][1] - bounds[1][0] > 1)
        expect(len(bars) == len(rows), f"{len(bars)} grouped bars for {len(rows)} rows")
    wanted = []
    for i, (_, x, _, low, high) in enumerate(rows):
        if low in ("none", "NaN") or high in ("none", "NaN"):
            continue
        lo, hi = sorted((number(low), number(high)))
        if kind == "log" and lo <= 0:
            continue
        expect(min(values) <= lo <= hi <= max(values), f"{lo} to {hi} outside axis")
        middle = bars[i] if kind == "grouped" else along(number(x))
        wanted.append((middle, *sorted((pixel(lo), pixel(hi)))))
    found = []
    for tag, _, points, filled, _, width, *_ in drawn:
        if tag != "path" or filled or width != Fraction("1.5"):
            continue
        ends = sorted(set(y for x, y in points))
        expect(len(ends) == 2, f"unexpected ends {ends}")
        centres = []
        for end in ends:
            cap = [x for x, y in points if y == end]
            expect(close(max(cap) - min(cap), 8), f"wrong cap width at {end}")
            centres.append((min(cap) + max(cap)) / 2)
        expect(close(centres[0], centres[-1]), "caps do not line up")
        stems = [(a, b) for a, b in zip(points, points[1:]) if a[1] != b[1]]
        expect(len(stems) == 1 and all(close(x, centres[0]) for x, _ in stems[0]), "stem misses the cap centre")
        found.append((centres[0], ends[0], ends[-1]))
    expect(len(found) == len(wanted), f"{len(found)} error bars, expected {len(wanted)}")
    for actual, expected in zip(sorted(found), sorted(wanted)):
        counts["error bars"] += 1
        expect(all(close(a, b) for a, b in zip(actual, expected)), f"error bar {actual}, expected {expected}")


def check_spark(lines, svg, kind):
    expect(ET.fromstring(svg).find(".//{*}text") is None, "sparkline has text")
    values = [float(line.split("\t")[1]) for line in lines]
    bars = kind == "bars"
    scale = log10 if kind == "log" else float
    ends = values + ([0] if bars else [])
    low, high = scale(min(ends)), scale(max(ends))
    pixel = lambda v: 20 - 16 * (scale(v) - low) / (high - low)
    drawn = read(svg, False, False)[3]
    if bars:
        points = []
        for tag, _, (xs, ys), *_ in drawn:
            expect(tag == "rect", "expected a bar")
            base, tip = sorted(ys, key=lambda y: abs(y - pixel(0)))
            expect(close(base, pixel(0)), f"bar starts at {base}, expected {pixel(0)}")
            points.append((sum(xs) / 2, tip))
    else:
        expect(len(drawn) == 1 and drawn[0][0] == "path", "expected one line")
        points = drawn[0][2]
    expect(len(points) == len(values), f"{len(points)} points, expected {len(values)}")
    for i, ((x, y), value) in enumerate(zip(points, values)):
        along = (i + 0.5) / len(values) if bars else i / (len(values) - 1)
        at = 4 + 92 * along
        expect(close(x, at) and close(y, pixel(value)), f"{value} at {x}, {y}, expected {at}, {pixel(value)}")
        counts["sparkline points"] += 1


def check(lines, svg):
    words = case.split()
    mark = words[0]
    if mark == "spark":
        return check_spark(lines, svg, words[1])
    if mark == "error":
        return check_error(lines, svg, words[1], words[2] == "horizontal")
    if mark == "pie":
        return check_pie(lines, svg, Fraction(words[1]))
    if mark == "bubble":
        return check_bubble(lines, svg, words[1] == "horizontal")
    if mark == "heatmap":
        return check_heatmap(lines, svg)
    if mark == "band":
        return check_band(lines, svg, words[1] == "horizontal", words[2])
    if mark == "box":
        return check_box(lines, svg, words[1] == "horizontal")
    if mark == "log":
        return check_log(lines, svg, words[1], words[2], words[3] == "horizontal")
    if mark == "ref":
        return check_ref(lines, svg, words[1] == "horizontal", words[2])
    if mark == "dates":
        return check_dates(lines, svg, words[1])
    if mark == "numbers":
        return check_numbers(lines, svg, words[1] == "horizontal")
    if mark == "sizes":
        return check_sizes(lines, svg, words[1])
    mark, how, direction, axis = words + ["category"] if mark == "values" else words
    place = how.removeprefix("Place.")
    x_labels, y_labels, series, _, _ = read(svg, direction == "horizontal")
    pixel = line_through([(number(text), p) for text, p in y_labels], direction == "horizontal")
    rows = []
    for line in lines:
        _, name, x, y = line.split("\t")
        # 0.3 and 0.1 + 0.2 are one place on a number axis, and two categories.
        x = f"x{x}" if axis == "category" else Fraction(str(round(float(x), 9)))
        rows.append((name, x, None if y in ("none", "NaN") else Fraction(y)))
    names = seen(name for name, _, _ in rows)
    if [name for name, _ in series] != names:
        raise ValueError(f"the legend shows {[name for name, _ in series]}, not {names}")
    if place == "Percent":
        shares = [number(text) for text, _ in y_labels]
        expect(all(text.endswith("%") for text, _ in y_labels) and (min(shares), max(shares)) == (-1, 1), "the axis does not run from -100% to 100%")
    if axis == "number":
        along = line_through([(number(text), p) for text, p in x_labels], True)
    if mark == "histogram":
        return check_bins(rows, series[0][1], Fraction(how), along, pixel)
    places = seen(x for _, x, _ in rows)
    if axis == "category":
        at = dict(x_labels)
        expect([text for text, _ in sorted(x_labels, key=lambda label: label[1])] == places, "the categories are not in the order of the table")
    else:
        at = {x: along(x) for x in places}
    ends = ends_of_parts(rows, names, places, place)
    if mark in ("bar", "values"):
        check_bars(names, series, places, ends, at, pixel, place == "Grouped")
    else:
        check_areas(series, places, ends, at, pixel)
    if mark == "values":
        check_values(svg, direction == "horizontal", place, names, series, places, ends, at, pixel)


program = "build/maths"
subprocess.run(["scripts/blood", "build", "demo.maths.main", "--release", "-o", program], cwd=ROOT, check=True)
output = subprocess.run([ROOT / program], check=True, capture_output=True, encoding="utf-8").stdout
cases = output.split("==> ")[1:]
for text in cases:
    case, *lines = text.splitlines()
    rows = [line for line in lines if line.startswith("row\t")]
    before = sum(counts.values()) - counts["axis labels"]
    try:
        check(rows, "\n".join(lines[len(rows) :]))
    except (ValueError, KeyError, IndexError, ET.ParseError) as e:
        expect(False, f"cannot be read: {e!r}")
    expect(sum(counts.values()) - counts["axis labels"] > before, "no parts were compared")

errors += [f"no {what} were compared" for what, n in counts.items() if not n]
for error in errors[:20]:
    print(f"check-maths: {error}", file=sys.stderr)
if errors or not cases:
    sys.exit(f"check-maths: {len(errors)} differences in {len(cases)} charts")
print(f"check-maths: {len(cases)} charts match: " + ", ".join(f"{n} {what}" for what, n in counts.items()))
