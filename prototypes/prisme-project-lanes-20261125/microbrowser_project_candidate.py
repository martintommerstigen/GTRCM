#!/usr/bin/env python3
"""Baton pinned microbrowsers: one existing ChatGPT conversation per page.

Manual, local-only control socket. No automatic waking or messaging.
Only one Qt WebEngine process may own Baton persistent profile at a time.
"""
from __future__ import annotations
import argparse, json, os, re, sys, tempfile
from pathlib import Path
from urllib.parse import quote
from project_lane_model import ProjectLanes, valid_target, ProfileOwner

HERE = Path(__file__).resolve().parent
ROOT = Path('/home/olliver/.local/share/baton/chatgpt-profile')
SOCK = HERE / 'state' / 'microbrowser.sock'
UUID = re.compile(r'^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$')
LANE = re.compile(r'^(brain|teacher|nursery|preschool)-[a-z0-9-]{2,35}$')
SCOPE = re.compile(r'^g-p-[a-z0-9-]{20,120}$')

def load_registry(path):
    payload = json.loads(Path(path).read_text())
    records = payload.get('lanes')
    if not isinstance(records, list) or not 1 <= len(records) <= 64:
        raise ValueError('registry must contain 1..64 lanes')
    ids, chats, urls = set(), set(), set()
    out = {}
    for r in records:
        if not isinstance(r, dict) or set(r) != {'id','scope','chat_id','title'}:
            raise ValueError('unexpected registry fields')
        lid, cid, scope, title = (r[x] for x in ('id','chat_id','scope','title'))
        if not all(isinstance(x,str) for x in (lid,cid,scope,title)):
            raise ValueError('lane fields must be strings')
        if not LANE.fullmatch(lid) or not UUID.fullmatch(cid) or not SCOPE.fullmatch(scope):
            raise ValueError('bad lane/project/chat ID')
        if not title.strip() or len(title) > 140:
            raise ValueError('bad title')
        url = f'https://chatgpt.com/g/{scope}/c/{cid}'
        if lid in ids or cid in chats or url in urls:
            raise ValueError('duplicate lane, conversation or URL')
        ids.add(lid); chats.add(cid); urls.add(url)
        out[lid] = dict(r, url=url)
    return out

def idle_probe_js(expected_url, cid):
    return """(()=>{
      const TARGET=%s,CID=%s;
      const vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>0&&r.height>0&&s.display!=='none'&&s.visibility!=='hidden'};
      const ids=[...new Set([...document.querySelectorAll('[data-chatgpt-selection-conversation-id]')].map(x=>x.getAttribute('data-chatgpt-selection-conversation-id')).filter(Boolean))];
      const edits=[...document.querySelectorAll('[contenteditable=true][data-composer-markdown]')].filter(vis);
      const busy=[...document.querySelectorAll('button')].some(b=>b.getAttribute('data-testid')==='stop-button'||['Stop','Stopp','Stop generating'].includes(b.getAttribute('aria-label')));
      const messages=[...document.querySelectorAll('[data-chatgpt-search-unit-key]')].filter(e=>/:(user|assistant)$/.test(e.getAttribute('data-chatgpt-search-unit-key')||'')&&e.innerText.trim());
      const last=messages.at(-1);
      const assistant=!!last&&/(:assistant)$/.test(last.getAttribute('data-chatgpt-search-unit-key')||'');
      const safe=location.href===TARGET&&ids.length===1&&ids[0]===CID&&!busy&&
        edits.length===1&&!edits[0].innerText.trim()&&assistant&&
        !document.querySelector('[data-testid="error-message"]');
      return {safe,url:location.href,identity:ids.length===1?ids[0]:'ambiguous',
              busy,composerCount:edits.length,draft:edits.length===1?!!edits[0].innerText.trim():true,
              assistant};
    })()""" % (json.dumps(expected_url),json.dumps(cid))

