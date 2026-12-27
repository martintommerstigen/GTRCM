"""Actual CUDA, copied immutable G89 checkpoint. Never change live state."""
import ctypes as C,sys,pathlib,json,numpy as np
from output_mask import G87_BODY_LAYOUT as layout
from greg_checkpoint_g89 import Store
live=pathlib.Path(sys.argv[1]); libpath=pathlib.Path(sys.argv[2])
p=live/'g89-generations'; e=json.loads((p/'CURRENT.json').read_text())['history'][0]
cfg=json.loads((p/e['id']/'manifest.json').read_text())['config']
snap=Store(live).read_entry(e,cfg); M=cfg['M']; K=cfg['K']; seed=cfg['seed']
old=snap['weights'].reshape(M,36); R=snap['R']; mu=np.array(snap['meta']['mu']); var=np.array(snap['meta']['var'])
rng=np.random.default_rng(271288)
xs=mu+np.sqrt(var+1e-6)*rng.normal(0,.35,(40,len(mu)))
keys=np.array([np.packbits((R@((x-mu)/np.sqrt(var+1e-6))>0).astype(np.uint8),bitorder='little').view(np.uint32) for x in xs],np.uint32)
L=C.CDLL(str(libpath)); FP=C.POINTER(C.c_float); IP=C.POINTER(C.c_uint32)
for name,arg in [('felt_init',[C.c_int,C.c_int,C.c_ulonglong]),('felt_query',[IP,C.c_int,FP]),('felt_get',[FP]),('felt_set',[FP]),('felt_learn',[FP,C.c_float])]:
 f=getattr(L,name);f.argtypes=arg;f.restype=C.c_int
L.felt_free.argtypes=[];L.felt_free.restype=None
def setup(w):
 assert L.felt_init(M,w.shape[1],seed)>=0
 assert L.felt_set(w.ctypes.data_as(FP))>=0
def query(key,n):
 out=np.zeros(n,np.float32); assert L.felt_query(key.ctypes.data_as(IP),K,out.ctypes.data_as(FP))>=0
 return out
def get(n):
 a=np.empty((M,n),np.float32);assert L.felt_get(a.ctypes.data_as(FP))>=0;return a
def learn(t):
 assert L.felt_learn(t.ctypes.data_as(FP),C.c_float(.1))>=0
setup(old);raw0=np.stack([query(k,36) for k in keys[:12]]); L.felt_free()
migrated=layout.migrate_legacy(old);setup(migrated)
raw1=np.stack([query(k,49) for k in keys[:12]])
raw_delta=float(np.max(abs(raw0-raw1[:,:36])))
decode_delta=0.; valid=0
for a,b in zip(raw0,raw1):
 y,known=layout.decode(b)
 if a[-1]>layout.eps:
  valid+=1; assert known.all();decode_delta=max(decode_delta,float(np.max(abs(y-a[:-1]/a[-1]))))
 else: assert not known.any()
assert raw_delta<2e-5 and decode_delta<2e-5,(raw_delta,decode_delta)
body=list(range(18,31))+list(range(36,49))
mask=np.ones(35,bool);mask[18:31]=False
for key in keys[12:37]:
 raw=query(key,49); y=rng.uniform(0,.8,35).astype(np.float32);y[18:31]=np.nan
 learn(layout.make_target(raw,y,mask))
after=get(49)
changed=int(np.count_nonzero(after[:,0]!=migrated[:,0]))
delta=float(np.max(abs(after[:,body]-migrated[:,body])))
assert changed>0 and np.array_equal(after[:,body],migrated[:,body]),(changed,delta)
raw=query(keys[37],49);mask[18]=True; y=rng.uniform(0,.8,35).astype(np.float32);y[18:31]=np.nan;y[18]=0
learn(layout.make_target(raw,y,mask)); final=get(49); L.felt_free()
other=[i for i in body if i not in (18,36)]
assert np.array_equal(final[:,other],after[:,other])
assert not np.array_equal(final[:,18],after[:,18]) and not np.array_equal(final[:,36],after[:,36])
print(json.dumps(dict(generation=e['id'],n=snap['meta']['n'],M=M,raw_delta=raw_delta,decoded_delta=decode_delta,valid_groups=valid,body_delta=delta,changed_nonbody_cells=changed,fresh_body_changed=True,other_body_exact=True,pass_=True)))
