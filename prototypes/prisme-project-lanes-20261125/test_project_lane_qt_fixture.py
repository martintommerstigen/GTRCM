"""Five Qt WebEngine pages: three project slots, two free; disposable profile only."""
import asyncio,json,os,subprocess,tempfile,time,urllib.request
from pathlib import Path
import websockets
from microbrowser_ctl import request
from project_lane_model import ProjectLanes
# Imported separately to avoid using real browser/profile in this test.
SOURCE=Path('/home/olliver/.local/share/baton-peer-mcp-20261116')
ROOT=Path(__file__).resolve().parent
PORT=9336
PROJECTS=[
 ('brain-pinned','g-p-6af9d26ee88081918759733a915d1000-hjernen','6afeb360-fd50-83ed-9d4d-14ec68ab93ce'),
 ('teacher-pinned','g-p-6af6fdcc8fbc8191843dc7316107af42-forste-laerergenerasjon','6af72083-9524-83ed-b041-955ef2f0c4b0'),
 ('preschool-pinned','g-p-6af888c713848191bce46a744880e6dd-forskolen','6af87bcf-ff14-83eb-b192-d938c1ce62ee'),
 ('brain-freea','g-p-6af9d26ee88081918759733a915d1000-hjernen','6af9e2b6-3b60-83ed-8ade-40721aff18b9'),
 ('teacher-freeb','g-p-6af6fdcc8fbc8191843dc7316107af42-forste-laerergenerasjon','6af6ff4d-fd00-83ed-b67f-5b6119807b40'),
]
def pages():
 try:
  with urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/list',timeout=.6) as r:return [p for p in json.load(r) if p.get('type')=='page' and p.get('title','').startswith('BATON-MICRO-')]
 except Exception:return []
async def ask(p,script):
 async with websockets.connect(p['webSocketDebuggerUrl'],open_timeout=4) as ws:
  await ws.send(json.dumps({'id':1,'method':'Runtime.evaluate','params':{'expression':script,'returnByValue':True}}))
  while True:
   msg=json.loads(await asyncio.wait_for(ws.recv(),timeout=5))
   if msg.get('id')==1:return msg['result']['result']['value']
