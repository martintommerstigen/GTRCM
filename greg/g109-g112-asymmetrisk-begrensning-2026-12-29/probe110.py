
# Separate experiment, reuse only audited baseline and same real-path selection.
from pathlib import Path
import json,ctypes as C,subprocess
import numpy as np
D=Path(__file__).parent
s=(D/'model0.cpp').read_text()
def change(t,a,b):
 assert t.count(a)==1,(a,t.count(a));return t.replace(a,b)
s=change(s,'vv*=source;','vv*=source;\n   float demand=.75f*voice+.85f*air;\n   float share=demand>1.f?1.f/demand:1.f;\n   vv*=share;air*=share;')
(D/'model110.cpp').write_text(s)
subprocess.run(['nice','-n','10','g++','-O2','-shared','-fPIC',str(D/'model110.cpp'),'-o',str(D/'model110.so')],check=True)
F=C.POINTER(C.c_float)
def func(n):
 x=C.CDLL(str(D/f'model{n}.so')).preview;x.argtypes=[F,C.c_int,F,F,F,F,F];x.restype=None;return x
old,new=func(0),func(110)
def render(sh,f):
 rows=sh['art']['path'];m=len(rows)
 p=np.zeros((12,12),np.float32)
 for i,r in enumerate(rows):p[i,:len(r)]=r
 k=np.asarray(sh['knots'],np.float32);k=(k-k.mean())/127
 g=np.asarray(sh['art']['graph'],np.float32)/100
 y=np.zeros((9,9),np.float32);a=np.zeros((m-1)*160,np.float32);t=np.zeros(((m-1)*480,4),np.float32)
 ptr=lambda a:a.ctypes.data_as(F)
 f(ptr(p),m,ptr(k),ptr(g),ptr(y),ptr(a),ptr(t));assert np.isfinite(a).all()
 return a
def shape(voice,air):
 return {'knots':[0]*32,'art':{'graph':[86,20,65,30,12,86,68],'path':[[i*20,170,650,1800,voice,air,70,3500,0,0,0,0] for i in range(7)]}}
def rmse(x):return float(np.sqrt(np.mean(x*x)))
syn=[]
for v in (0,25,50,75,100):
 for a in (0,25,50,75,100):
  sh=shape(v,a);x,y=render(sh,old),render(sh,new);d=.0075*v+.0085*a
  if d<=1:assert np.array_equal(x,y),(v,a,d)
  else:assert rmse(x-y)>0
  syn.append(dict(voice=v,air=a,demand=d,shared=min(d,1.),delta_rms=rmse(x-y),base_rms=rmse(x),candidate_rms=rmse(y)))
import sys
sys.path.insert(0,str(Path.home()/'claude/hel-greg/stemme-maal'))
import stemme_maal as S
real=json.loads((Path.home()/'claude/hel-greg/munn/ekte.json').read_text())
el=[s for s in real if 4<=len(s['art']['path'])<=10 and not s['art'].get('source_colour',0) and all(r[0]==20*i for i,r in enumerate(s['art']['path']))]
sums=[[],[]];peak=[0,0];changed=0;over=0;zero=0
for sh in el:
 over_=any(.0075*r[4]+.0085*r[5]>1 for r in sh['art']['path']);over+=over_
 x,y=render(sh,old),render(sh,new)
 if not over_:assert np.array_equal(x,y)
 changed+=not np.array_equal(x,y)
 for i,z in enumerate((x,y)):
  peak[i]+=np.max(abs(z))>1
  m=S.ytring(z.astype(float)*8000)
  if m:sums[i].append(m)
out={'synthetic':syn,'real':{'eligible':len(el),'over_capacity':over,'affected':changed,'peak_gt1':list(map(int,peak)),'metrics':[S.oppsummer(s) for s in sums]}}
print(json.dumps(out,ensure_ascii=False,indent=1));(D/'aggregate110.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))

