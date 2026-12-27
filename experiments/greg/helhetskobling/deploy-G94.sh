#!/usr/bin/env bash
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"
P="$HOME/claude/hel-greg/ytre/oeyeblikk"
R="$HOME/Dokumenter/Greg-forskning"
# Validated actual GPU sandbox (two starts, off fallback).
test -f "$D/integration3/PASS"
cmp -s "$P/greg_oeyeblikk.py" "$D/G88-original.py"
systemctl --user is-active greg-oeyeblikk.service
test ! -e "$P/g94"
test ! -e "$P/body_host.py"
test ! -e "$P/g94_organ.py"
flock "$R/SKRIVER.reservation.lock" python3 "$D/reserve.py" take
printf '%s G94 reserve; deploy after GPU sandbox with real read-only sources.\n' "$(date -Is)" >> "$R/LOGG.md"
# Copy modules without touching other processes.
install -d "$P/.g94-stage"
for f in shadow6.py revisit.py history_choice.py motion_model.py world_receipts.py; do install -m 0644 "$D/g94/$f" "$P/.g94-stage/$f"; done
mv -T "$P/.g94-stage" "$P/g94"
for f in g94_organ.py body_host.py; do
 install -m 0644 "$D/$f" "$P/.$f.tmp"
 mv -T "$P/.$f.tmp" "$P/$f"
done
systemctl --user show greg-omen-kontakt.service -p MainPID --value > "$D/core-before.txt"
systemctl --user show greg-oeyeblikk.service -p MainPID --value > "$D/field-before.txt"
install -m 0644 "$D/greg_oeyeblikk_g94.py" "$P/.greg_oeyeblikk.g94.tmp"
mv -T "$P/.greg_oeyeblikk.g94.tmp" "$P/greg_oeyeblikk.py"
if ! systemctl --user restart greg-oeyeblikk.service; then
 "$D/rollback-G94.sh"
 exit 1
fi
systemctl --user is-active greg-oeyeblikk.service
systemctl --user show greg-oeyeblikk.service -p MainPID --value > "$D/field-after.txt"
systemctl --user show greg-omen-kontakt.service -p MainPID --value > "$D/core-after.txt"
cmp "$D/core-before.txt" "$D/core-after.txt"
echo 'G94 field restarted; same core. Verify receipts and continuity before releasing reservation.'
