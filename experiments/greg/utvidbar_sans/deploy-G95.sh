#!/usr/bin/env bash
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"
P="$HOME/claude/hel-greg/ytre/oeyeblikk"
R="$HOME/Dokumenter/Greg-forskning"
test -f "$D/integration/PASS"
cmp -s "$P/greg_oeyeblikk.py" "$D/G94-original.py"
cmp -s "$P/g94_organ.py" "$D/g94_organ.py"
systemctl --user is-active greg-oeyeblikk.service
test ! -e "$P/g95_organ.py";test ! -e "$P/g95_sources.py"
flock "$R/SKRIVER.reservation.lock" python3 "$D/reserve95.py" take
printf '%s G95 reserve; migration and paired actual source GPU sandbox green.\n' "$(date -Is)" >> "$R/LOGG.md"
for f in g95_organ.py g95_sources.py; do
 install -m 0644 "$D/$f" "$P/.$f.tmp"
 mv -T "$P/.$f.tmp" "$P/$f"
done
systemctl --user show greg-omen-kontakt.service -p MainPID --value > "$D/core-before.txt"
systemctl --user show greg-oeyeblikk.service -p MainPID --value > "$D/field-before.txt"
install -m 0644 "$D/greg_oeyeblikk_g95.py" "$P/.greg_oeyeblikk.g95.tmp"
mv -T "$P/.greg_oeyeblikk.g95.tmp" "$P/greg_oeyeblikk.py"
if ! systemctl --user restart greg-oeyeblikk.service; then
 "$D/rollback-G95.sh"
 exit 1
fi
systemctl --user is-active greg-oeyeblikk.service
systemctl --user show greg-oeyeblikk.service -p MainPID --value > "$D/field-after.txt"
systemctl --user show greg-omen-kontakt.service -p MainPID --value > "$D/core-after.txt"
cmp "$D/core-before.txt" "$D/core-after.txt"
echo 'G95 active, same core; verify migrated live state and first save.'
