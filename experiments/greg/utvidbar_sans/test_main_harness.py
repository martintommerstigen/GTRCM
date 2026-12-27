"""Actual main integration, sandbox only; faster logging/checkpoint cadence for assertions."""
import pathlib,sys,time,types,importlib,json,os
import numpy as np
p=pathlib.Path(sys.argv[1]).resolve();mode=sys.argv[2]
G=importlib.import_module('test_main_'+mode)
real_sources=len(sys.argv)>3 and sys.argv[3]=='real_sources'
real=(G.KROPP,G.ATEL,G.INK)
G.STATE=p;G.LOGG=p/'test.jsonl';G.DEL=p/'out.json';G.SEK=5.0 if real_sources else 4.0
G.SEK=float(os.environ.get("G95_TEST_SEK",G.SEK))
G.HAND=p/'synthetic-hand.json';G.KROPP=p/'synthetic-body.json';G.ATEL=p/'synthetic-atelier.json';G.INK=p/'synthetic-ink.json';G.ARM=p/'synthetic-arm.jsonl'
G.ARM.touch()
if real_sources:G.KROPP,G.ATEL,G.INK=real
if real_sources:G.ARM=pathlib.Path.home()/".local/share/greg-omen/etterrom/live-actions.jsonl"
class U:
 N=64000
 def __init__(s):s.siste=None;s.mtime=0;s.x=np.zeros(s.N);s.har=np.zeros(s.N,bool)
 def les(s):return False
if "actual_audio" not in sys.argv:G.H.Utring=U
last=0;gpu=0;j=0;ink=0
def put(p,x):
 t=p.with_suffix('.tmp');t.write_text(json.dumps(x));os.replace(t,p)
def ring():
 global last,gpu,j,ink
 t=time.time_ns()
 if not real_sources and t-last>300_000_000:
  last=t;j+=1
  if t-gpu>850_000_000:gpu=t-100_000_000
  put(G.KROPP,dict(at=t,cpu_c=40+j%5,psi_cpu=2,gpu_at=gpu,gpu_w=30,gpu_c=40,gpu_bruk=10))
  put(G.ATEL,dict(at=t/1e9,x=0,y=0,z=0,yaw=j*3))
  if t-ink>700_000_000:ink=t;put(G.INK,dict(at=t,fresh_marks=j))
  put(G.HAND,dict(hendelser=[]))
 y=np.zeros(16000);y[::401]=10+j*.4
 return y,t
if "actual_audio" not in sys.argv:G.H.ring=ring
sys.modules['greg_heat_reader']=types.SimpleNamespace(shared=lambda:types.SimpleNamespace(ok=lambda:True))
G.main()
