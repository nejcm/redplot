#!/bin/sh
# Installs the Blood version pinned in workspace.blood into .toolchain, checked against blood.sha256.
set -eu
cd "$(dirname "$0")/.."

version=$(sed -n 's/^ *toolchain: "\(.*\)".*/\1/p' workspace.blood)
case "$(uname -sm)" in
  "Linux x86_64") host=linux-x86_64 ;;
  "Darwin arm64") host=macos-arm64 ;;
  *) echo "unsupported system: $(uname -sm)" >&2; exit 1 ;;
esac
archive="blood-$version-$host.tar.gz"
sums="$PWD/scripts/blood.sha256"

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
fetch() { curl -fsSL --proto '=https' --retry 3 -o "$tmp/$1" "$2"; }
fetch install.sh "https://raw.githubusercontent.com/anomalyco/blood/v$version/tools/install/install.sh"
fetch "$archive" "https://github.com/anomalyco/blood/releases/download/v$version/$archive"

grep '  install.sh$' "$sums" > "$tmp/install.sha256"
if command -v shasum >/dev/null; then check="shasum -a 256 -c"; else check="sha256sum -c"; fi
(cd "$tmp" && $check install.sha256)
sh "$tmp/install.sh" --root "$PWD/.toolchain" --version "$version" --no-default \
  --archive "$tmp/$archive" --checksums "$sums"
