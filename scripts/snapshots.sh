#!/bin/sh
# Draws the gallery charts and their hover tables into build/snapshots, compares them with gallery/, and checks docs/.vitepress/theme/live.js against the library. Exits 1 on any difference or failure.
# usage: scripts/snapshots.sh [--accept]   --accept replaces gallery/ with the new pictures and tables: look at them first
set -eu
cd "$(dirname "$0")/.."
fail() { echo "snapshots: $1" >&2; exit 1; }
case "$#${1:-}" in 0 | 1--accept) ;; *) fail "usage: scripts/snapshots.sh [--accept]" ;; esac

new=build/snapshots
rm -rf "$new" build/gallery build/gallery.txt build/hover build/hover.txt
mkdir -p "$new"
scripts/blood build demo.gallery.main --release -o build/gallery || fail "the build failed"
build/gallery > build/gallery.txt || fail "the gallery program failed"
names=$(sed -n 's/^==> //p' build/gallery.txt)
[ -n "$names" ] || fail "the gallery program printed no charts"
# Anything else could write outside build/snapshots.
if echo "$names" | grep -qvE '^[a-z0-9][a-z0-9-]*\.(svg|json)$'; then fail "a gallery file name may only hold a-z, 0-9 and -"; fi
[ -z "$(echo "$names" | sort | uniq -d)" ] || fail "two gallery files have the same name"
awk -v dir="$new" '/^==> /{ if (file) close(file); file = dir "/" $2; next } { print > file }' build/gallery.txt || fail "the output could not be split"
for name in $names; do
  case "$name" in
    *.svg) end="</svg>" ;;
    *.json) end="]}" ;;
  esac
  [ "$(tail -n 1 "$new/$name" 2>/dev/null)" = "$end" ] || fail "$name is empty or cut off"
done

if [ "${1:-}" = --accept ]; then
  mkdir -p gallery
  rm -f gallery/*.svg gallery/*.json
  cp "$new"/*.svg "$new"/*.json gallery/
fi
diff -r gallery "$new" || fail "the pictures or tables differ from gallery/; look at $new, then run scripts/snapshots.sh --accept"
echo "snapshots: $(echo "$names" | wc -l | tr -d ' ') pictures and tables match"

command -v node > /dev/null || fail "node is missing; install Node to compare docs/.vitepress/theme/live.js with the library"
scripts/blood build demo.hover.main --release -o build/hover || fail "the hover check build failed"
build/hover > build/hover.txt || fail "the hover check program failed"
node scripts/check-live.mjs || fail "the page's script differs from the library"
