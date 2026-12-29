from pathlib import Path
import json,ctypes as C, collections
import numpy as np
D=Path(__file__).parent
F=C.POINTER(C.c_float)
def func(n):
 x=C.CDLL(str(D/f'model{n}.so')).preview;x.argtypes=[F,C.c_int,F,F,F,F,F];x.restype=None;return x
old,new=func(0),func(110)
def calc(sh,path,f):
 m=len(path);p=np.zeros((12,12),np.float32)
 for i,r in enumerate(path):p[i,:len(r)]=r
 k=np.asarray(sh['knots'],np.float32);k=(k-k.mean())/127;g=np.asarray(sh['graph'],np.float32)/100
 y=np.zeros((9,9),np.float32);a=np.zeros((m-1)*160,np.float32);t=np.zeros(((m-1)*480,4),np.float32)
 ptr=lambda a:a.ctypes.data_as(F)
 f(ptr(p),m,ptr(k),ptr(g),ptr(y),ptr(a),ptr(t))
 b=y[:m-1].astype(float);target=np.asarray(sh['heard'])
 if target.shape!=b.shape:return None
 power=np.minimum(1,b[:,0]/max(1e-15,b[:,0].max()));br=np.minimum(2,b[:,1]);colour=b[:,2:]/np.maximum(1e-15,b[:,2:].sum(axis=1)[:,None])
 return float(np.mean(1.2*(target[:,0]-power)**2+np.maximum(target[:,0],power)*(1.6*np.sum((target[:,2:]-colour)**2,axis=1)+.32*(target[:,1]-br)**2)))
p=Path.home()/'claude/hel-greg/ytre/ovingsspor/ovingsspor.jsonl'
with p.open('rb') as f:
 f.seek(max(0,p.stat().st_size-6000000));r=[]
 for l in f.read().splitlines()[1:]:
  try:r.append(json.loads(l))
  except ValueError:pass
r=r[-2000:];uniq={}
for a in r:uniq.setdefault(a['stamp'],a)
g=collections.defaultdict(list);err=[]
def valid(p):return 4<=len(p)<=10 and all(len(x)<=12 and len(x)>=9 for x in p) and p[-1][0]==(len(p)-1)*20
def over(p):return any(.0075*x[4]+.0085*x[5]>1 for x in p)
for a in uniq.values():
 start,best=a['start'],a['beste']
 if not valid(start) or not valid(best) or not all(len(a['heard'])==len(x)-1 for x in (start,best)):continue
 s,b=calc(a,start,old),calc(a,best,old)
 cs,cb=calc(a,start,new),calc(a,best,new)
 err.extend([abs(s-a['p_start']),abs(b-a['p_beste'])])
 g[str(int(over(start)))+str(int(over(best)))].append((s-b,cs-cb,s,b,cs,cb))
def agg(rows):
 x=np.asarray(rows);d=x[:,1]-x[:,0]
 return dict(n=len(x),old_gain_avg=float(x[:,0].mean()),new_gain_avg=float(x[:,1].mean()),delta_avg=float(d.mean()),delta_median=float(np.median(d)),gain_lower=int((d<-.00001).sum()),gain_higher=int((d>.00001).sum()),reversed=int(((x[:,0]>1e-5)&(x[:,1]<-1e-5)).sum()),new_best_cost_avg=float(x[:,5].mean()),old_best_cost_avg=float(x[:,3].mean()))
out={'rows':len(r),'distinct':len(uniq),'compared':sum(map(len,g.values())),'baseline_error':{'median':float(np.median(err)),'max':max(err),'p95':float(np.quantile(err,.95))},'groups':{k:agg(v) for k,v in g.items()},'all':agg([a for v in g.values() for a in v])}
print(json.dumps(out,indent=1));(D/'aggregate110b.json').write_text(json.dumps(out,indent=1))

