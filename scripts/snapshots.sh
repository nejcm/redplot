#!/bin/sh
# Draws the gallery charts into build/snapshots and compares them with gallery/. Exits 1 on any difference or failure.
# usage: scripts/snapshots.sh [--accept]   --accept replaces gallery/ with the new pictures: look at them first
set -eu
cd "$(dirname "$0")/.."
fail() { echo "snapshots: $1" >&2; exit 1; }
case "$#${1:-}" in 0 | 1--accept) ;; *) fail "usage: scripts/snapshots.sh [--accept]" ;; esac

new=build/snapshots
rm -rf "$new" build/gallery build/gallery.txt
mkdir -p "$new"
scripts/blood build demo.gallery.main --release -o build/gallery || fail "the build failed"
build/gallery > build/gallery.txt || fail "the gallery program failed"
names=$(sed -n 's/^==> //p' build/gallery.txt)
[ -n "$names" ] || fail "the gallery program printed no charts"
# Anything else could write outside build/snapshots.
if echo "$names" | grep -qvE '^[a-z0-9][a-z0-9-]*\.svg$'; then fail "a chart name may only hold a-z, 0-9 and -"; fi
[ -z "$(echo "$names" | sort | uniq -d)" ] || fail "two charts have the same name"
awk -v dir="$new" '/^==> /{ file = dir "/" $2; next } { print > file }' build/gallery.txt || fail "the output could not be split"
for name in $names; do
  [ "$(tail -n 1 "$new/$name" 2>/dev/null)" = "</svg>" ] || fail "$name is empty or cut off"
done

if [ "${1:-}" = --accept ]; then
  mkdir -p gallery
  rm -f gallery/*.svg
  cp "$new"/*.svg gallery/
fi
diff -r gallery "$new" || fail "the pictures differ from gallery/; look at $new, then run scripts/snapshots.sh --accept"
echo "snapshots: $(echo "$names" | wc -l) pictures match"
