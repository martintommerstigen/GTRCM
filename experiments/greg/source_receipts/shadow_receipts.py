"""Passive real-source shadow, 12s. Synthetic frame grid, not actual audio.
Retains only bounded operational observations in RAM; emits counts, no raw values."""
import math,time,json,pathlib,os,collections
from source_ledger import SourceLedger
root=pathlib.Path('/run/user')/str(os.getuid())
spec={
'cpu':('greg-visual/kropp.json','at',1,lambda a:[a['cpu_c']/100,a['psi_cpu']/100],2),
'gpu':('greg-visual/kropp.json','gpu_at',1,lambda a:[a['gpu_w']/200,a['gpu_c']/100,a['gpu_bruk']/100],3),
'atelier':('atelier-house-martin.json','at',1e9,lambda a:[.5+a['x']/4000,.5+a['y']/4000,.5+a['z']/4000,(math.sin(math.radians(a['yaw']))+1)/2,(math.cos(math.radians(a['yaw']))+1)/2],5),
'ink':('greg-ink-source-status.json','at',1,lambda a:[math.log1p(max(0.,a['fresh_marks']))/math.log1p(5000.)],1)
}
q={k:SourceLedger(v[4],k) for k,v in spec.items()}
counts={k:collections.Counter() for k in spec}
start=time.time_ns(); end=(start//20_000_000)*20_000_000
while time.time_ns()-start<12_000_000_000:
 cache={}
 for k,(file,field,factor,fn,width) in spec.items():
  if file not in cache:
   try:
    d=json.loads((root/file).read_text());cache[file]=(d,time.time_ns())
   except Exception:cache[file]=({},time.time_ns())
  d,at=cache[file]
  try:measured=int(d[field]*factor);value=fn(d)
  except (ValueError,KeyError,TypeError,OverflowError):measured=-1;value=[]
  counts[k][q[k].ingest(k,measured,at,value)]+=1
 cutoff=(time.time_ns()//20_000_000)*20_000_000
 while end<cutoff:
  for k,s in q.items():
   v=s.frame(end,end+20_000_000);c=counts[k];c['frames']+=1;c[v.state]+=1;c['receipts']+=len(v.receipts);c['synchronous']+=len(v.synchronous)
   c['eligible_single_receipt']+=int(len(v.receipts)==1 and not v.degraded)
   c['legacy_held_as_target']+=int(v.context is not None)
   c['degraded_frames']+=int(v.degraded)
  end+=20_000_000
 time.sleep(.1)
print(json.dumps({k:dict(v) for k,v in counts.items()},indent=2))
