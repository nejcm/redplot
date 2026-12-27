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

# Blood only trusts headers under <prefix>/include when the compiler sits in <prefix>/bin,
# and it clears the include path variables, so BLOOD_CC points at this wrapper.
mkdir .wgpu/bin
cat > .wgpu/bin/wgpu-cc <<'EOF'
#!/bin/sh
prefix=$(cd "$(dirname "$0")/.." && pwd)
exec clang -DUI_LINUX_HAS_WGPU=1 -I"$prefix/include" -L"$prefix/lib" -Wl,-rpath,"$prefix/lib" "$@"
EOF
chmod +x .wgpu/bin/wgpu-cc
