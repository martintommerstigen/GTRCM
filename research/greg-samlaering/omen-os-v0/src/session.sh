#!/bin/bash
set -eu
BASE="$(cd -- "$(dirname -- "$0")/.." && pwd -P)"
umask 077
profile="$BASE/build/session"
mkdir -p "$profile"/{config,data,cache}
export XDG_CONFIG_HOME="$profile/config" XDG_DATA_HOME="$profile/data" XDG_CACHE_HOME="$profile/cache"
export QT_QPA_PLATFORM=wayland LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=2 MESA_GLTHREAD=false
parent="$(printenv WAYLAND_DISPLAY || echo wayland-0)"
socket="wayland-omen-v0"
test -n "$XDG_RUNTIME_DIR"
test ! -e "$XDG_RUNTIME_DIR/$socket" || { echo "OmenOS session already exists"; exit 1; }
exec dbus-run-session -- kwin_wayland --wayland-display "$parent" --socket "$socket" \
  --width 1140 --height 780 --no-global-shortcuts --no-kactivities --no-lockscreen \
  --exit-with-session "$BASE/src/desk-session.sh"

