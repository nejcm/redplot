#!/bin/sh
# Fails unless this checkout agrees with the tag it is to be released under, and names everything that does not.
# usage: scripts/check-release.sh vX.Y.Z   run it before tagging; the Release check workflow runs it for each pushed tag
set -eu
cd "$(dirname "$0")/.."
bad=0
fail() { echo "check-release: $1" >&2; bad=1; }
if [ $# != 1 ] || ! echo "$1" | grep -qxE 'v[0-9]+\.[0-9]+\.[0-9]+'; then
  echo "check-release: usage: scripts/check-release.sh vX.Y.Z" >&2
  exit 1
fi
version=${1#v}
escaped=$(echo "$version" | sed 's/\./\\./g')

for file in core/package.blood ui/package.blood; do
  grep -qF "version: \"$version\"" "$file" || fail "$file does not say version $version"
done
first=$(sed -n 's/^## //p' CHANGELOG.md | head -n 1)
echo "$first" | grep -qxE "$escaped \([0-9]{4}-[0-9]{2}-[0-9]{2}\)" || fail "the first heading of CHANGELOG.md is \"$first\", not \"$version (YYYY-MM-DD)\""
[ "$(grep -cF "tag: \"$1\"" README.md)" = 2 ] || fail "README.md does not install core and ui from $1"
for file in README.md docs/get-started.md; do
  grep -qF "redplot ${version%.*} needs" "$file" || fail "$file does not say \"redplot ${version%.*} needs\""
done
[ -z "$(git status --porcelain -- core ui CHANGELOG.md README.md docs/get-started.md)" ] || fail "commit first: a tag holds only what is committed"
git merge-base --is-ancestor HEAD origin/main || fail "HEAD is not on origin/main"

[ $bad = 0 ] || exit 1
echo "check-release: ok for $1"
