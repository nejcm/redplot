#!/bin/sh
# Draws every chart as SVG and live, in memory and never in a window, and puts them on one page: build/look/index.html.
set -eu
cd "$(dirname "$0")/.."
fail() { echo "look: $1" >&2; exit 1; }

version=$(sed -n 's/^ *toolchain: "\(.*\)".*/\1/p' workspace.blood)
[ -x ".toolchain/toolchains/v$version/blood" ] || fail "Blood $version is missing; run scripts/install-blood.sh"
if [ "$(uname -s)" = Linux ]; then
  [ -x .wgpu/bin/wgpu-cc ] || fail "wgpu-native is missing; run scripts/install-wgpu.sh"
  command -v clang > /dev/null || fail "clang is missing"
  export BLOOD_CC="$PWD/.wgpu/bin/wgpu-cc"
fi

out=build/look
rm -rf "$out" build/look-svg build/look.txt build/shots
mkdir -p "$out"
scripts/blood build demo.look.main --release -o build/look-svg || fail "the SVG program did not build"
scripts/blood build demo.shots.main --release -o build/shots || fail "the live program did not build"
build/look-svg > build/look.txt || fail "the SVG program failed"
# Anything else could write outside build/look.
if sed -n 's/^==> //p' build/look.txt | grep -qvE '^[a-z0-9][a-z0-9-]*\.svg$'; then fail "a chart name may only hold a-z, 0-9 and -"; fi
[ -z "$(grep '^==> ' build/look.txt | sort | uniq -d)" ] || fail "two charts have the same name"
awk -v dir="$out" '/^==> /{ file = dir "/" $2; next } { print > file }' build/look.txt || fail "the SVG output could not be split"
all=$(sed -n 's/^==> \(.*\)-dark\.svg$/\1/p' build/look.txt)

# Files are named <chart>-<theme>-<scale>[-hover, -keys or -app].png; -app has the colours of Blood's own theme. Tab gives the chart the focus, then come three presses of the right arrow.
shoot() {
  {
    echo "open 640 320 $2 $1"
    for theme in light dark; do
      f=$out/$1-$theme-$2
      printf '%s\n' "theme $theme" "shot $f-app.png" "style $theme" "shot $f.png" "move 300 150" "shot $f-hover.png" "move -5 -5" \
        "key 9" "key 63235" "key 63235" "key 63235" "shot $f-keys.png" "key 27"
    done
  } | build/shots
}
jobs=
for name in $all; do shoot "$name" 2 & jobs="$jobs $!"; done
shoot line 1 & jobs="$jobs $!"
for job in $jobs; do wait "$job" || fail "a live chart could not be drawn"; done

# usage: pic <theme> <file> <caption>
pic() { echo "<figure class=$1><img src=\"$2\" width=640 height=320 alt=\"\"><figcaption>$3</figcaption></figure>"; }
# usage: zoom <theme> <file> <times> <left> <top> <caption>   shows the part of a picture that starts at left, top
zoom() {
  echo "<figure class=$1><div class=zoom><img src=\"$2\" width=$((640 * $3)) height=$((320 * $3)) style=\"left:-$(($4 * $3))px;top:-$(($5 * $3))px\" alt=\"\"></div><figcaption>$6</figcaption></figure>"
}
svg_and_live() {
  pic light "$1.svg" "SVG, light"; pic light "$1-light-2.png" "Live, light"
  pic dark "$1-dark.svg" "SVG, dark"; pic dark "$1-dark-2.png" "Live, dark"
}
# usage: swatches <theme> <caption> <blue> <violet>
swatches() { echo "<figure class=$1><i style=\"background:$3\"></i><i style=\"background:$4\"></i><figcaption>$2</figcaption></figure>"; }

light="2563eb f97316 10b981 8b5cf6 ec4899 06b6d4"
dark="60a5fa fb923c 34d399 a78bfa f472b6 22d3ee"
stale=
for colour in $light $dark; do grep -q "0x$colour" core/src/style.blood || stale=yes; done
[ -z "$stale" ] || echo "look: the series colours have changed, so the colour-blind numbers and swatches in scripts/look.sh are out of date" >&2

