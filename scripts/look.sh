#!/bin/sh
# Draws every chart as SVG and live, in memory and never in a window, and puts them on one page: build/look/index.html.
# usage: scripts/look.sh [--against <commit>]   --against also draws that commit's charts, and exits 3 if a live picture differs from it
set -eu
cd "$(dirname "$0")/.."
fail() { echo "look: $1" >&2; exit 1; }
against=
case "$#${1:-}" in 0) ;; 2--against) against=$2 ;; *) fail "usage: scripts/look.sh [--against <commit>]" ;; esac
[ -z "$against" ] || git rev-parse -q --verify "$against^{commit}" > /dev/null || fail "there is no commit $against"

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

# Same sizes as in demo/src/look.blood.
width_of() { case $1 in spark-*) echo 100 ;; bubble-narrow*) echo 260 ;; *) echo 640 ;; esac; }
height_of() { case $1 in spark-*) echo 24 ;; *) echo 320 ;; esac; }

# Files are named <chart>-<theme>-<scale>[-hover, -keys, -highlight or -app].png; -app has the colours of Blood's own theme. Tab gives the chart the focus, then come three presses of the right arrow.
shoot() {
  case $1 in spark-*) at="52 12" ;; donut) at="390 150" ;; bubble-narrow) at="130 150" ;; *) at="300 150" ;; esac
  {
    echo "open $(width_of "$1") $(height_of "$1") $2 $1"
    for theme in light dark; do
      f=$out/$1-$theme-$2
      printf '%s\n' "theme $theme" "shot $f-app.png" "style $theme" "shot $f.png" "move $at" "shot $f-hover.png" "move -5 -5" \
        "key 9" "key 63235" "key 63235" "key 63235" "shot $f-keys.png" "key 27"
    done
    case " $highlights " in
      *" $1 "*)
        echo highlight
        for theme in light dark; do
          printf '%s\n' "style $theme" "move $at" "shot $out/$1-$theme-$2-highlight.png" "move -5 -5"
        done ;;
    esac
  } | build/shots
}
highlights="five-lines overlapping-bars error-grouped see-through"
families="line area bar histogram scatter bubble range-band box-plot heatmap pie"
# All at once would start some 150 programs, each with a graphics device of its own.
most_jobs=8
jobs=
running=0
drain() {
  for job in $jobs; do wait "$job" || fail "a live chart could not be drawn"; done
  jobs= running=0
}
started() {
  jobs="$jobs $1" running=$((running + 1))
  [ "$running" -lt "$most_jobs" ] || drain
}
for name in $families; do
  case $name in pie) at="390 150" ;; scatter) at="300 191" ;; bubble) at="230 144" ;; *) at="300 150" ;; esac
  for scale in 1 2; do
    f=$out/neon-$name-$scale
    printf '%s\n' "open 640 320 $scale neon-$name" "style neon" "shot $f.png" "move $at" "shot $f-hover.png" | build/shots &
    started $!
  done
done
for name in $all; do shoot "$name" 2 & started $!; done
shoot line 1 & started $!
drain

# usage: pic <theme> <file> <caption>
pic() { echo "<figure class='$1'><img src=\"$2\" width=$(width_of "$2") height=$(height_of "$2") alt=\"\"><figcaption>$3</figcaption></figure>"; }
# usage: zoom <theme> <file> <times> <left> <top> <caption>   shows the part of a picture that starts at left, top
zoom() {
  echo "<figure class=$1><div class=zoom><img src=\"$2\" width=$((640 * $3)) height=$((320 * $3)) style=\"left:-$(($4 * $3))px;top:-$(($5 * $3))px\" alt=\"\"></div><figcaption>$6</figcaption></figure>"
}
svg_and_live() {
  pic light "$1.svg" "SVG, light"; pic light "$1-light-2.png" "Live, light"
  pic dark "$1-dark.svg" "SVG, dark"; pic dark "$1-dark-2.png" "Live, dark"
}
# usage: swatches <theme> <caption> <colour> <colour>
swatches() { echo "<figure class=$1><i style=\"background:$3\"></i><i style=\"background:$4\"></i><figcaption>$2</figcaption></figure>"; }
# usage: ramp <theme> <caption> <c1> <c2> <c3> <c4> <c5>
ramp() {
  echo "<figure class='$1 ramp'><i style=\"background:#$3\"></i><i style=\"background:#$4\"></i><i style=\"background:#$5\"></i><i style=\"background:#$6\"></i><i style=\"background:#$7\"></i><figcaption>$2</figcaption></figure>"
}

