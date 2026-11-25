"""Extend a COPY of the historical Qt manager with candidate project switching.

Never patch an active manager or its persisted profile/manifest. Candidate
refuses non-fixture mode. Shared status/open/park socket reused, with SWITCH only
in disposable fixture; there is deliberately NO send endpoint.
"""
from pathlib import Path
SOURCE=Path('/home/olliver/.local/share/baton-peer-mcp-20261116/microbrowser_ui.py')
TARGET=Path(__file__).with_name('microbrowser_project_candidate.py')
s=SOURCE.read_text()
def patch(old,new):
 global s
 if s.count(old)!=1:raise AssertionError(f'expected one anchor, got {s.count(old)}: {old[:70]}')
 s=s.replace(old,new)
patch('from urllib.parse import quote','from urllib.parse import quote\nfrom project_lane_model import ProjectLanes, valid_target, ProfileOwner')
patch('    app=QApplication([sys.argv[0]])', """    owner=ProfileOwner(owner_lock or control_socket.with_suffix('.profile-owner.lock'))
    owner.__enter__()
    app=QApplication([sys.argv[0]])""")
patch('        if tmp:tmp.cleanup()', """        if tmp:tmp.cleanup()
        owner.__exit__(None,None,None)""")
patch('def run(registry, *, test=False, seconds=0, control_socket=SOCK, test_socket=False):',
      'def run(registry, *, test=False, seconds=0, control_socket=SOCK, test_socket=False, owner_lock=None):')
patch("    args=p.parse_args()", """    p.add_argument('--owner-lock',type=Path,default=None,help='shared exclusive candidate-profile lock')
    args=p.parse_args()""")
patch('control_socket=args.test_socket or SOCK,test_socket=bool(args.test_socket))',
      'control_socket=args.test_socket or SOCK,test_socket=bool(args.test_socket),owner_lock=args.owner_lock)')
patch('            return super().acceptNavigationRequest(url,nav_type,is_main)', """            if test and is_main and not url.toString().startswith('data:text/html,'):
                print('FIXTURE_REMOTE_NAVIGATION_BLOCKED',flush=True)
                return False
            return super().acceptNavigationRequest(url,nav_type,is_main)""")
patch("    if os.geteuid() == 0:","    if not test:raise SystemExit('project candidate is fixture-only; authenticated profile forbidden')\n    if os.geteuid() == 0:")
patch("    class MicroWindow(QMainWindow):", """    known=load_registry(registry)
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
    class MicroWindow(QMainWindow):""")
patch('            self.lane=lane\n            self.status',"""            self.lane=lane
            self.resource_slot=ids[lane['id']]
            self.generation=lanes.activate(self.resource_slot,lane['scope'],lane['chat_id'],lane['url'],allow_free=self.resource_slot.startswith('free-'))
            self.status""")
patch("                self.status='test_ready' if ok else 'load_failed'", """                if ok:
                    ticket=lanes.begin_observation(self.resource_slot)
                    lanes.inspect(self.resource_slot,self.lane['url'],self.lane['scope'],
                        self.lane['chat_id'],composer_count=1,composer_empty=True,
                        model_busy=False,reserved=False,source_title_ok=True,ticket=ticket)
                self.status='test_ready' if ok else 'load_failed'""")
patch("""            if test:
                self.status='parked'
                windows.pop(self.lane['id'],None)
                old_page=self.view.page()
                self.view.setPage(QWebEnginePage(profile,self.view))
                old_page.deleteLater()
                self.deleteLater()
                if respond: respond({'ok':True,'state':'parked_fixture'})
                return""","""            if test:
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
                return""")
patch('    known=load_registry(registry)\n    # The four proven transport lanes stay warm.', '    # Already loaded validated fixture registry above.\n    # The four proven transport lanes stay warm.')
patch("    warm={'brain-02','teacher-lysning','nursery-meeting','preschool-mellom'}", "    warm=set(known) if test else set()")
patch("""                            elif op=='sync' and set(cmd)=={'op'}:""", """                            elif op=='switch' and test and set(cmd)=={'op','lane','scope','chat_id','title'}:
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
                            elif op=='sync' and set(cmd)=={'op'}:""")
patch("""                                answer={'ok':True,'known':len(known),'loaded':list(windows),
                                        'lanes':[{ 'id':lid, 'chat_id':r['chat_id'],
                                           'state':windows[lid].status if lid in windows else 'parked'}
                                           for lid,r in known.items()]}""", """                                    answer={'ok':True,'known':len(known),'loaded':list(windows),
                                        'send_capability':False,'profile':'disposable',
                                        'lanes':[{ 'id':lid, 'chat_id':r['chat_id'],'scope':r['scope'],
                                            'generation':lanes.slots[ids[lid]].generation,
                                            'state':windows[lid].status if lid in windows else 'parked'}
                                           for lid,r in known.items()]}""")
TARGET.write_text(s)
print('CANDIDATE_BUILT',TARGET)