{
cat <<'HTML'
<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>redplot: how the charts look</title>
<style>
body { margin: 0 auto; padding: 16px 24px; max-width: 2596px; font: 15px/1.45 system-ui, sans-serif; color: #0f172a; background: #fff }
h2 { margin: 48px 0 8px; padding-top: 12px; border-top: 2px solid #0f172a }
h3 { margin: 32px 0 4px }
h3::first-letter { text-transform: uppercase }
p { margin: 4px 0 8px; max-width: 80ch }
.row { display: flex; flex-wrap: wrap; gap: 12px; max-width: 1292px }
/* Four pictures across or two, never three: that would part the pairs. */
@media (min-width: 2660px) { .row { max-width: none } }
figure { margin: 0; padding: 0 0 6px; outline: 1px solid #cbd5e1 }
figure img { display: block }
figcaption { padding: 0 12px; font-size: 13px }
.light { background: #fff; color: #475569 }
.dark { background: #0f172a; color: #cbd5e1 }
.app-light { background: #fff; color: #475569 }
.app-dark { background: #111; color: #ccc }
.zoom { position: relative; width: 640px; height: 240px; overflow: hidden }
.zoom img { position: absolute; max-width: none }
.corner img { image-rendering: pixelated }
.swatches figure { width: 200px }
.swatches i { display: inline-block; width: 100px; height: 60px; vertical-align: top }
table { border-collapse: collapse; font-size: 14px }
th, td { padding: 2px 14px; text-align: right; border-bottom: 1px solid #e2e8f0 }
th:first-child, td:first-child { text-align: left }
.close { font-weight: 700; background: #fef3c7 }
</style>
<h1>How the charts look</h1>
<p>SVG is the picture you save to a file. Live is the chart inside an app. Under <a href="#charts">Every chart</a>, each one is shown in both, in light and dark. Live pictures are drawn for a sharp (Retina) screen unless the caption says otherwise. Pairs stand side by side when the window is at least 1350 pixels wide.</p>
<p>Jump to: <a href="#questions">Please look at these</a> · <a href="#charts">Every chart</a> · <a href="#states">Keyboard, ordinary screens and app colours</a> · <a href="#numbers">Colour-blind numbers</a></p>
<h2 id="questions">Please look at these</h2>
<h3>1. Blue and violet look alike with red-green colour blindness</h3>
<p>These are the first and fourth series. The names under the swatches are the two kinds of red-green colour blindness. Lines and dots also differ by dash or shape; bars do not. Is that good enough, or should one colour change?</p>
HTML
[ -z "$stale" ] || echo "<p class=close>The series colours have changed since these swatches and the numbers below were worked out.</p>"
echo "<div class='row swatches'>"
swatches light "Normal sight, difference 13.8" "#2563eb" "#8b5cf6"
swatches light "Protanopia, difference 2.6" "#0076f0" "#007dfb"
swatches light "Deuteranopia, difference 7.2" "#0064e8" "#0078f3"
echo "</div><div class='row swatches' style='margin-top:12px'>"
swatches dark "Normal sight, difference 19.3" "#60a5fa" "#a78bfa"
swatches dark "Protanopia, difference 4.2" "#81aafe" "#679efe"
swatches dark "Deuteranopia, difference 0.3" "#6c9cf8" "#6b9bf7"
echo "</div><h3>2. Overlapping bars differ only by colour</h3>"
echo "<p>Bars have no pattern, so only the colour says which is which.</p><div class=row>"
pic light overlapping-bars-light-2.png "Live, light"; pic dark overlapping-bars-dark-2.png "Live, dark"
echo "</div><h3>3. A fifth line is solid again</h3>"
echo "<p>There are four line patterns. The fifth line, Centre, has the same solid line as the first, North, so only the colour differs.</p><div class=row>"
pic light five-lines-light-2.png "Live, light"; pic dark five-lines-dark-2.png "Live, dark"
echo "</div><h3>4. See-through areas look more washed out live</h3>"
echo "<p>Where an area lies over bars, a line or another area, the live chart dulls what is underneath more than the SVG does. Over the plain page the two match.</p><div class=row>"
svg_and_live see-through
echo "</div><h3>5. The top number sits close under the title</h3>"
echo "<p>There are 11 pixels between the title and the top number of the left axis. Shown at twice the size.</p><div class=row>"
zoom light bar.svg 2 0 0 "SVG, twice the size"; zoom light bar-light-2.png 2 0 0 "Live, twice the size"
echo "</div><h3>6. The title and the text</h3>"
echo "<p>The title is 14 pixels and semibold. All text uses the computer's own font (system-ui), so it looks different on other systems. Live text looks thinner than the SVG's, most of all the grey labels. Real size.</p><div class=row>"
svg_and_live line
echo "</div><h3>7. The legend and the left edge</h3>"
echo "<p>The names in the legend stand further apart in the SVG, and the live plot starts up to about three pixels further right. In the horizontal bar chart it starts four further left. Shown at twice the size.</p><div class=row>"
zoom light line.svg 2 0 0 "SVG, twice the size"; zoom light line-light-2.png 2 0 0 "Live, twice the size"
echo "</div><h3>8. The right edge</h3>"
echo "<p>A dot at the end of the axis lies half outside the plot, and so does the last label below it. This is the same in the SVG and live. Shown at four times the size.</p><div class=row>"
zoom light scatter-light-2.png 4 480 30 "Live, the last dot"; zoom light line-light-2.png 4 480 260 "Live, the last label"
echo "</div><h3>9. The box with the values, in dark</h3>"
echo "<p>In dark, the box has the page's colour and a faint border, so over lines it barely stands out. Light is next to it to compare.</p><div class=row>"
pic light line-light-2-hover.png "Live, light"; pic dark line-dark-2-hover.png "Live, dark"
echo "</div><h3>10. Sharp corners of a line</h3>"
echo "<p>At a sharp bend the line's corner is round in the SVG and square in the live chart. First at real size, then eight times as large.</p><div class=row>"
pic light sharp-bends.svg "SVG, light"; pic light sharp-bends-light-2.png "Live, light"
echo "</div><div class='row corner' style='margin-top:12px'>"
zoom light sharp-bends.svg 8 47 58 "SVG, eight times the size"; zoom light sharp-bends-light-2.png 8 47 58 "Live, eight times the size"
echo "</div><h2 id=charts>Every chart</h2>"
for name in $all; do
  case $name in overlapping-bars | five-lines | see-through | sharp-bends) continue ;; esac
  echo "<h3>$(echo "$name" | tr - ' ')</h3><div class=row>"
  svg_and_live "$name"
  # Nothing to point at in a chart without data.
  if [ "$name" != empty ]; then
    pic light "$name-light-2-hover.png" "Live, light, mouse over the chart"; pic dark "$name-dark-2-hover.png" "Live, dark, mouse over the chart"
  fi
  echo "</div>"
done
echo "<h2 id=states>Keyboard, ordinary screens and app colours</h2>"
for name in bar line; do
  echo "<h3>$name, point chosen with the arrow keys</h3><div class=row>"
  pic light "$name-light-2-keys.png" "Live, light"; pic dark "$name-dark-2-keys.png" "Live, dark"
  echo "</div>"
done
echo "<h3>line, drawn for an ordinary screen</h3><p>These have half the detail, so they look softer on a Retina screen than they would on the screen they are for.</p><div class=row>"
for state in ":plain" "-hover:mouse over the chart" "-keys:chosen with the arrow keys"; do
  for theme in light dark; do pic $theme "line-$theme-1${state%%:*}.png" "Ordinary screen, $theme, ${state#*:}"; done
done
echo "</div>"
echo "<h3>line, in an app that uses its theme's colours</h3><p>An app can give its charts the colours of its own Blood theme. The page, text and grid then differ a little from the SVG.</p><div class=row>"
pic app-light line-light-2-app.png "Live, light app theme"; pic app-dark line-dark-2-app.png "Live, dark app theme"
echo "</div>"
cat <<'HTML'
<h2 id="numbers">Colour-blind numbers</h2>
<p>How different each pair of series colours looks; a larger number is easier to tell apart. The marked numbers are below 10, the closest ones.</p>
<table>
<tr><th><th colspan=3>Light<th colspan=3>Dark
<tr><th>Pair<th>Normal<th>Protanopia<th>Deuteranopia<th>Normal<th>Protanopia<th>Deuteranopia
HTML
while IFS='|' read -r pair numbers; do
  echo "<tr><td>$pair"
  for n in $numbers; do if [ "${n%.*}" -lt 10 ]; then echo "<td class=close>$n"; else echo "<td>$n"; fi; done
done <<'TABLE'
blue, orange|55.2 61.8 69.4 49.3 53.7 57.3
blue, green|51.5 51.2 46.7 42.3 43.0 38.0
blue, violet|13.8 2.6 7.2 19.3 4.2 0.3
blue, pink|35.6 13.0 30.5 40.4 12.0 19.5
blue, cyan|33.0 22.5 21.2 22.4 13.4 11.0
orange, green|57.7 16.8 19.5 51.9 15.5 18.0
orange, violet|53.0 62.0 65.4 49.7 55.9 57.4
orange, pink|39.3 45.0 28.9 41.1 43.8 33.2
orange, cyan|51.2 45.4 49.9 49.7 43.7 48.3
green, violet|51.4 50.8 43.3 47.4 45.7 38.0
green, pink|80.4 38.2 12.2 76.9 36.6 17.2
green, cyan|28.8 32.8 31.0 27.1 32.1 30.4
violet, pink|25.4 14.1 27.5 22.2 11.7 19.6
violet, cyan|35.9 20.9 16.2 35.5 17.3 11.2
pink, cyan|66.2 19.6 17.6 64.3 16.6 13.7
TABLE
cat <<'HTML'
</table>
<p>The numbers were worked out once for the current colours. Colour blindness is simulated at full strength with the method of Machado, Oliveira and Fernandes (2009), and the difference is the CIEDE2000 colour distance.</p>
</html>
HTML
} > "$out/index.html"

for file in $(sed -n 's/.*<img src="\([^"]*\)".*/\1/p' "$out/index.html" | sort -u); do
  [ -s "$out/$file" ] || fail "$out/$file is missing or empty"
  # A picture of one colour gzips to about 500 bytes, the emptiest real one to over 6,000. Its own size says less: Blood packs PNGs loosely.
  case $file in *.png) [ "$(gzip -c "$out/$file" | wc -c)" -ge 2000 ] || fail "$out/$file is blank" ;; esac
  case $file in
    *.svg) [ "$(tail -n 1 "$out/$file")" = "</svg>" ] || fail "$out/$file is cut off" ;;
    *-hover.png | *-keys.png | *-app.png) if cmp -s "$out/$file" "$out/${file%-*}.png"; then fail "$out/$file looks the same as the plain chart"; fi ;;
  esac
done
echo "look: open $out/index.html"
