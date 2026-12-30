#!/bin/bash
set -eu
BASE="$(cd -- "$(dirname -- "$0")/.." && pwd -P)"
export QT_QPA_PLATFORM=wayland
exec /usr/bin/python3 -sB "$BASE/src/desk.py" --base "$BASE"

