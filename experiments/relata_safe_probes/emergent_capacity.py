#!/usr/bin/env python3
"""GTRCM research model: adaptive nodal capacity and local edge plasticity.

Conditional model only: not P0/D0 GEN, physical validation or consciousness.
Run with Python, numpy and scipy (research-only optional dependencies).
"""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from scipy.optimize import brentq

C0,RHO,D,U,V=2.0,0.2,1.0,0.4,0.1

def cap(s):
    return C0+RHO*s/(1+s)

def avail(s):
    return cap(s)/(1+s)

def roots():
    zmatch=brentq(lambda z:avail(z)-D+U*z-V*z*z,1,4)
    zuniform=brentq(lambda z:avail(2*z)-D+U*z-V*z*z,.5,2)
    zblock=brentq(lambda z:(avail(z)+avail(2*z))/2-D+U*z-V*z*z,1,3)
    return zmatch,zuniform,zblock

def ode(y,n,reinforcement=U):
    w,c,h=y[:n],y[n:2*n],y[2*n:3*n]
    s=w*w+np.roll(w*w,1)
    dc=cap(s)-c
    dh=c-h*(1+s)
    dw=np.array([w[i]*((h[i]+h[(i+1)%n])/2-D+
                    reinforcement*w[i]**2-V*w[i]**4) for i in range(n)])
    return np.r_[dw,dc,dh]

def equilibrium(w):
    s=w*w+np.roll(w*w,1)
    return np.r_[w,cap(s),avail(s)]

def jacobian(f,x,step=1e-6):
    out=np.empty((len(x),len(x)))
    for j in range(len(x)):
        hi=x.copy();lo=x.copy()
        hi[j]+=step;lo[j]-=step
        out[:,j]=(f(hi)-f(lo))/(2*step)
    return out

def equilibrium_audit():
    zm,zu,zb=roots()
    assert abs(zm-2.4523677725164568)<1e-9
    assert abs(zu-1.0442794822570407)<1e-9
    assert abs(zb-1.854771586107925)<1e-9
    a,b,c=math.sqrt(zm),math.sqrt(zu),math.sqrt(zb)
    profiles={
      'C4 symmetric':np.full(4,b),
      'C4 matching A':np.array([a,0,a,0]),
      'C4 matching B':np.array([0,a,0,a]),
      'C6 perfect matching':np.array([a,0,a,0,a,0]),
      'C6 overlapping blocks':np.array([c,c,0,c,c,0]),
    }
    results={}
    for label,w in profiles.items():
        y=equilibrium(w);n=len(w)
        assert np.linalg.norm(ode(y,n),ord=np.inf)<1e-9
        spec=eigvals(jacobian(lambda x:ode(x,n),y))
        top=max(x.real for x in spec)
        results[label]=top
        print(label,'max real eigenvalue:',round(top,10))
    assert abs(results['C4 symmetric']-2*zu*(U-2*V*zu))<1e-6
    assert results['C4 symmetric']>.399
    for label in list(profiles)[1:]:
        assert results[label]<-.25
    assert abs(results['C4 matching A']-(avail(zm)-D))<1e-6
    assert abs(results['C6 overlapping blocks']-(avail(zb)-D))<1e-6
    print('C4 matched built vs available capacity:',cap(zm),avail(zm))
    print('C6 overlapping center built vs available:',cap(2*zb),avail(2*zb))
    # Passive capacity and positive self damping cannot stabilize matching.
    # Active-edge equilibrium: h-d=alpha*z+v*z**2.
    # Missing-edge eigenvalue is identical, strictly positive for alpha+v>0.
    assert zm>0 and V>0
    return zm,zu

