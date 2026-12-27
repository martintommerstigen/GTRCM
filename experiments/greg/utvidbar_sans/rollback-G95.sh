#!/usr/bin/env bash
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"
P="$HOME/claude/hel-greg/ytre/oeyeblikk"
R="$HOME/Dokumenter/Greg-forskning"
python3 - "$R/SKRIVER.md" <<'PY'
import sys,pathlib
s=pathlib.Path(sys.argv[1]).read_text().split('## Nå\n',1)[1].split('## Historikk',1)[0].strip()
assert s.startswith('A (ChatGPT GTRCM gjennomgang)') and 'G95' in s
PY
cmp -s "$P/greg_oeyeblikk.py" "$D/greg_oeyeblikk_g95.py" || { echo 'Not exact installed G95; stop' >&2;exit 1; }
install -m 0644 "$D/greg_oeyeblikk_g95-off.py" "$P/.greg_oeyeblikk.g95off.tmp"
mv -T "$P/.greg_oeyeblikk.g95off.tmp" "$P/greg_oeyeblikk.py"
systemctl --user restart greg-oeyeblikk.service
systemctl --user is-active greg-oeyeblikk.service
printf '%s G95 disabled; retained runtime state by G89.\n' "$(date -Is)" >> "$R/LOGG.md"
