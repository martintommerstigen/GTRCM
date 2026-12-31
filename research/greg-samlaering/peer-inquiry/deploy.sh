#!/bin/bash
# Only replace the bounded native route. Persist both local dispositions.
set -Eeuo pipefail
H="$(cd "$(dirname "$0")" && pwd)"
R="$HOME/Dokumenter/Greg-forskning"; Q="$HOME/claude/hel-greg/omen-os-v0"; P="$HOME/.local/share/greg-programrom/code"
F="$HOME/.local/share/greg-programrom/operative-desktop.json"; S="$Q/src/native_worker.py"; U=greg-omen-native-contact.service
M="${1:-install}"; case "$M" in install|rollback) ;; *) exit 2;; esac
exec 9>"$R/SKRIVER.reservation.lock"; flock -n 9
systemctl --user is-active --quiet "$U" greg-omen-kontakt.service omen-os-shadow-v0.service
test "$(systemctl --user is-active greg-programrom-contact.service || true)" != active
if [ "$M" = install ]; then
 cmp "$S" "$H/native_worker.original.py"
 test ! -e "$P/native_peers.py"
 test ! -e "$Q/state/native-peer-710.json"
 target="$H/native_worker.py"
else
 cmp "$S" "$H/native_worker.py"; cmp "$P/native_peers.py" "$H/native_peers.py"
 target="$H/native_worker.original.py"
fi
W="$H/transition-$(date +%s)-$M"; mkdir -m 700 "$W"
core="$(systemctl --user show greg-omen-kontakt.service -p MainPID --value)"
organ="$(systemctl --user show greg-oeyeblikk.service -p MainPID --value)"
python3 - "$R/SKRIVER.md" "$M" "$H" <<'PY'
from pathlib import Path
import sys,datetime
p=Path(sys.argv[1]);a,b=p.read_text().split('## Nå\n',1);active,tail=b.split('## Historikk',1)
assert active.strip().startswith('(ingen)'),active
t=datetime.datetime.now().astimezone().isoformat()
q=p.with_suffix('.next-peer-inquiry');q.write_text(a+'## Nå\n\nChatGPT — 709/710 gjensidig undersøkelse '+sys.argv[2]+' '+t+'; '+sys.argv[3]+'/deploy.sh rollback\n\n## Historikk'+tail);q.replace(p)
PY
release(){
 python3 - "$R/SKRIVER.md" "$1" "$H" <<'PY'
from pathlib import Path
import sys,datetime
p=Path(sys.argv[1]);a,b=p.read_text().split('## Nå\n',1);active,tail=b.split('## Historikk',1)
assert active.strip().startswith('ChatGPT — 709/710 gjensidig undersøkelse'),active
t=datetime.datetime.now().astimezone().isoformat()
q=p.with_suffix('.next-peer-inquiry');q.write_text(a+'## Nå\n\n(ingen) — 709/710 '+sys.argv[2]+'.\n\n## Historikk\n\n- '+t+' ChatGPT: '+sys.argv[2]+'; '+sys.argv[3]+'/deploy.sh rollback.\n'+tail);q.replace(p)
PY
}
capture(){
 systemctl --user stop "$U"
 test "$(systemctl --user is-active "$U" || true)" = inactive
 python3 - "$Q/state/native-worker-status.json" "$F" "$Q/state/native-peer-710.json" "$1" <<'PY'
from pathlib import Path
import json,sys,hashlib
s,v=(json.loads(Path(p).read_text()) for p in sys.argv[1:3]); assert s['active'] is False and s['seq']==v['seq']
p=Path(sys.argv[3]);peer=json.loads(p.read_text()) if p.exists() else None
if s.get('native_peer'):
 assert peer and peer['seq']==s['native_peer']['seq'] and peer['seq709']==v['seq']
out={'seq':v['seq'],'session':s['session'],'rows':len(v['native_geometry']),'status':s,
 'fixed':{k:hashlib.sha256(json.dumps(v[k],sort_keys=True).encode()).hexdigest() for k in ('rask','meta','native_meta')},
 'peer_seq':peer['seq'] if peer else None}
Path(sys.argv[4]).write_text(json.dumps(out,indent=2));print('stopped',v['seq'],out['peer_seq'],flush=True)
PY
}
switch(){ install -m 600 "$1" "$2.next-peer"; mv "$2.next-peer" "$2"; cmp "$1" "$2"; }
ready(){
 systemctl --user start "$U"
 python3 - "$Q/state/native-worker-status.json" "$F" "$Q/state/native-peer-710.json" "$1" "$2" <<'PY'
from pathlib import Path
import json,sys,time,hashlib
s,f,p,old=map(Path,sys.argv[1:5]);prior=json.loads(old.read_text());want=sys.argv[5]=='install'
deadline=time.monotonic()+45
while time.monotonic()<deadline:
 try:
  z=json.loads(s.read_text());v=json.loads(f.read_text())
  assert z['active'] and z['session']!=prior['session'] and z['seq']>=prior['seq'] and v['seq']>=prior['seq']
  assert len(v['native_geometry'])>=prior['rows']
  assert all(hashlib.sha256(json.dumps(v[k],sort_keys=True).encode()).hexdigest()==h for k,h in prior['fixed'].items())
  assert 'native_transfer' in v
  if want:
   q=json.loads(p.read_text());x=z['native_peer'];assert x['worker']==710 and x['seq']>=q['seq'] and q['seq709']>=prior['seq']
  else:assert 'native_peer' not in z
  print('verified new session',z['seq'],z.get('native_peer',{}).get('seq'),flush=True);break
 except (OSError,ValueError,KeyError,AssertionError):time.sleep(.2)
else:raise SystemExit('readiness failed')
PY
 systemctl --user is-active --quiet "$U"
}
capture "$W/stop.json"
cp -p "$F" "$W/pre-transition.json"
if [ -e "$Q/state/native-peer-710.json" ]; then cp -p "$Q/state/native-peer-710.json" "$W/pre-peer.json"; fi
if [ "$M" = install ]; then switch "$H/native_peers.py" "$P/native_peers.py"; fi
switch "$target" "$S"
if ready "$W/stop.json" "$M"; then
 test "$core" = "$(systemctl --user show greg-omen-kontakt.service -p MainPID --value)"
 test "$organ" = "$(systemctl --user show greg-oeyeblikk.service -p MainPID --value)"
 echo "$(date --iso-8601=seconds) ChatGPT: 709/710 gjensidig undersøkelse $M kontrollert. Felles fysisk kontakt, hver sin lokale relasjon; MOTPROEVE.md, result.log, integration.log i $H. Hovedkjerne og øyeblikk urørt." >> "$R/LOGG.md"
 release "$M verifisert"; exit 0
fi
echo 'Readiness not established; attempt clean rollback only from verified current checkpoint.' >&2
# Keep reservation on any unverified state. Never overwrite current field
# with the pre-transition copy automatically.
capture "$W/failed-stop.json"
switch "$H/native_worker.original.py" "$S"
ready "$W/failed-stop.json" rollback
release 'tilbakeført etter oppstartsfeil; lokale tilstander beholdt'
exit 1
