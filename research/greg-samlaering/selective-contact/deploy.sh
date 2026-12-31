#!/bin/bash
# Install or deactivate only the native worker's transfer. Never overwrite its learned field.
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"
R="$HOME/Dokumenter/Greg-forskning"; Q="$HOME/claude/hel-greg/omen-os-v0"; P="$HOME/.local/share/greg-programrom/code"
F="$HOME/.local/share/greg-programrom/operative-desktop.json"; S="$Q/src/native_worker.py"; U=greg-omen-native-contact.service
M="${1:-install}"
case "$M" in install|rollback) ;; *) exit 2;; esac
exec 9>"$R/SKRIVER.reservation.lock"; flock -n 9
systemctl --user is-active --quiet "$U"
test "$(systemctl --user is-active greg-programrom-contact.service || true)" != active
if [ "$M" = install ]; then
 cmp "$S" "$H/src/native_worker.original.py"
 cmp "$P/contact.py" "$H/src/legacy-contact.original.py"
 test ! -e "$P/native_transfer.py"
 target="$H/src/native_worker.py"
else
 cmp "$S" "$H/src/native_worker.py"
 cmp "$P/native_transfer.py" "$H/src/native_transfer.py"
 cmp "$P/contact.py" "$H/src/legacy-contact.py"
 target="$H/src/native_worker.rollback.py"
fi
python3 - "$R/SKRIVER.md" "$M" "$H" <<'PY'
from pathlib import Path
import sys,datetime
p=Path(sys.argv[1]);a,b=p.read_text().split('## Nå\n',1);active,tail=b.split('## Historikk',1)
assert active.strip().startswith('(ingen)'),active
t=datetime.datetime.now().astimezone().isoformat()
q=p.with_suffix('.next-native-transfer')
q.write_text(a+'## Nå\n\nChatGPT — 709 selektiv kontakt '+sys.argv[2]+' '+t+'; '+sys.argv[3]+'/deploy.sh rollback\n\n## Historikk'+tail);q.replace(p)
PY
release(){
python3 - "$R/SKRIVER.md" "$1" "$H" <<'PY'
from pathlib import Path
import sys,datetime
p=Path(sys.argv[1]);a,b=p.read_text().split('## Nå\n',1);active,tail=b.split('## Historikk',1)
assert active.strip().startswith('ChatGPT — 709 selektiv kontakt'),active
t=datetime.datetime.now().astimezone().isoformat()
q=p.with_suffix('.next-native-transfer');q.write_text(a+'## Nå\n\n(ingen) — 709 selektiv kontakt '+sys.argv[2]+'.\n\n## Historikk\n\n- '+t+' ChatGPT: '+sys.argv[2]+'; '+sys.argv[3]+'/deploy.sh rollback.\n'+tail);q.replace(p)
PY
}
stop_capture(){
systemctl --user stop "$U"
test "$(systemctl --user is-active "$U" || true)" = inactive
python3 - "$Q/state/native-worker-status.json" "$F" "$1" <<'PY'
from pathlib import Path
import hashlib,json,sys
s,v=(json.loads(Path(p).read_text()) for p in sys.argv[1:3])
assert s['active'] is False and s['seq']==v['seq'] and v['worker']==709 and v['version']==2
out={'seq':v['seq'],'session':s['session'],'status':s,'rows':len(v['native_geometry']),
'fixed':{k:hashlib.sha256(json.dumps(v[k],sort_keys=True).encode()).hexdigest() for k in ('rask','meta','native_meta')}}
Path(sys.argv[3]).write_text(json.dumps(out,indent=2));print('verified stop',s['seq'],out['rows'],flush=True)
PY
}
switch(){ install -m 600 "$1" "$2.next-selective"; mv "$2.next-selective" "$2"; cmp "$1" "$2"; }
ready(){
 systemctl --user start "$U"
 # Readiness is a new active session, not service ActiveState alone.
 python3 - "$Q/state/native-worker-status.json" "$F" "$1" "$2" <<'PY'
from pathlib import Path
import hashlib,json,sys,time
p,f,old=map(Path,sys.argv[1:4]);before=json.loads(old.read_text());candidate=sys.argv[4]=='yes'
deadline=time.monotonic()+35
while time.monotonic()<deadline:
 try:
  s=json.loads(p.read_text());v=json.loads(f.read_text())
  assert s['active'] and s['session']!=before['session'] and s['seq']>=before['seq'] and v['seq']>=before['seq']
  assert len(v['native_geometry'])>=before['rows']
  assert all(hashlib.sha256(json.dumps(v[k],sort_keys=True).encode()).hexdigest()==h for k,h in before['fixed'].items())
  assert sorted(v['native_order'])==['create','drain','remove','write']
  if candidate:assert 'transfer_relations' in s and 'native_transfer' in v
  else:assert 'transfer_relations' not in s
  print('verified ready',s['seq'],s.get('transfer_relations'),s['counts'],flush=True)
  break
 except (OSError,ValueError,KeyError,AssertionError):time.sleep(.2)
else:raise SystemExit('readiness witness not established')
PY
 systemctl --user is-active --quiet "$U"
}
mkdir -m 700 "$H/install-$M"
stop_capture "$H/install-$M/stop.json"
cp -p "$F" "$H/install-$M/pre-transition.json"
if [ "$M" = install ]; then
 switch "$H/src/native_transfer.py" "$P/native_transfer.py"
 switch "$H/src/legacy-contact.py" "$P/contact.py"
fi
switch "$target" "$S"
if [ "$M" = install ]; then flag=yes; else flag=no; fi
if ready "$H/install-$M/stop.json" "$flag"; then
 systemctl --user is-active --quiet omen-os-shadow-v0.service greg-omen-kontakt.service
 echo "$(date --iso-8601=seconds) ChatGPT: 709 selektiv kontakt $M kontrollert. Hovedkjerne fortsatt i drift. MOTPROEVE.md, result.json, contradiction.json i $H. Ny læring av kontaktens gyldighet, beholdt eldre felt." >> "$R/LOGG.md"
 release "$M verifisert"
 exit 0
fi
# Only restore code after stopping the new worker and validating its own final state.
# No prior checkpoint is automatically substituted for a current learned state.
echo "Readiness failed; attempting clean stop before compatibility rollback" >&2
stop_capture "$H/install-$M/failed-stop.json"
switch "$H/src/native_worker.rollback.py" "$S"
ready "$H/install-$M/failed-stop.json" no
release 'tilbakeført etter oppstartsfeil; lært tilstand beholdt'
exit 1
