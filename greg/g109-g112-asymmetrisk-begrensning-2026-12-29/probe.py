from pathlib import Path
import ctypes as C, subprocess, json, math, hashlib
import numpy as np
D=Path(__file__).resolve().parent
src=Path.home()/'Dokumenter/Greg-forskning/stemme-relasjon-20261223/voice'
live=Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro/greg_voice_cavity.so'
assert hashlib.sha256(src.joinpath('greg_voice_cavity.so').read_bytes()).digest()==hashlib.sha256(live.read_bytes()).digest()
s=src.joinpath('physical.inc').read_text()
def change(t,a,b):
 assert t.count(a)==1,(a,t.count(a));return t.replace(a,b)
v=change(s,'float *audio){','float *audio,float *trace){')
v=change(v,'float released=bnd(release*oral*(1-.6f*nasal),0,.7f);','float released=bnd(release*oral*(1-.6f*nasal),0,.7f);\n   trace[t*4]=pressure;trace[t*4+1]=mouth_flow;trace[t*4+2]=source;trace[t*4+3]=released;')
w=src.joinpath('voice_batch.cu').read_text()
head=w[w.index('#include <cmath>'):w.index('#include "physical.inc"')]
head='#define __host__\n#define __device__\n'+head
for n in (0,1,2):
 t=v
 if n:
  term='a' if n==1 else '(a*a)'
  t=change(t,'float oral=opening*(1-.98f*tip*(1-.7f*side));',
  'float oral=opening*(1-.98f*tip*(1-.7f*side));\n'
  '   float inv=0.f;\n'
  '   for(int j=0;j<12;j++){float dd=(j-(1.f+9.f*vowel_pos))/1.75f;\n'
  '    float floor=.015f+.985f*depth,a=1-(1-floor)*expf(-.5f*dd*dd);inv+=1.f/'+term+';}\n'
  '   oral*=12.f/inv;')
 code=head+t+'\nextern "C" void preview(const float *p,int m,const float *k,const float *g,float *y,float *audio,float *trace){simulate(p,m,k,g,y,audio,trace);}\n'
 (D/f'model{n}.cpp').write_text(code)
 subprocess.run(['nice','-n','10','g++','-O2','-shared','-fPIC',str(D/f'model{n}.cpp'),'-o',str(D/f'model{n}.so')],check=True)
F=C.POINTER(C.c_float)
def ptr(a):return a.ctypes.data_as(F)
libs=[]
for n in (0,1,2):
 f=C.CDLL(str(D/f'model{n}.so')).preview
 f.argtypes=[F,C.c_int,F,F,F,F,F];f.restype=None;libs.append(f)
lf=C.CDLL(str(live)).greg_preview_reference;lf.argtypes=[F,C.c_int,F,F,F,F];lf.restype=None
def render(sh,n):
 rows=sh['art']['path'];m=len(rows);assert 4<=m<=10 and all(len(r)<=12 and r[0]==i*20 for i,r in enumerate(rows))
 p=np.zeros((12,12),np.float32)
 for i,r in enumerate(rows):p[i,:len(r)]=r
 k=np.asarray(sh['knots'],np.float32);k=(k-k.mean())/127
 g=np.asarray(sh['art']['graph'],np.float32)/100
 y=np.zeros((9,9),np.float32);a=np.zeros((m-1)*160,np.float32);trace=np.zeros(((m-1)*480,4),np.float32)
 if n<0:lf(ptr(p),m,ptr(k),ptr(g),ptr(y),ptr(a))
 else:libs[n](ptr(p),m,ptr(k),ptr(g),ptr(y),ptr(a),ptr(trace))
 assert np.isfinite(a).all() and np.isfinite(y).all() and np.isfinite(trace).all()
 return a,y[:m-1],trace
def shape(f1,nasal=0,voice=65,air=50,f2=1800):
 # No target phoneme. Only early geometry differs, final controls identical.
 p=[[i*20,173,f1 if i<3 else 650,f2,voice,air,70,3500,nasal,0,0,0] for i in range(7)]
 return {'knots':[0]*32,'art':{'graph':[86,20,65,30,12,86,68],'path':p}}
