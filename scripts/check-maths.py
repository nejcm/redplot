#!/usr/bin/env python3
"""Works out every part of grouped, stacked, 100% and histogram charts again from their rows, and compares it with the SVG. Exits 1 on any difference.

The rules come from docs/charts, never from the library's code: a mistake copied from there would go unseen.
"""
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from math import ceil, floor, log2
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEAR = 0.02  # an SVG has two decimals
NEAR_X = 0.05  # places along x are worked out from several of them
GAP = 2  # the most a part is shortened where it meets the one before it
INSET = 1  # the most a bar is narrower than its place, on each side
WIDTH_FACTOR = Fraction("1.6")
BASELINE = Fraction("0.35")  # a text stands this share of its size below its middle

errors = []
counts = {"bars": 0, "area corners": 0, "bins": 0, "axis labels": 0}


def expect(ok, text):
    if not ok:
        errors.append(f"{case}: {text}")


def close(a, b, by=NEAR):
    return abs(a - b) <= by


def line_through(labels, rising):
    """The axis as a function from value to pixel, from its first and last label. Every other label must lie on it, and pixels rise with the values or fall."""
    if len({v for v, _ in labels}) < 2:
        raise ValueError("an axis has fewer than two labels")
    labels = sorted(labels)
    (v0, p0), (v1, p1) = labels[0], labels[-1]
    expect(p1 > p0 if rising else p1 < p0, f"the axis from {float(v0)} to {float(v1)} runs the wrong way")
    pixel = lambda v: p0 + (v - v0) * (p1 - p0) / (v1 - v0)
    for v, p in labels:
        counts["axis labels"] += 1
        expect(close(p, pixel(v)), f"the label {float(v)} is at {float(p)}, not {float(pixel(v)):.2f}")
    return pixel


def number(text):
    return Fraction(text[:-1]) / 100 if text.endswith("%") else Fraction(text)


def read(svg, across):
    """Both axes' labels as (text, pixel), and each series' name and shapes. A shape is (from, to) along x and along the values, or the corners of an area."""
    texts, shapes = [], []
    for e in ET.fromstring(svg):
        tag, get = e.tag.split("}")[1], lambda key: Fraction(e.get(key))
        if tag == "text":
            texts.append((e.get("text-anchor"), get("x"), get("y") - get("font-size") * BASELINE, e.text))
        elif tag == "rect":
            x, y = (get("x"), get("x") + get("width")), (get("y"), get("y") + get("height"))
            shapes.append((e.get("fill"), (y, x) if across else (x, y), True))
        elif tag == "path":
            corners = [tuple(map(Fraction, p.split())) for p in re.split("[ML]", e.get("d").rstrip("Z"))[1:]]
            colour = e.get("fill") if e.get("fill") != "none" else e.get("stroke")
            shapes.append((colour, [(y, x) for x, y in corners] if across else corners, e.get("fill") != "none"))
    lowest = max(y for _, _, y, _ in texts)
    left = [(text, y) for anchor, _, y, text in texts if anchor == "end"]
    below = [(text, x) for anchor, x, y, text in texts if anchor == "middle" and y == lowest]
    names = [text for anchor, _, _, text in texts if anchor is None]
    # The page's background comes first, then one legend key for each series.
    keys, drawn = shapes[1 : 1 + len(names)], shapes[1 + len(names) :]
    series = [(name, [s[1] for s in drawn if s[0] == key[0] and s[2]]) for name, key in zip(names, keys)]
    return (left, below, series) if across else (below, left, series)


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


def check_areas(series, places, ends, at, pixel):
    for name, areas in series:
        if len(areas) != 1 or len(areas[0]) != 2 * len(places):
            expect(False, f"{name} has {[len(a) for a in areas]} corners, not {2 * len(places)}")
            continue
        order = sorted(places, key=lambda x: at[x])
        wanted = [(x, ends[name, x][1]) for x in order] + [(x, ends[name, x][0]) for x in reversed(order)]
        for (along, value), (x, v) in zip(areas[0], wanted):
            counts["area corners"] += 1
            expect(close(along, at[x], NEAR_X) and close(value, pixel(v)), f"{name} at {x}: a corner at {float(value)}, not {float(pixel(v)):.2f}")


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


def check(lines, svg):
    mark, how, direction, axis = case.split()
    place = how.removeprefix("Place.")
    x_labels, y_labels, series = read(svg, direction == "horizontal")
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
    if mark == "bar":
        check_bars(names, series, places, ends, at, pixel, place == "Grouped")
    else:
        check_areas(series, places, ends, at, pixel)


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

for error in errors[:20]:
    print(f"check-maths: {error}", file=sys.stderr)
if errors or not cases:
    sys.exit(f"check-maths: {len(errors)} differences in {len(cases)} charts")
print(f"check-maths: {len(cases)} charts match: " + ", ".join(f"{n} {what}" for what, n in counts.items()))
