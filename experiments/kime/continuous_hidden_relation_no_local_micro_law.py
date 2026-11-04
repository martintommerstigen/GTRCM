#!/usr/bin/env python3
"""Kime R98: A continuous physical observable x has no autonomous
instantaneous change law dx/dt=F(x) when its real interacting partner
is hidden. A micro-event is neither a necessary cause nor a fix.

Model REPRESENTATION: coupled continuously differentiable responses
dx/dt=a(y-x), dy/dt=b(x-y), a,b>0.
The total weighted relation b*x+a*y is conserved, while difference
x-y decays as exp(-(a+b)t). These are present physical coordinates,
not a literally existing past container. Two real preparations with
the SAME observed x(0)=0.5 but DIFFERENT jointly physical y(0)=0.1 or
0.9 have different dx/dt, future x and long-time collective response.

x alone is NOT Markov under a family of hidden y preparations, and
cannot be assigned the same local generator F(x) for both, even with
smooth continuous paths. This is a simple observability/model reduction
example (known), not a new law, nor evidence for hidden Gaia self.
Once the physically accessible coupling y is added, the pair obeys
a valid first-order ODE; thus "history in present consequences" can
be represented as ongoing physically available correlation.

No specific fixed scale, smallest event, or universal time grain
needed; BUT a,b and Euclidean response coordinates and time are
explicitly assumed in this representation. GTRCM P7 survives as an
interpretation only, not as a deduction from equations.
"""
from math import exp,isclose
from scipy.integrate import solve_ivp

def exact(t,x0,y0,a=1.,b=1.):
    c=(b*x0+a*y0)/(a+b)
    diff=(x0-y0)*exp(-(a+b)*t)
    x=c+a/(a+b)*diff
    y=c-b/(a+b)*diff
    return x,y

def main():
    a=b=1.
    x0=.5
    ys=(.1,.9)
    xslopes=[a*(y-x0) for y in ys]
    assert xslopes==[-.4,.4]
    for initial_y in ys:
        def rhs(t,z):
            x,y=z
            return (a*(y-x),b*(x-y))
        ts=(0,.01,.1,.2,.5,1,2,5)
        sol=solve_ivp(rhs,(0,5),(x0,initial_y),t_eval=ts,
                      rtol=1e-12,atol=1e-13)
        assert sol.success
        for t,z in zip(sol.t,sol.y.T):
            wanted=exact(t,x0,initial_y)
            assert max(abs(z[i]-wanted[i]) for i in range(2))<2e-11
            assert isclose(b*z[0]+a*z[1],b*x0+a*initial_y,abs_tol=3e-11)
        print('x0=',x0,'coupled current y0=',initial_y,
              'x_dot0=',a*(initial_y-x0),
              'x(t=.5)=',round(exact(.5,x0,initial_y)[0],12),
              'x(t=5)=',round(exact(5,x0,initial_y)[0],12))
    xlow=exact(.5,x0,ys[0])[0]
    xhigh=exact(.5,x0,ys[1])[0]
    assert xhigh-xlow>.25
    print('PASS smooth exact ODE-vs-independent numerical dynamics')
    print('NEG: no single function F(x=.5) can produce both initial'
          ' response derivatives -0.4 and +0.4')
    print('A richer present (x,y) makes both histories physical and causal'
          ' without claiming a literal past is an existing container.')
    print('LIMIT: continuous comparison dynamics, positive couplings,'
          ' physically meaningful x,y and clock imported.')
if __name__=='__main__':main()
