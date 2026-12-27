"""A6.6 pure CPU predictor. No Host/IO, no reward or action selection."""
from math import hypot, isfinite

OFFSETS=tuple((u,v) for u in (-1,0,1) for v in (-1,0,1))
CORNERS=((0,0),(0,1),(1,0),(1,1))

def clamp(v,lo,hi):
    return max(lo,min(hi,v))


class Motion:
    def __init__(self, artifact, mode='learned'):
        if artifact['schema']!=1 or mode not in ('none','last','learned','yoked'):
            raise ValueError('schema/mode')
        self.weights=artifact['weights'][mode]
        self.min_step=artifact['min_step'];self.max_step=artifact['max_step']
        self.max_steps=artifact['max_steps'];self.shape=mode!='none'
        if (len(self.weights)!=2 or any(len(w)!=(21 if self.shape else 3)
                or any(len(row)!=2 or not all(isfinite(v) for v in row) for row in w)
                for w in self.weights) or not 0<self.min_step<=self.max_step<=2
                or type(self.max_steps) is not int or not 1<=self.max_steps<=128):
            raise ValueError('model')

    def features(self, ground, px,pz,vx,vz):
        base=[1.,vx,vz]
        if not self.shape:
            return base
        ix,iz=int(px),int(pz)
        fx,fz=px-ix,pz-iz
        weights=((1-fx)*(1-fz),(1-fx)*fz,fx*(1-fz),fx*fz)
        heights=[];known=[]
        for u,v in OFFSETS:
            h=0.;ok=True
            for (a,b),w in zip(CORNERS,weights):
                if not w:continue
                x=clamp(ix+u+a,0,24);z=clamp(iz+v+b,0,21)
                y=ground[z*25+x]
                if y is None:
                    ok=False
                else:h+=w*y
            heights.append(h);known.append(ok)
        good=[k and known[4] for k in known]
        return base+[(h-heights[4])/12 if k else 0 for h,k in zip(heights,good)]+good

    def forecast(self,ground,x,z,dx,dz):
        if len(ground)!=550 or any(v is not None and not isfinite(v) for v in ground):
            raise ValueError('ground')
        if not (0<=x<25 and 0<=z<22 and (dx,dz)!=(0,0) and abs(dx)<=1 and abs(dz)<=1):
            raise ValueError('launch')
        px,pz=float(x),float(z)
        length=hypot(dx,dz)
        vx,vz=dx/length,dz/length
        n=0
        for t in range(self.max_steps):
            f=self.features(ground,px,pz,vx,vz)
            w=self.weights[int(t>0)]
            ax=sum(a*b[0] for a,b in zip(f,w));az=sum(a*b[1] for a,b in zip(f,w))
            length=hypot(ax,az)
            if length>self.max_step:
                ax*=self.max_step/length;az*=self.max_step/length
            nx=clamp(px+ax,0,24);nz=clamp(pz+az,0,21)
            vx,vz=nx-px,nz-pz
            if hypot(vx,vz)<self.min_step:break
            px,pz=nx,nz;n+=1
        value=clamp((round(px)-x)*dx+(round(pz)-z)*dz,-8,8)
        return px,pz,value,n
