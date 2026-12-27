"""Bounded read-only metadata observation. No sensor content logged."""
import time, pathlib, os,json,statistics
root=pathlib.Path('/run/user')/str(os.getuid())
sources={'cpu':('greg-visual/kropp.json','at',1),'gpu':('greg-visual/kropp.json','gpu_at',1),'atelier':('atelier-house-martin.json','at',1e9),'ink':('greg-ink-source-status.json','at',1)}
stats={k:dict(polls=0,miss=0,duplicates=0,regress=0,ids=set(),ages=[],published_ages=[],sample_to_pub=[],last=None) for k in sources}
start=time.monotonic(); prev=None
while time.monotonic()-start<12:
 cache={}
 for k,(f,field,factor) in sources.items():
  a=stats[k];a['polls']+=1
  if f not in cache:
   try:
    with (root/f).open('rb') as r:
     d=json.load(r); m=os.fstat(r.fileno()).st_mtime_ns
    cache[f]=(d,m,time.time_ns())
   except Exception:cache[f]=None
  z=cache[f]
  if z is None or not isinstance(z[0].get(field),(int,float)):
   a['miss']+=1; continue
  d,m,seen=z;stamp=int(d[field]*factor)
  if a['last'] is not None:
   if stamp==a['last']:a['duplicates']+=1
   if stamp<a['last']:a['regress']+=1
  if stamp not in a['ids']:
   a['ages'].append((seen-stamp)/1e6);a['published_ages'].append((seen-m)/1e6);a['sample_to_pub'].append((m-stamp)/1e6)
  a['ids'].add(stamp);a['last']=stamp
 time.sleep(.1)
for a in stats.values():
 a.pop('last');a['unique']=len(a.pop('ids'))
 for k in ['ages','published_ages','sample_to_pub']:
  v=a.pop(k);a[k+'_median_ms']=round(statistics.median(v),3) if v else None
  a[k+'_max_ms']=round(max(v),3) if v else None
print(json.dumps(stats,indent=2))