def main():
 with tempfile.TemporaryDirectory(prefix='rolf-project-lanes-') as tmp:
  tmp=Path(tmp)
  # Build from the ORIGINAL Qt manager, then test disposable candidate.
  import build_project_candidate
  candidate=ROOT/'microbrowser_project_candidate.py'
  manifest=tmp/'manifest.json'; manifest.write_text(json.dumps({'lanes':[{'id':name,'scope':project,'chat_id':chat,'title':name} for name,project,chat in PROJECTS]}))
  socket_path=tmp/'micro.sock'
  owner_lock=tmp/'shared-profile.owner.lock'
  if pages():raise RuntimeError('test port busy; refuse live interference')
  env=os.environ.copy();env.update(QTWEBENGINE_REMOTE_DEBUGGING=str(PORT),QTWEBENGINE_CHROMIUM_FLAGS='--no-sandbox',DISPLAY=':0',WAYLAND_DISPLAY='wayland-0',XDG_RUNTIME_DIR='/run/user/1000')
  logfile=(tmp/'fixture.log').open('w')
  p=subprocess.Popen(['/home/olliver/.local/share/baton/qt-venv/bin/python',str(candidate),'--manifest',str(manifest),'--test','--seconds','26','--test-socket',str(socket_path),'--owner-lock',str(owner_lock)],cwd=tmp,env=env,stdout=logfile,stderr=subprocess.STDOUT)
  try:
   for i in range(120):
    if p.poll() is not None:raise RuntimeError('fixture exited early: '+(tmp/'fixture.log').read_text()[-2000:])
    found=pages()
    if len(found)==5 and socket_path.exists():break
    time.sleep(.1)
   assert len(found)==5,(len(found),(tmp/'fixture.log').read_text()[-1500:])
   names=asyncio.run(asyncio.gather(*(ask(x,'document.title') for x in found))) if False else None
   async def check():
    before=await asyncio.gather(*(ask(x,'document.title') for x in found))
    assert len(set(before))==5,before
    first=await ask(found[0],"document.title='PROJECT-LANE-ONLY-ONE';document.title")
    assert first=='PROJECT-LANE-ONLY-ONE'
    after=await asyncio.gather(*(ask(x,'document.title') for x in found))
    assert after[0]=='PROJECT-LANE-ONLY-ONE' and after[1:]==before[1:]
    print('FIVE_DISTINCT_DISPOSABLE_QT_TARGETS PASS')
    print('INDEPENDENT_DOM_MUTATION PASS')
    assert all(x['url'].startswith('data:text/html,') for x in found)
    print('NO_CHATGPT_NAVIGATION PASS')
   asyncio.run(check())
   status=request('status',socket_path=socket_path)
   assert status['ok'] and len(status['loaded'])==5 and status['known']==5,status
   assert request('send','brain-pinned',socket_path=socket_path)=={'ok':False,'reason':'bad_or_unsupported_command'}
   print('SOCKET_STATUS_AND_NO_SEND PASS')
   # A second Qt owner has a different socket and CDP port, but the same
   # disposable profile ownership lock. It must be refused before opening UI.
   competitor_env=env.copy();competitor_env['QTWEBENGINE_REMOTE_DEBUGGING']='9337'
   c=subprocess.run(['/home/olliver/.local/share/baton/qt-venv/bin/python',str(candidate),
       '--manifest',str(manifest),'--test','--seconds','3',
       '--test-socket',str(tmp/'other.sock'),'--owner-lock',str(owner_lock)],
       env=competitor_env,cwd=tmp,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=8)
   assert c.returncode!=0 and ('BlockingIOError' in c.stderr or 'Errno 11' in c.stderr),(c.returncode,c.stderr[-900:])
   print('SECOND_QT_PROFILE_OWNER_REFUSED PASS')
   r=request('park','brain-pinned',socket_path=socket_path)
   assert r['ok'] and r['state']=='parked_fixture',r
   r=request('status',socket_path=socket_path)
   assert len(r['loaded'])==4,r
   print('PARK_ONE_KEEP_OTHER_FOUR PASS')
   r=request('open','brain-pinned',socket_path=socket_path)
   assert r['ok'] and r['state']=='opening',r
   print('REOPEN_PARKED_PROJECT_LANE PASS')
   r=request('park','brain-freea',socket_path=socket_path)
   assert r['ok'] and r['state']=='parked_fixture',r
   def switch(lane,scope,chat,title):
    cmd={'op':'switch','lane':lane,'scope':scope,'chat_id':chat,'title':title}
    import socket
    with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as so:
     so.settimeout(5);so.connect(str(socket_path))
     so.sendall((json.dumps(cmd)+'\n').encode())
     data=b''
     while b'\n' not in data:data+=so.recv(4096)
     return json.loads(data.split(b'\n',1)[0])
   # FREE view really retargets to another project in disposable manager.
   other='6af879ec-f2f0-83ed-9760-5a080b00e9c4'
   heart='g-p-6af879e6db50819182626efb21df9566-hjertet'
   r=switch('brain-freea',heart,other,'Kime-negative-fixture')
   assert r['ok'] and r['state']=='opening_switched' and r['scope']==heart,r
   time.sleep(.4)
   status=request('status',socket_path=socket_path)
   changed=next(x for x in status['lanes'] if x['id']=='brain-freea')
   assert changed['scope']==heart and changed['chat_id']==other,changed
   print('FREE_VIEW_SWITCHES_REAL_QT_PAGE_PROJECT PASS')
   # Pinned project must reject destination from another project even after parking.
   r=request('park','teacher-pinned',socket_path=socket_path)
   assert r['ok'],r
   denied=switch('teacher-pinned',heart,other,'Forbidden')
   assert not denied['ok'] and denied['reason']=='wrong_project',denied
   allowed=switch('teacher-pinned',PROJECTS[1][1],PROJECTS[1][2],'Allowed')
   assert allowed['ok'],allowed
   print('PINNED_PROJECT_CANNOT_SWITCH_OUTSIDE_SCOPE PASS')
   assert request('send','brain-pinned',socket_path=socket_path)=={'ok':False,'reason':'bad_or_unsupported_command'}
   print('NO_SEND_AFTER_SWITCH PASS')
   print('FIVE_QT_PROJECT_RESOURCE_FIXTURE_PASS')
  finally:
   if p.poll() is None:
    p.terminate()
    try:p.wait(timeout=4)
    except subprocess.TimeoutExpired:p.kill();p.wait(timeout=4)
   logfile.close()
if __name__=='__main__':main()