def seeded_audit(zm):
    rng=np.random.default_rng(20261022)
    a=math.sqrt(zm)
    matching_a=np.array([a,0,a,0])
    matching_b=np.array([0,a,0,a])
    tally={'A':0,'B':0,'other':0}
    for _ in range(100):
        w=.05*np.exp(rng.normal(0,.55,4))
        initial=np.r_[w,np.full(4,C0),np.full(4,C0)]
        sol=solve_ivp(lambda t,y:ode(y,4),(0,250),initial,
                      rtol=1e-8,atol=1e-10)
        final=sol.y[:4,-1]
        if np.linalg.norm(final-matching_a)<1e-3:
            tally['A']+=1
        elif np.linalg.norm(final-matching_b)<1e-3:
            tally['B']+=1
        else:
            tally['other']+=1
    assert tally=={'A':44,'B':56,'other':0},tally
    print('C4 seeded finite ensemble (not basin probabilities):',tally)

def source_alignment(bias,zu):
    """Finite-horizon demonstration of source-driven bond selection.

    The local cap r<=.65 is implemented as a reflecting RHS and thus may
    incur small adaptive-integrator overshoot. No eternal viability claimed.
    """
    g=np.array([-.2,.3,.3,-.2])
    initial=np.r_[equilibrium(np.full(4,math.sqrt(zu))),np.full(4,.35)]
    def field(t,y):
        w,c,h,r=y[:4],y[4:8],y[8:12],y[12:16]
        s=w*w+np.roll(w*w,1)
        dc=cap(s)-c
        dh=c-h*(1+s)
        dr=g.copy()
        dw=np.zeros(4)
        for i in range(4):
            j=(i+1)%4
            diff=r[i]-r[j]
            dw[i]=w[i]*((h[i]+h[j])/2-D+U*w[i]**2
                         -V*w[i]**4+bias*diff**2)
            transport=(.05+.18*w[i]**2)*diff
            dr[i]-=transport
            dr[j]+=transport
        for i in range(4):
            if r[i]>=.65 and dr[i]>0:
                dr[i]=0
        return np.r_[dw,dc,dh,dr]
    def hit(t,y):
        return min(y[12:16])-.05
    hit.terminal=True
    hit.direction=-1
    out=solve_ivp(field,(0,150),initial,events=hit,
                  rtol=1e-8,atol=1e-10,max_step=.05)
    failed=len(out.t_events[0])>0
    w=out.y[:4,-1]
    min_r=float(np.min(out.y[12:,:]))
    print('source-gradient gain',bias,'failed?',failed,
          'end time',float(out.t[-1]),'min reserve',min_r,
          'final bonds',w.tolist())
    if bias==0:
        assert failed and abs(out.t[-1]-3.0317152)<1e-3
    else:
        assert not failed and min_r>.19
        assert abs(w[1])+abs(w[3])<1e-4


def nucleation_audit(zm):
    """Small, nonzero edge nucleation preserving a hyperbolic stable boundary."""
    from scipy.optimize import root
    strong=math.sqrt(zm)
    initial=equilibrium(np.array([strong,0,strong,0]))
    for sigma, weak_target in ((1e-5,2.63476e-5),(1e-3,0.00263190)):
        def perturbed(y):
            result=ode(y,4)
            result[:4]+=sigma
            return result
        solved=root(perturbed,initial,tol=1e-11)
        assert np.linalg.norm(perturbed(solved.x),ord=np.inf)<1e-8
        weak=float(solved.x[1])
        assert weak>0 and abs(weak-weak_target)<5e-7
        top=max(e.real for e in eigvals(jacobian(perturbed,solved.x)))
        assert top<-.37
        print('new-edge rate',sigma,'weak strength',weak,
              'linear asymptotic',sigma/(D-avail(zm)),
              'maximum eigenvalue real part',top)
        initial=solved.x

def main():
    zm,zu=equilibrium_audit()
    seeded_audit(zm)
    source_alignment(0,zu)
    source_alignment(3,zu)
    nucleation_audit(zm)
    print('All local model checks passed; this is not physical validation.')

if __name__=='__main__':
    main()
