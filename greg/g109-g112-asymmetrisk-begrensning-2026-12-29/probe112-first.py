from pathlib import Path
import json,ctypes as C,subprocess
import numpy as np
D=Path(__file__).parent
src=Path.home()/'Dokumenter/Greg-forskning/stemme-relasjon-20261223/voice'
s=(src/'physical.inc').read_text()
h=(src/'voice_batch.cu').read_text();h=h[h.index('#include <cmath>'):h.index('#include "physical.inc"')]
p=s[:s.index('// This is the isolated')]
# Lift stateful physical calculations verbatim from the existing loop.
inner=s[s.index('   float voice=x[4]'):s.index('   bool natural_onset=')]
decl=s[s.index(' Tube mouth,airway;'):s.index(' float r1[7]')]
decl=decl.replace('int position=0,row=0,tick=0;','int position=0,tick=0;')
code='#define __host__\n#define __device__\n'+h+p+'\nstruct Body {\n'+decl+'\n float step(const float *x,float start,float rim){\n'+inner+'\n return rim*(start*((1.-.60f*nasal)*mo+.34f*nasal*nr)+ar);\n}\n};\n'
# Compatibility only: exactly the inherited path encoding, envelope and end,
# so a packet-level boundary is not mistaken for physical mechanism.
code+=r'''
extern "C" void *create_body(){return new Body();}
extern "C" void destroy_body(void *b){delete static_cast<Body*>(b);}
extern "C" void chunk(void *b,const float *input,int n,float *out){
 Body &body=*static_cast<Body*>(b);
 for(int i=0;i<n;i++){const float *x=input+15*i;
  out[i]=x[14]>0?body.step(x,x[12],x[13]):0.f;
 }
}
extern "C" void trajectory(const float *p,int m,float *out){
 const float duration=p[(m-1)*12]; const int lim=(m-1)*480;
 int closed_tail=0;for(int j=m-1;j>=0&&p[j*12+6]==0.f&&p[j*12+8]==0.f;j--)closed_tail++;
 float end=(closed_tail>=2&&closed_tail<m)?fmaxf(8.f,p[(m-closed_tail)*12]):duration;
 int row=0;
 for(int t=0;t<lim;t++){
  float ms=t/24.f;float *x=out+15*t;
  if(ms>=end)continue;
  while(row+2<m && p[(row+1)*12]<=ms)row++;
  const float *u=p+row*12,*v=u+12;
  float h=bnd((ms-u[0])/(v[0]-u[0]),0,1);
  for(int j=1;j<12;j++)x[j]=u[j]+h*(v[j]-u[j]);
  bool natural_onset=p[4]>=30&&p[6]>=54&&p[5]<=52&&p[18]>=48&&p[17]<60;
  x[12]=natural_onset?bnd(ms/12,0,1):1;
  x[13]=fminf(ms/2,1)*bnd((duration-ms)/3,0,1);
  x[14]=1.f;
 }
}
extern "C" void decimate(const float *input,int n,float *out){
 float bin=0;for(int t=0;t<n;t++){bin+=input[t]/3;if(t%3==2){out[t/3]=bin;bin=0;}}
}
'''
(D/'body112.cpp').write_text(code)
subprocess.run(['nice','-n','10','g++','-O2','-shared','-fPIC',str(D/'body112.cpp'),'-o',str(D/'body112.so')],check=True)
F=C.POINTER(C.c_float);ptr=lambda a:a.ctypes.data_as(F)
lib=C.CDLL(str(D/'body112.so'))
lib.create_body.restype=C.c_void_p
lib.destroy_body.argtypes=[C.c_void_p]
lib.chunk.argtypes=[C.c_void_p,F,C.c_int,F]
lib.trajectory.argtypes=[F,C.c_int,F]
lib.decimate.argtypes=[F,C.c_int,F]
old=C.CDLL(str(D/'model0.so')).preview;old.argtypes=[F,C.c_int,F,F,F,F,F]
def arr(path):
 p=np.zeros((12,12),np.float32)
 for i,r in enumerate(path):p[i,:len(r)]=r
 return p