def run(registry, *, test=False, seconds=0, control_socket=SOCK, test_socket=False, owner_lock=None):
    if not test:raise SystemExit('project candidate is fixture-only; authenticated profile forbidden')
    if os.geteuid() == 0:
        raise SystemExit('refuse root')
    if seconds and not test:
        raise SystemExit('--seconds is test-only; no runtime autoshutdown')
    from PySide6.QtCore import Qt,QUrl,QTimer
    from PySide6.QtNetwork import QLocalServer
    from PySide6.QtWidgets import (QApplication,QMainWindow,QWidget,QVBoxLayout,
         QLabel,QPushButton,QHBoxLayout)
    from PySide6.QtWebEngineWidgets import QWebEngineView
    from PySide6.QtWebEngineCore import QWebEnginePage,QWebEngineProfile

    owner=ProfileOwner(owner_lock or control_socket.with_suffix('.profile-owner.lock'))
    owner.__enter__()
    app=QApplication([sys.argv[0]])
    tmp=tempfile.TemporaryDirectory(prefix='baton-micro-test-') if test else None
    storage=Path(tmp.name) if test else ROOT
    if not test and not storage.is_dir():
        raise SystemExit('persistent profile absent')
    if not test and (storage/'SingletonLock').exists():
        raise SystemExit('profile lock exists: another browser owns profile')
    profile=QWebEngineProfile('baton-micro-test' if test else 'baton-chatgpt',app)
    profile.setPersistentStoragePath(str(storage))
    profile.setCachePath(str(storage/'cache'))
    profile.setPersistentCookiesPolicy(QWebEngineProfile.PersistentCookiesPolicy.ForcePersistentCookies)

    class PinnedPage(QWebEnginePage):
        def __init__(self, target, view):
            super().__init__(profile,view)
            self.target=target
        def acceptNavigationRequest(self, url, nav_type, is_main):
            if not test and is_main and url.toString()!=self.target:
                print('PIN_BLOCKED',self.target,url.toString()[:200],flush=True)
                return False
            if test and is_main and not url.toString().startswith('data:text/html,'):
                print('FIXTURE_REMOTE_NAVIGATION_BLOCKED',flush=True)
                return False
            return super().acceptNavigationRequest(url,nav_type,is_main)

    known=load_registry(registry)
    projects=list(dict.fromkeys(r['scope'] for r in known.values() if 'free' not in r['id']))
    lanes=ProjectLanes(projects,profile='disposable-qt-project-fixture')
    ids={}
    for lid,r in known.items():
        ids[lid]=('free-'+str(sum('free' in k for k in list(ids)))) if 'free' in lid else 'project-'+str(projects.index(r['scope']))
    if len(set(ids.values()))!=len(ids):
        raise SystemExit('duplicate project slot or free slot in fixture manifest')
    if sum('free' in lid for lid in ids)!=2:
        raise SystemExit('requires exactly two free fixture lanes')
    def fixture_targets():
        # Synthetic target ids for disposable pages only, NOT real CDP evidence.
        return [{'type':'page','id':'fixture-target-'+key,'url':item['url']}
                for key,item in known.items() if key in windows]
    class MicroWindow(QMainWindow):
        def __init__(self, lane):
            super().__init__()
            self.lane=lane
            self.resource_slot=ids[lane['id']]
            self.generation=lanes.activate(self.resource_slot,lane['scope'],lane['chat_id'],lane['url'],allow_free=self.resource_slot.startswith('free-'))
            self.status='loading'
            self.probe_pending=False
            self.quarantined=False
            self.pinned_once=False
            self.setWindowTitle('Baton · '+lane['id'])
            host=QWidget(self)
            layout=QVBoxLayout(host)
            layout.setContentsMargins(3,3,3,3)
            controls=QHBoxLayout()
            head=QLabel('🔒 '+lane['id']+' · '+lane['chat_id'][:8]+'…')
            self.state=QLabel('Åpner eksisterende samtale …')
            close=QPushButton('Frigjør hvis ledig')
            close.clicked.connect(lambda:self.park())
            controls.addWidget(head)
            controls.addStretch(1)
            controls.addWidget(self.state)
            controls.addWidget(close)
            layout.addLayout(controls)
            self.view=QWebEngineView(host)
            self.view.setPage(PinnedPage(lane['url'],self.view))
            layout.addWidget(self.view)
            self.setCentralWidget(host)
            self.view.urlChanged.connect(self.on_url)
            self.view.loadFinished.connect(self.on_load)
            self.resize(675,520)

        def begin(self):
            self.show()
            if test:
                page=f'<html><head><title>BATON-MICRO-{self.lane["id"]}</title></head><body><h1>Micro {self.lane["id"]}</h1><p>Fixture only, no network</p></body></html>'
                self.view.setUrl(QUrl('data:text/html,'+quote(page)))
            else:
                self.view.setUrl(QUrl(self.lane['url']))

        def on_url(self, url):
            if test: return
            observed=url.toString()
            if observed==self.lane['url']:
                self.pinned_once=True
                if not self.quarantined:
                    self.status='loading'
                # SPA urlChanged can follow loadFinished; bounded revalidation
                # must be triggered from the pinned destination as well.
                QTimer.singleShot(900,lambda:self.verify_pin(0))
            elif observed not in ('','about:blank'):
                # A real change of conversation or project is quarantined.
                # A temporary about:blank is NOT another ChatGPT recipient.
                self.quarantined=True
                self.status='wrong_chat'
                self.state.setText('STOPP: feil samtale')
            if self.quarantined:
                self.state.setText('STOPP: krever ny kildekontroll')

        def on_load(self, ok):
            if test:
                if ok:
                    ticket=lanes.begin_observation(self.resource_slot)
                    lanes.inspect(self.resource_slot,self.lane['url'],self.lane['scope'],
                        self.lane['chat_id'],composer_count=1,composer_empty=True,
                        model_busy=False,reserved=False,source_title_ok=True,ticket=ticket)
                self.status='test_ready' if ok else 'load_failed'
                self.state.setText('LOKAL TEST' if ok else 'Test feilet')
                return
            if ok and self.view.url().toString()==self.lane['url']:
                self.verify_pin(0)
            else:
                self.status='loading' if not self.quarantined else 'blocked'
                self.state.setText('STOPP: lastfeil eller identitetsbytte')

        def verify_pin(self, attempt=0):
            # A transient SPA URL during startup must not permanently poison
            # the lane. Only real ChatGPT DOM identity can clear quarantine.
            if test or self.lane['id'] not in windows:return
            if self.view.url().toString()!=self.lane['url']:return
            expr="""(()=>{const T=%s,C=%s,N=%s;
              const ids=[...new Set([...document.querySelectorAll('[data-chatgpt-selection-conversation-id]')]
                   .map(x=>x.getAttribute('data-chatgpt-selection-conversation-id')).filter(Boolean))];
              return location.href===T&&document.title===N&&ids.length===1&&ids[0]===C;
            })()""" % (json.dumps(self.lane['url']),json.dumps(self.lane['chat_id']),json.dumps(self.lane['title']))
            def checked(ok):
                if self.lane['id'] not in windows or self.view.url().toString()!=self.lane['url']:
                    return
                if ok is True:
                    self.quarantined=False
                    self.status='loaded_unverified'
                    self.state.setText('Samtale-ID verifisert · sending krever ny kontroll')
                elif attempt<8:
                    QTimer.singleShot(1350,lambda:self.verify_pin(attempt+1))
                else:
                    self.quarantined=True
                    self.status='wrong_chat'
                    self.state.setText('STOPP: samtaleidentitet ikke verifisert')
            self.view.page().runJavaScript(expr,checked)

        def park(self, respond=None):
            if self.probe_pending:
                if respond: respond({'ok':False,'reason':'probe_pending'})
                return
            if test:
                try:
                    target_id='fixture-target-'+self.lane['id']
                    t=lanes.begin_target_observation(self.resource_slot,fixture_targets(),target_id=target_id)
                    # Synthetic, disposable Qt fixture only.
                    # Commit synchronously within the same callback/event-loop turn.
                    def inspected(_):
                        try:
                            lanes.inspect_target(t,fixture_targets(),target_id=target_id,
                                composer_count=1,composer_empty=True,
                                model_busy=False,reserved=False,source_title_ok=True)
                            lease=lanes.reserve_target_park(t,fixture_targets(),target_id=target_id,
                                                            owner='qt-manager',external_reservation=False)
                            lanes.commit_target_park(t,lease,fixture_targets(),target_id=target_id,external_reservation=False)
                            self.status='parked'
                            windows.pop(self.lane['id'],None)
                            old_page=self.view.page()
                            self.view.setPage(QWebEnginePage(profile,self.view))
                            old_page.deleteLater()
                            self.deleteLater()
                            if respond:respond({'ok':True,'state':'parked_fixture'})
                        except Exception as exc:
                            if respond:respond({'ok':False,'reason':type(exc).__name__+': '+str(exc)})
                    self.view.page().runJavaScript('document.title',inspected)
                except Exception as exc:
                    if respond:respond({'ok':False,'reason':type(exc).__name__+': '+str(exc)})
                return
            from traffic_floor import Floor
            active=[a for a in Floor(HERE/'live_floor.sqlite3').snapshot()['claims'] if a['chat']==self.lane['chat_id']]
            if active:
                if respond:respond({'ok':False,'reason':'recipient_reserved','state':active[0]['state']})
                self.state.setText('Kan ikke frigjøres: uavklart sending')
                return
            if self.quarantined:
                if respond:respond({'ok':False,'reason':'identity_quarantined'})
                return
            self.probe_pending=True
            # Qt WebEngine callbacks are not reliable for complex JS objects
            # across every renderer. Explicit JSON gives an unambiguous value.
            expression='JSON.stringify('+idle_probe_js(self.lane['url'],self.lane['chat_id'])+')'
            def parsed(result):
                try:
                    verdict=json.loads(result) if isinstance(result,str) and result else None
                except ValueError:
                    verdict=None
                self._park_checked(verdict,respond)
            self.view.page().runJavaScript(expression,parsed)

        def _park_checked(self, verdict, respond):
            self.probe_pending=False
            if self.lane['id'] not in windows:
                if respond:respond({'ok':False,'reason':'lane_closed_while_inspecting'})
                return
            if not isinstance(verdict,dict) or not verdict.get('safe'):
                self.state.setText('Kan ikke frigjøres: opptatt, utkast eller ukjent')
                if respond:respond({'ok':False,'reason':'recipient_not_idle','observation':verdict})
                return
            # Recheck reservation AFTER JS, not only before it.
            from traffic_floor import Floor
            claims=[c for c in Floor(HERE/'live_floor.sqlite3').snapshot()['claims'] if c['chat']==self.lane['chat_id']]
            if claims:
                if respond:respond({'ok':False,'reason':'recipient_reserved_after_probe'})
                return
            windows.pop(self.lane['id'],None)
            self.status='parked'
            old_page=self.view.page()
            self.view.setPage(QWebEnginePage(profile,self.view))
            old_page.deleteLater()
            self.deleteLater()
            if respond:respond({'ok':True,'state':'parked','chat':self.lane['chat_id']})

        def closeEvent(self,event):
            # Window manager close must never override safety checks.
            event.ignore()
            self.park()

    windows={}
    def open_lane(key):
        if key not in known:return {'ok':False,'reason':'unregistered_lane'}
        if key in windows:
            windows[key].raise_()
            windows[key].activateWindow()
            return {'ok':True,'state':'already_open','lane':key}
        lane=known[key]
        w=MicroWindow(lane)
        windows[key]=w
        w.begin()
        return {'ok':True,'state':'opening','lane':key,'chat_id':lane['chat_id']}

    # Already loaded validated fixture registry above.
    # The four proven transport lanes stay warm. Any newly enrolled lane is
    # genuinely cold by default and only loads on an explicit local command.
    warm=set(known) if test else set()
    for key in known:
        if key in warm:open_lane(key)

    server=None
    if not test or test_socket:
        control_socket.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
        os.chmod(control_socket.parent,0o700)
        if control_socket.exists():
            raise SystemExit('control socket already exists; refusing other owner')
        server=QLocalServer(app)
        if not server.listen(str(control_socket)):
            raise SystemExit('could not bind restricted local control socket')
        os.chmod(control_socket,0o600)
        def pending_connections():
            while server.hasPendingConnections():
                sock=server.nextPendingConnection()
                buffer=[bytearray()]
                def read(s=sock,b=buffer):
                    b[0].extend(bytes(s.readAll()))
                    if len(b[0])>4096:
                        answer={'ok':False,'reason':'request_too_large'}
                    elif b'\n' not in b[0]:return
                    else:
                        try:
                            raw=bytes(b[0]).split(b'\n',1)[0]
                            cmd=json.loads(raw.decode())
                            if not isinstance(cmd,dict):raise ValueError('not_object')
                            op=cmd.get('op')
                            if op=='status':
                                    answer={'ok':True,'known':len(known),'loaded':list(windows),
                                        'send_capability':False,'profile':'disposable',
                                        'lanes':[{ 'id':lid, 'chat_id':r['chat_id'],'scope':r['scope'],
                                            'generation':lanes.slots[ids[lid]].generation,
                                            'state':windows[lid].status if lid in windows else 'parked'}
                                           for lid,r in known.items()]}
                            elif op=='open' and set(cmd)=={'op','lane'}:
                                answer=open_lane(cmd['lane'])
                            elif op=='park' and set(cmd)=={'op','lane'}:
                                key=cmd['lane']
                                if key not in known:answer={'ok':False,'reason':'unregistered_lane'}
                                elif key not in windows:answer={'ok':True,'state':'already_parked'}
                                else:
                                    windows[key].park(lambda a:s and respond(s,a))
                                    return
                            elif op=='switch' and test and set(cmd)=={'op','lane','scope','chat_id','title'}:
                                key=cmd['lane']
                                if key not in known:
                                    answer={'ok':False,'reason':'unregistered_lane'}
                                elif key in windows:
                                    answer={'ok':False,'reason':'park_first'}
                                elif not valid_target(cmd['scope'],cmd['chat_id'],f"https://chatgpt.com/g/{cmd['scope']}/c/{cmd['chat_id']}"):
                                    answer={'ok':False,'reason':'bad_identity'}
                                elif len(cmd['title'])>140 or not cmd['title'].strip():
                                    answer={'ok':False,'reason':'bad_title'}
                                elif ids[key].startswith('project-') and lanes.slots[ids[key]].project!=cmd['scope']:
                                    answer={'ok':False,'reason':'wrong_project'}
                                else:
                                    old=known[key]
                                    known[key]=dict(old,scope=cmd['scope'],chat_id=cmd['chat_id'],title=cmd['title'],
                                        url=f"https://chatgpt.com/g/{cmd['scope']}/c/{cmd['chat_id']}")
                                    result=open_lane(key)
                                    if result['ok']:
                                        answer={'ok':True,'state':'opening_switched','lane':key,
                                                'scope':cmd['scope'],'chat_id':cmd['chat_id']}
                                    else:
                                        known[key]=old
                                        answer=result
                            elif op=='sync' and set(cmd)=={'op'}:
                                update=load_registry(registry)
                                for k,old in known.items():
                                    if k not in update or update[k]!=old:
                                        raise ValueError('existing_lane_mutated_or_removed')
                                known.update(update)
                                answer={'ok':True,'registered':list(known),'loaded':list(windows)}
                            else:
                                answer={'ok':False,'reason':'bad_or_unsupported_command'}
                        except Exception as exc:
                            answer={'ok':False,'reason':type(exc).__name__+': '+str(exc)[:150]}
                    respond(s,answer)
                sock.readyRead.connect(read)
                sock.disconnected.connect(sock.deleteLater)
        def respond(sock,reply):
            if sock.state() == sock.LocalSocketState.ConnectedState:
                sock.write((json.dumps(reply,ensure_ascii=False)+'\n').encode())
                sock.flush()
                sock.disconnectFromServer()
        server.newConnection.connect(pending_connections)
    if seconds:
        QTimer.singleShot(seconds*1000,app.quit)
    print(json.dumps({'status':'microbrowser_started','lanes':list(windows),
           'profile':'disposable' if test else 'authenticated_existing',
           'socket':None if test and not test_socket else str(control_socket),
           'communication':'one-shot Baton transport only, no background sends'},ensure_ascii=False),flush=True)
    try:return app.exec()
    finally:
        if server:
            server.close()
            try:control_socket.unlink(missing_ok=True)
            except OSError:pass
        if tmp:tmp.cleanup()
        owner.__exit__(None,None,None)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--manifest',type=Path,default=HERE/'lane_manifest.json')
    p.add_argument('--test',action='store_true')
    p.add_argument('--seconds',type=int,default=0)
    p.add_argument('--test-socket',type=Path,default=None,help='test mode only, isolated socket path')
    p.add_argument('--owner-lock',type=Path,default=None,help='shared exclusive candidate-profile lock')
    args=p.parse_args()
    if args.test_socket and not args.test:raise SystemExit('--test-socket requires --test')
    return run(args.manifest,test=args.test,seconds=args.seconds,
               control_socket=args.test_socket or SOCK,test_socket=bool(args.test_socket),owner_lock=args.owner_lock)
if __name__=='__main__':
    raise SystemExit(main())