light="8f61f0 ee6c4d 1c9ad6 d6559a b98200 1f8a70"
dark="8f61f0 e8674a 1795d0 d6559a b07d00 1f9e86"
neon="ffae0c ff1770 22e5ff a855f7 39ff88 ff1918"
one_neon="3a1230 7a1450 c9156a ff5c9a ffd3e4"
two_neon="ffd08a c77a00 3a2c3a 128ea3 9af3ff"
one_light="ebe3fd c9b4f9 a37cf3 7443d9 43218f"
one_dark="362a55 5539a0 8f61f0 b99bf7 e9e0fd"
two_light="9a3412 ec8a50 dfe0e4 6ba0f3 1e4fae"
two_dark="fdc49c d57a40 3a4252 4b83dd bcd6fd"
# usage: has_list <colour>...   whether style.blood has a list of exactly these colours in this order, on one line or several
has_list() {
  want=
  for colour; do want="$want,srgb(0x$colour,1.0)"; done
  tr -d ' \n' < core/src/style.blood | grep -qF -e "[${want#,}]" -e "[${want#,},]"
}
stale=
for palette in "$light" "$dark" "$neon"; do has_list $palette || stale=yes; done
[ -z "$stale" ] || echo "look: the series colours have changed, so the colour-blind numbers and swatches in scripts/look.sh are out of date" >&2
scale_stale=
for scale in "$one_light" "$one_dark" "$two_light" "$two_dark" "$one_neon" "$two_neon"; do
  has_list $scale || scale_stale=yes
done
[ -z "$scale_stale" ] || echo "look: the heatmap colour scales have changed, so the scale numbers and swatches in scripts/look.sh are out of date" >&2