def inputs(path):
 p=arr(path);m=len(path);x=np.zeros(((m-1)*480,15),np.float32)
 lib.trajectory(ptr(p),m,ptr(x));return x
def expected(path):
 p=arr(path);m=len(path);k=np.zeros(32,np.float32);g=np.zeros(7,np.float32);y=np.zeros((9,9),np.float32);a=np.zeros((m-1)*160,np.float32);tr=np.zeros(((m-1)*480,4),np.float32)
 old(ptr(p),m,ptr(k),ptr(g),ptr(y),ptr(a),ptr(tr));return a
def render(x,parts):
 b=lib.create_body();out=np.empty(len(x),np.float32);j=0
 try:
  for n in parts:
   z=x[j:j+n];a=out[j:j+n]
   lib.chunk(b,ptr(z),len(z),ptr(a));j+=len(z)
  assert j==len(x)
 finally:lib.destroy_body(b)
 return out
def ds(a):
 out=np.zeros(len(a)//3,np.float32);lib.decimate(ptr(a),len(a),ptr(out));return out
def rms(x):return float(np.sqrt(np.mean(x*x)))
def path(v,air,hz=173,opening=70):
 return [[i*20,hz,250+((i*73)%850),1100+(i*137)%2300,v,air,opening,3500,0,0,0,0] for i in range(10)]
real=json.loads((Path.home()/'claude/hel-greg/munn/ekte.json').read_text())
paths=[s['art']['path'] for s in real if 4<=len(s['art']['path'])<=10 and not s['art'].get('source_colour',0) and all(r[0]==20*i for i,r in enumerate(s['art']['path']))]
paths+=[path(v,a) for v in (0,25,50,75,100) for a in (0,25,50,75,100)]
rng=np.random.default_rng(11229);diff=[];split_ok=0
for p in paths:
 x=inputs(p);a=render(x,[len(x)]);b=expected(p)
 diff.append(float(np.max(abs(ds(a)-b))))
 # Deliberately irregular packet boundaries, unlike frame schedule.
 cuts=[0,*sorted(rng.choice(np.arange(1,len(x)),23,False).tolist()),len(x)]
 q=render(x,np.diff(cuts))
 split_ok+=np.array_equal(a,q)
assert max(diff)==0 and split_ok==len(paths),(max(diff),split_ok)
# A body is fed only current controls, no earlier trajectories are supplied to later calls.
hist=[]
for hz in (117,173,244):
 for v,a in ((0,80),(50,45)):
  A=inputs(path(v,a,hz,0))[:1440].copy()
  B=inputs(path(v,a,hz,70))[:1440].copy()
  suffix=inputs(path(v,a,hz,70))[:2880].copy()
  for x in (A,B,suffix):x[:,12:15]=1
  xx=np.r_[A,suffix];yy=np.r_[B,suffix]
  x=render(xx,[len(A),len(suffix)])[len(A):]
  y=render(yy,[len(B),len(suffix)])[len(B):]
  assert rms(x[:240]-y[:240])>1e-6
  hist.append(rms(x[:240]-y[:240]))
# No new rhythm/silence timer: zero drive, advance the same body with present controls.
A=inputs(path(65,30))[:1440].copy();A[:,12:15]=1
idle=inputs(path(0,0));idle[:,12:15]=1
cold=render(idle,[len(idle)]);assert not np.any(cold)
x=render(np.r_[A,idle],[len(A),len(idle)])[len(A):]
early=rms(x[:240]);late=rms(x[-240:]);assert early>0 and late<early
out={'parity_n':len(paths),'real_n':31,'synthetic_n':25,'exact_max_delta':max(diff),'packet_invariant':int(split_ok),'history_cases':len(hist),'history_delta_rms_median':float(np.median(hist)),'cold_zero_drive_silent':True,'post_active_zero_drive_early_rms':early,'post_active_zero_drive_late_rms':late}
print(json.dumps(out,indent=1));(D/'aggregate112.json').write_text(json.dumps(out,indent=1))

