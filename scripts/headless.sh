#!/bin/sh
# Runs one shell command inside a throwaway headless sway, so its windows and pointer never touch the real session.
# usage: scripts/headless.sh '<command>'   SCALE=1.6667 RES=2880x1800 match a scaled display
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$root/build"
rm -f "$root/build/headless.status"
cat > "$root/build/sway.conf" <<CONF
output HEADLESS-1 resolution ${RES:-1280x720} position 0 0 scale ${SCALE:-1}
default_border none
focus_follows_mouse no
for_window [title=".*"] floating enable, move position 100 100
xwayland disable
exec sh -c 'cd "$root" && eval "\$HEADLESS_CMD"; echo \$? > build/headless.status; swaymsg exit'
CONF
HEADLESS_CMD=$1 env -u WAYLAND_DISPLAY -u DISPLAY -u SWAYSOCK -u HYPRLAND_INSTANCE_SIGNATURE \
  WLR_BACKENDS=headless WLR_LIBINPUT_NO_DEVICES=1 timeout "${TIMEOUT:-120}" sway -c "$root/build/sway.conf" > "$root/build/sway.log" 2>&1 || true
exit "$(cat "$root/build/headless.status" 2>/dev/null || echo 124)"
