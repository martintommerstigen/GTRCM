"""G108: apply a locally supported timbre residual to existing voluntary target."""
import math
def apply_partial(f,stamp,h):
    if not isinstance(f,dict) or type(stamp) is not int or type(f.get('t0')) is not int:return None,0
    rows=f.get('g108_voice')
    if not isinstance(rows,list) or len(rows)!=40 or not isinstance(h,list):return None,0
    offset=(stamp-f['t0'])//20_000_000
    out=list(h);changed=0
    for i,r in enumerate(h):
        j=offset+i
        if not 0<=j<40:continue
        d=rows[j]
        if not isinstance(d,list) or len(d)!=8 or any(type(v) not in (int,float) or not math.isfinite(v) or abs(v)>2 for v in d):continue
        if not isinstance(r,list) or len(r)!=9 or any(type(v) not in (int,float) or not math.isfinite(v) or not 0<=v<=2 for v in r) or r[0]<=0:continue
        # Input edge feature is (0..2), model stores edge/2. Preserve energy.
        # Relative bands keep the old total; no speech start, increased envelope or new phrase.
        edge=min(2.,max(0.,r[1]+2*d[0]))
        bands=[max(0.,v+x) for v,x in zip(r[2:],d[1:])]
        total=sum(r[2:]);s=sum(bands)
        if s>0:bands=[v*total/s for v in bands]
        else:bands=list(r[2:])
        if max(bands)>2:continue
        a=[r[0],edge,*bands]
        if any(abs(a[k]-r[k])>1e-6 for k in range(1,9)):out[i]=a;changed+=1
    return (out,changed) if changed else (None,0)