def rmse(x):return float(np.sqrt(np.mean(x*x)))
def peak(x):return float(np.max(abs(x)))
res={'status':'REP/DEM only; CPU isolated', 'gen_models':['baseline','series_A','series_A2']}
synthetic=[]
for nasal in (0,60):
 for voice,air in [(65,50),(0,80),(80,10)]:
  lo=shape(250,nasal,voice,air);hi=shape(1100,nasal,voice,air)
  for n in (0,1,2):
   a,_,t=render(lo,n);b,_,u=render(hi,n)
   # plateau before second geometry moves, after convergence enough, then shared geometry.
   # tongue smoothing has memory even after request becomes equal; not attributed only to pressure.
   ix=slice(35*24,40*24);same=slice(64*24,70*24)
   q=dict(n=n,nasal=nasal,voice=voice,air=air,p_low=float(t[ix,0].mean()),p_high=float(u[ix,0].mean()),flow_low=float(t[ix,1].mean()),flow_high=float(u[ix,1].mean()),same_command_pressure_delta=float(np.abs(t[same,0]-u[same,0]).mean()),same_command_release_delta=float(np.abs(t[same,3]-u[same,3]).mean()),audio_diff_rms=rmse(a-b),audio_rms_low=rmse(a),audio_rms_high=rmse(b))
   synthetic.append(q)
   if n==0:assert np.array_equal(t,u) and q['audio_diff_rms']>1e-6
   else:assert q['p_low']>q['p_high'] and q['flow_low']<q['flow_high'] and q['same_command_pressure_delta']>0 and q['audio_diff_rms']>1e-6
   if n>0 and nasal==60:
    no=next(r for r in synthetic if r['n']==n and r['nasal']==0 and r['voice']==voice and r['air']==air)
    assert q['p_low']<no['p_low']
for n in (0,1,2):
 a,y,t=render(shape(250,voice=0,air=0),n)
 assert not np.any(t[:,[0,1,3]]) and not np.any(a)
res['synthetic']=synthetic
# independent check against compiled live neutral/regular preview
real=json.loads((Path.home()/'claude/hel-greg/munn/ekte.json').read_text())
eligible=[s for s in real if 4<=len(s['art']['path'])<=10 and not s['art'].get('source_colour',0) and all(r[0]==20*i for i,r in enumerate(s['art']['path']))]
parity=[]
for sh in [shape(250),shape(1100),shape(250,60,0,80),*eligible]:
 a,y,t=render(sh,0);b,z,_=render(sh,-1)
 parity.append([peak(a-b),peak(y-z)])
res['parity']={'count':len(parity),'max_audio':max(x[0] for x in parity),'max_feature':max(x[1] for x in parity),'audio_pass_count':sum(x[0]<=1e-5 for x in parity),'feature_pass_count':sum(x[1]<=1e-5 for x in parity)}
# Use same cepstral/spread analysis as previous 54-path research; no stored audio.
import sys
sys.path.insert(0,str(Path.home()/'claude/hel-greg/stemme-maal'))
import stemme_maal as S
summary=[]
for n in (0,1,2):
 rows=[];peaks=[];rms=[];diff=[]
 for sh in eligible:
  a,y,t=render(sh,n);peaks.append(peak(a));rms.append(rmse(a))
  b,_,_=render(sh,0);diff.append(rmse(a-b))
  metric=S.ytring(a.astype(float)*8000)
  if metric:rows.append(metric)
 summary.append({'n':n,'count':len(eligible),'measurable':len(rows),'raw_peak_over_1':sum(x>1 for x in peaks),'median_rms':float(np.median(rms)),'median_delta_rms':float(np.median(diff)),'same_prior_metric':S.oppsummer(rows) if rows else None})
res['real']=summary
res['excluded_real']=len(real)-len(eligible)
print(json.dumps(res,ensure_ascii=False,indent=1))
(D/'aggregate.json').write_text(json.dumps(res,ensure_ascii=False,indent=1))