{
cat <<'HTML'
<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>redplot: how the charts look</title>
<style>
body { margin: 0 auto; padding: 16px 24px; max-width: 2596px; font: 15px/1.45 system-ui, sans-serif; color: #111113; background: #fff }
h2 { margin: 48px 0 8px; padding-top: 12px; border-top: 2px solid #111113 }
h3 { margin: 32px 0 4px }
h3::first-letter { text-transform: uppercase }
p { margin: 4px 0 8px; max-width: 80ch }
.row { display: flex; flex-wrap: wrap; gap: 12px; max-width: 1292px }
/* Four pictures across or two, never three: that would part the pairs. */
@media (min-width: 2660px) { .row { max-width: none } }
figure { margin: 0; padding: 0 0 6px; outline: 1px solid #cbd5e1 }
figure img { display: block }
figcaption { padding: 0 12px; font-size: 13px }
.light { background: #fff; color: #76747a }
.dark { background: #22201f; color: #98948f }
.neon { background: #0b0710; color: #a8947a }
.app-light { background: #fff; color: #475569 }
.app-dark { background: #111; color: #ccc }
.zoom { position: relative; width: 640px; height: 240px; overflow: hidden }
.zoom img { position: absolute; max-width: none }
.grey img { filter: grayscale(1) }
.corner img { image-rendering: pixelated }
.swatches figure { width: 200px }
.swatches i { display: inline-block; width: 100px; height: 60px; vertical-align: top }
.swatches figure.ramp { width: 250px }
.swatches figure.ramp i { width: 50px }
table { border-collapse: collapse; font-size: 14px }
th, td { padding: 2px 14px; text-align: right; border-bottom: 1px solid #e2e8f0 }
th:first-child, td:first-child { text-align: left }
.close { font-weight: 700; background: #fef3c7 }
</style>
<h1>How the charts look</h1>
<p>SVG is the picture you save to a file. Live is the chart inside an app. Under <a href="#charts">Every chart</a>, each one is shown in both, in light and dark. Live pictures are drawn for a sharp (Retina) screen unless the caption says otherwise. Pairs stand side by side when the window is at least 1350 pixels wide.</p>
<p>Jump to: <a href="#questions">Worth a closer look</a> · <a href="#highlight">Highlight</a> · <a href="#charts">Every chart</a> · <a href="#neon">Neon</a> · <a href="#states">Keyboard, ordinary screens and app colours</a> · <a href="#numbers">Colour-blind numbers</a></p>
<h2 id="questions">Worth a closer look</h2>
<h3>1. The closest colours with red-green colour blindness</h3>
<p>In light these are the second and fifth series, in dark the fourth and sixth. The names under the swatches are the two kinds of red-green colour blindness. Lines and dots also differ by dash or shape. Bars in a group or stack have names where they fit, and other bars have neither.</p>
HTML
[ -z "$stale" ] || echo "<p class=close>The series colours have changed since these swatches and the numbers below were worked out.</p>"
echo "<div class='row swatches'>"
swatches light "Normal sight, difference 26.6" "#ee6c4d" "#b98200"
swatches light "Protanopia, difference 9.0" "#8f8249" "#978400"
swatches light "Deuteranopia, difference 6.3" "#af9e4a" "#a4920d"
echo "</div><div class='row swatches' style='margin-top:12px'>"
swatches dark "Normal sight, difference 51.2" "#d6559a" "#1f9e86"
swatches dark "Protanopia, difference 26.2" "#66769c" "#989485"
swatches dark "Deuteranopia, difference 5.5" "#898d97" "#888888"
echo "</div><h3>2. Overlapping bars differ only by colour</h3>"
echo "<p>Bars have no pattern, so only the colour says which is which.</p><div class=row>"
pic light overlapping-bars-light-2.png "Live, light"; pic dark overlapping-bars-dark-2.png "Live, dark"
echo "</div><h3>3. A fifth line is solid again</h3>"
echo "<p>There are four line patterns. The fifth line, Centre, has the same solid line as the first, North, so only the colour differs.</p><div class=row>"
pic light five-lines-light-2.png "Live, light"; pic dark five-lines-dark-2.png "Live, dark"
echo "</div><h3>4. See-through areas look different live</h3>"
echo "<p>Where an area lies over bars, a line or another area, the SVG and the live chart mix the colours differently. Over the plain page the two match, and a fading area almost does.</p><div class=row>"
svg_and_live see-through
echo "</div><h3>5. The top number sits close under the title</h3>"
echo "<p>There are 11 pixels between the title and the top number of the left axis. Shown at twice the size.</p><div class=row>"
zoom light bar.svg 2 0 0 "SVG, twice the size"; zoom light bar-light-2.png 2 0 0 "Live, twice the size"
echo "</div><h3>6. The title and the text</h3>"
echo "<p>The title is 14 pixels and semibold. All text uses the computer's own font (system-ui), so it looks different on other systems. Live text looks thinner than the SVG's, most of all the grey labels. The SVG estimates how wide a text is and the live chart measures it, so one can show more axis labels than the other, most of all with long dates. Real size.</p><div class=row>"
svg_and_live line
echo "</div><h3>7. The legend and the left edge</h3>"
echo "<p>The names in the legend stand further apart in the SVG, and the live plot starts up to about three pixels further right. In the horizontal bar chart it starts four further left. Shown at twice the size.</p><div class=row>"
zoom light line.svg 2 0 0 "SVG, twice the size"; zoom light line-light-2.png 2 0 0 "Live, twice the size"
echo "</div><h3>8. The right edge</h3>"
echo "<p>A dot at the end of the axis lies half outside the plot, and so does the last label below it. This is the same in the SVG and live. Shown at four times the size.</p><div class=row>"
zoom light scatter-light-2.png 4 480 30 "Live, the last dot"; zoom light line-light-2.png 4 480 260 "Live, the last label"
echo "</div><h3>9. The box with the values</h3>"
echo "<p>The box has the colour of the text, so it is dark on a light page and light on a dark one. A key close to that colour gets a thin outline, or takes the grey of the title if it is a line or a dot. See tooltip keys under <a href='#charts'>Every chart</a>.</p><div class=row>"
pic light line-light-2-hover.png "Live, light"; pic dark line-dark-2-hover.png "Live, dark"
echo "</div><h3>10. Sharp corners of a line</h3>"
echo "<p>At a sharp bend the line's corner is round in the SVG and square in the live chart. First at real size, then eight times as large.</p><div class=row>"
pic light sharp-bends.svg "SVG, light"; pic light sharp-bends-light-2.png "Live, light"
echo "</div><div class='row corner' style='margin-top:12px'>"
zoom light sharp-bends.svg 8 47 58 "SVG, eight times the size"; zoom light sharp-bends-light-2.png 8 47 58 "Live, eight times the size"
echo "</div><h3>11. Charts without colour</h3>"
echo "<p>The live pictures in grey. Names, dashes, shapes, numbers, gaps and the order in the legend have to tell the parts apart.</p><div class=row>"
for name in bar-grouped bar-stacked bar-percent bar-values values-negative area-stacked stacked-negative grouped-horizontal area-percent area-stacked-steps range-band band-by bubble bubble-overlap heatmap heatmap-two-ways heatmap-dense pie donut pie-nine box-plot box-plot-grouped box-seven box-few reference-lines reference-horizontal log bubble-log-x log-narrow dates-iso dates-german dates-hours candles bubble-categories bubble-narrow no-name no-name-titles; do
  pic "light grey" "$name-light-2.png" "$name, light"; pic "dark grey" "$name-dark-2.png" "$name, dark"
done
echo "</div><h2 id=highlight>Highlight</h2>"
echo "<p>The picked series keeps its colour. Compare its key in the legend, also in grey. The tooltip keeps all colours.</p>"
for name in $highlights; do
  echo "<h3>$(echo "$name" | tr - ' ')</h3><div class=row>"
  for shade in "" grey; do
    for theme in light dark; do
      pic "$theme $shade" "$name-$theme-2-highlight.png" "Live, $theme${shade:+ in grey}"
    done
  done
  echo "</div>"
done
echo "<h2 id=charts>Every chart</h2>"
for name in $all; do
  case $name in overlapping-bars | five-lines | see-through | sharp-bends) continue ;; esac
  echo "<h3>$(echo "$name" | tr - ' ')</h3><div class=row>"
  svg_and_live "$name"
  # Nothing to point at in a chart without data.
  if [ "$name" != empty ] && [ "$name" != spark-empty ]; then
    pic light "$name-light-2-hover.png" "Live, light, mouse over the chart"; pic dark "$name-dark-2-hover.png" "Live, dark, mouse over the chart"
  fi
  echo "</div>"
done
echo "<h2 id=neon>Neon</h2><p>The live glow has a slightly harder edge than the SVG blur. Dense lines lose their glow.</p><div class=row>"
for name in $families; do
  pic neon "neon-$name.svg" "SVG, $name"
  pic neon "neon-$name-2.png" "Live, $name"
  pic neon "neon-$name-1.png" "Live, $name, ordinary screen"
  pic neon "neon-$name-1-hover.png" "With the pointer, ordinary screen"
  pic neon "neon-$name-2-hover.png" "With the pointer, high resolution"
  echo "</div><div class=row>"
done
echo "</div><div class='row swatches' style='margin-top:12px'>"
set -- $neon
swatches neon "First and second" "#$1" "#$2"
swatches neon "Third and fourth" "#$3" "#$4"
swatches neon "Fifth and sixth" "#$5" "#$6"
echo "</div><p>The closest neon colours are the second and sixth for normal sight (20.2), and the first and fifth for protanopia (14.3) and deuteranopia (11.9).</p>"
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
<p>How different each pair of series colours looks; a larger number is easier to tell apart. The marked numbers are below 15, the closest ones.</p>
<table>
<tr><th><th colspan=3>Light<th colspan=3>Dark
<tr><th>Pair<th>Normal<th>Protanopia<th>Deuteranopia<th>Normal<th>Protanopia<th>Deuteranopia
HTML
while IFS='|' read -r pair numbers; do
  echo "<tr><td>$pair"
  for n in $numbers; do if [ "${n%.*}" -lt 15 ]; then echo "<td class=close>$n"; else echo "<td>$n"; fi; done
done <<'TABLE'
violet, coral|42.6 51.6 57.4 42.0 51.0 56.9
violet, sky|29.0 12.1 7.6 28.2 11.0 6.7
violet, pink|22.4 14.0 22.3 22.4 14.0 22.3
violet, amber|61.3 60.3 61.3 61.0 59.9 60.4
violet, teal|42.7 37.8 29.8 43.2 37.3 27.0
coral, sky|50.6 43.4 50.3 50.3 42.8 50.0
coral, pink|27.9 37.1 29.4 27.2 36.4 30.2
coral, amber|26.6 9.0 6.3 27.2 9.1 6.6
coral, teal|55.6 11.6 25.0 56.2 14.5 23.0
sky, pink|51.7 14.1 17.1 51.1 12.6 17.2
sky, amber|54.2 51.0 54.2 53.7 50.5 53.5
sky, teal|30.6 31.4 26.1 28.4 28.9 22.0
pink, amber|51.5 44.6 32.5 51.3 44.1 32.0
pink, teal|48.3 25.2 11.4 51.2 26.2 5.5
amber, teal|38.4 19.5 26.4 38.5 21.3 25.6
TABLE
cat <<'HTML'
</table>
<p>The numbers were worked out once for the current colours. Colour blindness is simulated at full strength with the method of Machado, Oliveira and Fernandes (2009), and the difference is the CIEDE2000 colour distance.</p>
<h3 id="scales">Heatmap colour scales</h3>
<p>Five stops each, mixed in sRGB between them. Step distances are the smallest of 8 equal steps across 9 values; page distance is the lowest stop (or zero for two-way scales) against the page; mirrored is the smallest distance between opposite values on two-way scales; number contrast is the worst WCAG contrast of white or black text across the whole scale.</p>
HTML
[ -z "$scale_stale" ] || echo "<p class=close>The heatmap colour scales have changed since these swatches and numbers were worked out.</p>"
echo "<div class='row swatches'>"
ramp light "Light, one way" $one_light
ramp dark "Dark, one way" $one_dark
ramp light "Light, two ways" $two_light
ramp dark "Dark, two ways" $two_dark
ramp neon "Neon, one way" $one_neon
ramp neon "Neon, two ways" $two_neon
echo "</div>"
cat <<'HTML'
<table style="margin-top:12px">
<tr><th>Scale<th>Normal<th>Protanopia<th>Deuteranopia<th>Tritanopia<th>Lowest/zero vs page (worst)<th>Mirrored sides (worst)<th>Number contrast (min)<th>Monotonic lightness
<tr><td>Light, one way<td>7.2<td>6.7<td>6.8<td>4.7<td>5.8<td>—<td>4.60:1<td>yes
<tr><td>Dark, one way<td>6.7<td>6.4<td>5.9<td>5.9<td>8.1<td>—<td>4.61:1<td>yes
<tr><td>Light, two ways<td>11.0<td>10.9<td>12.2<td>11.8<td>6.6<td>30.9<td>4.59:1<td>up to zero, then down
<tr><td>Dark, two ways<td>9.3<td>9.9<td>8.5<td>9.7<td>14.4<td>32.3<td>4.59:1<td>down to zero, then up
<tr><td>Neon, one way<td>6.5<td>4.0<td>5.7<td>6.7<td>8.1<td>—<td>4.61:1<td>yes
<tr><td>Neon, two ways<td>11.3<td>12.1<td>10.4<td>11.2<td>11.5<td>31.9<td>4.61:1<td>down to zero, then up
</table>
</html>
HTML
} > "$out/index.html"

for file in $(sed -n 's/.*<img src="\([^"]*\)".*/\1/p' "$out/index.html" | sort -u); do
  [ -s "$out/$file" ] || fail "$out/$file is missing or empty"
  # Blood packs PNGs loosely, so use the gzipped size to spot a blank picture.
  case $file in spark-*) minimum=400 ;; *) minimum=2000 ;; esac
  case $file in *.png) [ "$(gzip -c "$out/$file" | wc -c)" -ge "$minimum" ] || fail "$out/$file is blank" ;; esac
  case $file in
    *.svg) [ "$(tail -n 1 "$out/$file")" = "</svg>" ] || fail "$out/$file is cut off" ;;
    *-highlight.png) if cmp -s "$out/$file" "$out/${file%-*}-hover.png"; then fail "$out/$file looks the same as a normal hover"; fi ;;
    *-hover.png | *-keys.png | *-app.png) if cmp -s "$out/$file" "$out/${file%-*}.png"; then fail "$out/$file looks the same as the plain chart"; fi ;;
  esac
done
echo "look: open $out/index.html"

[ -n "$against" ] || exit 0
# Both are drawn on this machine, since another graphics chip may paint differently.
old=build/against
rm -rf "$old"
mkdir -p "$old"
git archive "$against" | tar -x -C "$old"
ln -s "$PWD/.toolchain" "$old/.toolchain"
[ ! -d .wgpu ] || ln -s "$PWD/.wgpu" "$old/.wgpu"
"$old/scripts/look.sh" > "$old/look.log" || fail "$against could not be drawn, see $old/look.log"
differ=0
for file in "$old"/build/look/*.png; do
  name=${file##*/}
  if [ ! -e "$out/$name" ]; then echo "look: $name is gone"; differ=$((differ + 1))
  elif ! cmp -s "$file" "$out/$name"; then echo "look: $name differs"; differ=$((differ + 1)); fi
done
for file in "$out"/*.png; do [ -e "$old/build/look/${file##*/}" ] || echo "look: ${file##*/} is new"; done
[ "$differ" = 0 ] || { echo "look: $differ live pictures differ from $against or are gone; compare $out with $old/build/look" >&2; exit 3; }
echo "look: every live picture of $against is unchanged"
