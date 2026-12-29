from pathlib import Path
import json,ctypes as C
import numpy as np
D=Path(__file__).parent
F=C.POINTER(C.c_float);f=C.CDLL(str(D/'model0.so')).preview;f.argtypes=[F,C.c_int,F,F,F,F,F];f.restype=None
def run(path):
 m=len(path);p=np.zeros((12,12),np.float32)
 for i,r in enumerate(path):p[i,:len(r)]=r
 k=np.zeros(32,np.float32);g=np.array([.86,.2,.65,.30,.12,.86,.68],np.float32)
 y=np.zeros((9,9),np.float32);a=np.zeros((m-1)*160,np.float32);t=np.zeros(((m-1)*480,4),np.float32)
 ptr=lambda a:a.ctypes.data_as(F)
 f(ptr(p),m,ptr(k),ptr(g),ptr(y),ptr(a),ptr(t))
 return a,t
def row(i,hz,v,a,o,n):return [i*20,hz,650,1800,v,a,o,3500,n,0,0,0]
def rms(x):return float(np.sqrt(np.mean(x*x)))
rows=[]
for hz in (117,173,244):
 for v,a in ((0,80),(50,45)):
  for split in (3,4):
   # At the split the commands already match; only earlier histories differ.
   x=[row(i,hz,v,a,0 if i<split else 70,0) for i in range(10)]
   y=[row(i,hz,v,a,70,60 if i<split else 0) for i in range(10)]
   ax,tx=run(x);ay,ty=run(y)
   sx=[[r[0]-x[split][0],*r[1:]] for r in x[split:]]
   sy=[[r[0]-y[split][0],*r[1:]] for r in y[split:]]
   assert sx==sy
   bx,ux=run(sx);by,uy=run(sy)
   assert np.array_equal(bx,by) and np.array_equal(ux,uy)
   z=split*480;za=split*160
   delta=float(np.mean(abs(tx[z:z+240,0]-ty[z:z+240,0])))
   rd=float(np.mean(abs(tx[z:z+240,3]-ty[z:z+240,3])))
   diff=rms(ax[za:za+80]-ay[za:za+80])
   assert delta>1e-5 and diff>1e-5
   rows.append(dict(hz=hz,voice=v,air=a,split=split,continuous_pressure_difference=delta,continuous_release_difference=rd,continuous_audio_rms_difference=diff,reset_pressure_difference=0.,reset_audio_difference=0.))
segments=[]
for hz in (117,173,244):
 for split in (3,4,5):
  x=[row(i,hz,65,20,70,0) for i in range(10)]
  full,p=run(x);left,_=run(x[:split+1]);right,q=run([[r[0]-x[split][0],*r[1:]] for r in x[split:]])
  joined=np.r_[left,right];assert joined.shape==full.shape
  i=split*160;j=split*480
  s=slice(i-16,i+16)
  segments.append(dict(hz=hz,split=split,continuous_boundary_rms=rms(full[s]),split_boundary_rms=rms(joined[s]),continuous_pressure=float(p[j,0]),reset_pressure=float(q[0,0]),whole_rms_error=rms(joined-full)))
z=[row(i,173,0,0,70,0) for i in range(10)];x,t=run(z);assert not np.any(x) and not np.any(t[:,[0,1,3]])
out={'history_n':len(rows),'pressure_diff_median':float(np.median([r['continuous_pressure_difference'] for r in rows])),'release_diff_median':float(np.median([r['continuous_release_difference'] for r in rows])),'audio_diff_median':float(np.median([r['continuous_audio_rms_difference'] for r in rows])),'reset_equal':len(rows),'segment_n':len(segments),'median_boundary_rms_ratio':float(np.median([r['split_boundary_rms']/r['continuous_boundary_rms'] for r in segments])),'median_whole_rms_error':float(np.median([r['whole_rms_error'] for r in segments])),'segments':segments,'histories':rows}
print(json.dumps(out,indent=1));(D/'aggregate111.json').write_text(json.dumps(out,indent=1))

