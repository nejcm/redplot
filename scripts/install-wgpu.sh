#!/bin/sh
# Unpacks the wgpu-native release that Blood's ui needs on Linux into .wgpu. macOS does not need it.
set -eu
cd "$(dirname "$0")/.."

version=29.0.1.1
sum=95a4d90c071005a98d03eab348beaa6b07e16eb00d1dcdb9f8348f75eb97ec5a
[ "$(uname -sm)" = "Linux x86_64" ] || { echo "only Linux x86_64 is supported" >&2; exit 1; }

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
curl -fsSL --proto '=https' --retry 3 -o "$tmp/wgpu.zip" \
  "https://github.com/gfx-rs/wgpu-native/releases/download/v$version/wgpu-linux-x86_64-release.zip"
echo "$sum  $tmp/wgpu.zip" | sha256sum -c -
rm -rf .wgpu
unzip -q "$tmp/wgpu.zip" 'include/*' 'lib/libwgpu_native.so' -d .wgpu
