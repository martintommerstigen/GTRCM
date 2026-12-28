from pathlib import Path
import json,copy,numpy as np
D=Path(__file__).parent;V=D/'voice';t=json.loads((D/'table.json').read_text());a=np.asarray(t['tabell']);assert a.shape==(17,17,2) and np.isfinite(a).all()
def edit(s,x,y):assert s.count(x)==1,(x,s.count(x));return s.replace(x,y)
rust='['+','.join('['+','.join('['+','.join(f'{v:.6f}' for v in q)+']' for q in row)+']' for row in a)+']'
cc='{'+','.join('{'+','.join('{'+','.join(f'{v:.6f}f' for v in q)+'}' for q in row)+'}' for row in a)+'}'
rh=f'''// G107: physical calibration, not phoneme or language mapping.
const CAL_MOUTH:[[[f32;2];17];17]={rust};
fn calibrated_mouth(f1:f32,f2:f32)->[f32;3]{{
 let x=((f1-250.)/850.*16.).clamp(0.,16.);
 let y=((f2-1100.)/2300.*16.).clamp(0.,16.);
 let i=(x as usize).min(15);let j=(y as usize).min(15);
 let u=x-i as f32;let v=y-j as f32;
 let sample=|k| (1.-u)*(1.-v)*CAL_MOUTH[i][j][k]+u*(1.-v)*CAL_MOUTH[i+1][j][k]+(1.-u)*v*CAL_MOUTH[i][j+1][k]+u*v*CAL_MOUTH[i+1][j+1][k];
 let r=(((f1-540.)/160.).powi(2)+((f2-1600.)/350.).powi(2)).sqrt().min(1.);
 let blend=r*r*(3.-2.*r);
 let old_t=0.12+0.76*((f2-1100.)/2300.).clamp(0.,1.);
 let old_d=0.10+0.64*((f1-250.)/850.).clamp(0.,1.);
 [old_t+blend*(sample(0)-old_t),old_d+blend*(0.2-old_d),0.86+blend*(sample(1)-0.86)]
}}
'''
r=(D/'original-tract.inc').read_text()
r=rh+r
r=edit(r,'let tongue=0.12+0.76*((x[3]-1100.)/2300.).clamp(0.,1.);\n   let aperture=0.10+0.64*((x[2]-250.)/850.).clamp(0.,1.);','let [tongue,aperture,lips]=calibrated_mouth(x[2],x[3]);')
r=edit(r,'[x[0]/duration,open_cycle,close,tongue,aperture,0.86]','[x[0]/duration,open_cycle,close,tongue,aperture,lips]')
(V/'tract.inc').write_text(r)
ch=f'''
static const float G107_HOST[17][17][2]={cc};
__device__ __constant__ float G107_DEVICE[17][17][2]={cc};
__host__ __device__ void calibrated_mouth(float f1,float f2,float *m){{
 #ifdef __CUDA_ARCH__
 const auto &table=G107_DEVICE;
 #else
 const auto &table=G107_HOST;
 #endif
 float x=bnd((f1-250.f)/850.f*16.f,0,16),y=bnd((f2-1100.f)/2300.f*16.f,0,16);
 int i=(int)fminf(x,15),j=(int)fminf(y,15);float u=x-i,v=y-j,q[2];
 for(int k=0;k<2;k++)q[k]=(1-u)*(1-v)*table[i][j][k]+u*(1-v)*table[i+1][j][k]+(1-u)*v*table[i][j+1][k]+u*v*table[i+1][j+1][k];
 float a=(f1-540.f)/160.f,b=(f2-1600.f)/350.f,r=fminf(1.f,sqrtf(a*a+b*b)),w=r*r*(3.f-2.f*r);
 float t=.12f+.76f*bnd((f2-1100.f)/2300.f,0,1),d=.10f+.64f*bnd((f1-250.f)/850.f,0,1);
 m[0]=t+w*(q[0]-t);m[1]=d+w*(.2f-d);m[2]=.86f+w*(q[1]-.86f);
}}
'''
s=(D/'original-physical.inc').read_text()
s=edit(s,'// This is the isolated pre-mix physical voice',ch+'\n// This is the isolated pre-mix physical voice')
s=edit(s,'float c[11]={};int position=0,row=0,tick=0;','float c[11]={};int position=0,row=0,tick=0,mouth_row=-1;float mu[3]={},mv[3]={};')
s=edit(s,'float depth=.10f+.64f*bnd((x[2]-250.f)/850.f,0,1);\n   float tongue=.12f+.76f*bnd((x[3]-1100.f)/2300.f,0,1);','if(row!=mouth_row){calibrated_mouth(u[2],u[3],mu);calibrated_mouth(v[2],v[3],mv);mouth_row=row;}\n   float tongue=mu[0]+h*(mv[0]-mu[0]),depth=mu[1]+h*(mv[1]-mu[1]),lip=mu[2]+h*(mv[2]-mu[2]);')
s=edit(s,'previous_voiced=voiced;depth=vowel_depth;float lips=.86f*vowel_open;','previous_voiced=voiced;depth=vowel_depth;float lips=lip*vowel_open;')
(V/'physical.inc').write_text(s)
M=Path.home()/'claude/hel-greg/munn'
base=json.loads((M/'vokaler2.json').read_text());rng=np.random.default_rng(10729)
for F1,F2 in [(int(rng.integers(280,851)),int(rng.integers(1100,2441))) for _ in range(20)]:
 q=copy.deepcopy(base[0]);q['art']['f1']=F1;q['art']['f2']=F2
 for y in q['art']['path']:y[2]=F1;y[3]=F2
 base.append(q)
(D/'targets.json').write_text(json.dumps(base))
print('G107 source and 26 target fixtures prepared')
