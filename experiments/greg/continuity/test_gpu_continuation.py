"""Actual CUDA .so + actual saved G87 weights, isolated continuation test.
Reads legacy checkpoint from a stable hardlink copy; no live output or input.
"""
import os,sys,pathlib,time,json,ctypes as C,gc
import numpy as np
from greg_checkpoint_g89 import Store,legacy,grab,apply,digest
import greg_oeyeblikk as G
p=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
def make():
 f=G.Felt('oy5',18+G.NB+2+G.RASK*18,26122080,dout=22+G.NB,ny_inn=(29,2),ny_ut=(29,2))
 f._g89_M=G.M
 return f,G.Spor()
def free(f):
 f.lib.felt_free.argtypes=[];f.lib.felt_free.restype=None;f.lib.felt_free()
f,s=make()
cfg=dict(M=G.M,C=f.c,dinn=f.R.shape[1],seed=26122080,K=G.K,eta=G.ETA,NB=G.NB,rask=G.RASK,tau=G.TAU.tolist(),dt=G.DT,
         layout=[29,2],kernel_sha=digest(G.HER/'greg_felt_oy5.so'))
a=legacy(p,cfg,f.R);initial_n=a["meta"]["n"];apply(f,s,a);del a;gc.collect()
rng=np.random.default_rng(891227)
xs=f.mu+np.sqrt(f.var+1e-6)*rng.normal(0,.25,(24,len(f.mu)))
ys=rng.uniform(.02,.8,(24,f.dout))
def stepper(f,s,sl):
 result=[]
 for x,y in zip(xs[sl],ys[sl]):
  f.steg(x,y);s.legg(y[:18]);pred=f.spaa(x)
  assert pred is not None and np.isfinite(pred).all()
  result.append(pred.copy())
 return np.array(result)
stepper(f,s,slice(0,10))
cut=grab(f,s,{"version":1,"cursor":{"audio_frame":101}},{"rf":np.array([1.,np.nan])})
store=Store(out)
t=time.perf_counter();entry=store.save(cut,cfg);save_s=time.perf_counter()-t
p1=stepper(f,s,slice(10,24));tail1=grab(f,s,{},{});free(f);del f,s,cut;gc.collect()
t=time.perf_counter();restored,e=store.load(cfg);load_s=time.perf_counter()-t
assert e==entry and restored["meta"]["n"]==initial_n+10
f,s=make();apply(f,s,restored);del restored;gc.collect()
p2=stepper(f,s,slice(10,24));tail2=grab(f,s,{},{});free(f)
md=max(float(np.max(np.abs(tail1["weights"][i:i+1000000]-tail2["weights"][i:i+1000000]))) for i in range(0,len(tail1["weights"]),1000000))
dp=float(np.max(np.abs(p1-p2)))
assert dp<=2e-5 and md<=2e-5,(dp,md)
assert np.array_equal(tail1["R"],tail2["R"])
assert tail1["meta"]["n"]==tail2["meta"]["n"]==initial_n+24
assert tail1["spor"]["z"]==tail2["spor"]["z"] and tail1["spor"]["liv"]==tail2["spor"]["liv"] and tail1["spor"]["n"]==tail2["spor"]["n"]
print(json.dumps(dict(initial_n=initial_n,final_n=tail2["meta"]["n"],actual_M=G.M,steps_after_restore=14,
  max_prediction_difference=dp,max_weight_difference=md,projection_exact=True,spor_exact=True,save_s=save_s,load_s=load_s,
  entry=entry["id"],pass_=True)))
