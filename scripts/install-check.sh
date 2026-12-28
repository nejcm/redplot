#!/bin/sh
# Builds the README's code as a fresh app outside the repo that installs redplot from Git, and draws both charts into build/install-check.
# usage: scripts/install-check.sh [url ref]   ref is a full 40-character commit id, a tag that starts with v, or a branch. Without them: this repo at HEAD, so commit first
set -eu
cd "$(dirname "$0")/.."
root=$PWD
fail() { echo "install-check: $1" >&2; exit 1; }
case $# in
  0) url=file://$root ref=$(git rev-parse HEAD)
     [ -z "$(git status --porcelain -- core ui)" ] || fail "commit core and ui first: the app installs HEAD"
     export BLOOD_PKG_ALLOW_LOCAL=1 ;;
  2) url=$1 ref=$2 ;;
  *) fail "usage: scripts/install-check.sh [url ref]" ;;
esac
case $url$ref in *[\&\|\\]*) fail "the url and ref cannot hold &, | or \\" ;; esac
if echo "$ref" | grep -qE '^[0-9a-f]{40}$'; then kind=rev; else case $ref in v*) kind=tag ;; *) kind=branch ;; esac; fi

tmp=${TMPDIR:-/tmp}
app=${tmp%/}/redplot-install-check
mark=.made-by-redplot-install-check
if [ -L "$app" ] || { [ -e "$app" ] && [ ! -f "$app/$mark" ]; }; then fail "$app is not this script's; move it away"; fi
rm -rf "$app"
mkdir "$app"
trap 'rm -rf "$app"' EXIT
trap 'exit 1' INT TERM
touch "$app/$mark"

for file in package.blood main.blood live.blood; do
  awk -v mark="<!-- install-check: $file -->" '$0 == mark { on = 1; next } on && /^```/ { if (code) exit; code = 1; next } code' README.md > "$app/$file"
  [ -s "$app/$file" ] || fail "README.md has no code for $file"
done
sed "s|url: \"[^\"]*\", tag: \"[^\"]*\"|url: \"$url\", $kind: \"$ref\"|" "$app/package.blood" > "$app/package.new"
mv "$app/package.new" "$app/package.blood"
[ "$(grep -cF "url: \"$url\", $kind: \"$ref\"" "$app/package.blood")" -eq 2 ] || fail "the README's dependency lines have changed shape"

blood=$root/.toolchain/toolchains/v$(sed -n 's/^ *toolchain: "\(.*\)".*/\1/p' "$app/package.blood")/blood
[ -x "$blood" ] || fail "run scripts/install-blood.sh first; the README asks for $blood"
if [ "$(uname -s)" != Darwin ]; then
  export BLOOD_CC="$root/.wgpu/bin/wgpu-cc"
  [ -x "$BLOOD_CC" ] || fail "run scripts/install-wgpu.sh first"
fi
out=$root/build/install-check
rm -rf "$out"
mkdir -p "$out"
cd "$app"
"$blood" pkg lock
# A build skips code that no program uses.
"$blood" check
"$blood" build charts.main -o chart
"$blood" build charts.live.main -o live
./chart > "$out/chart.svg"
xmllint --noout "$out/chart.svg"
# Without this flag it opens a window.
./live --headless-render "$out/live.png" --frames 20
[ -s "$out/live.png" ] || fail "the live chart gave no picture"
echo "install-check: ok, look at $out/chart.svg and $out/live.png"
