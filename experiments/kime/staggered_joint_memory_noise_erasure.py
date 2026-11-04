#!/usr/bin/env python3
"""Kime R85. Egil R59 n-way asynchronous joint-record signature under
INDEPENDENT per-sensor flips and erasure. Full, source-correct result:

Base CTMC (Kime R37, Egil R59) n bits, init x0=0, event rates
k_sigma(S)=1+sigma delta (-1)^|S|. Staggered read times t_i.
For proper nonempty A: E chi_A = exp(-2^n max_{i in A}t_i).
For A=N: C_sigma=exp(-2^n t_last + sigma 2^n delta t_first).

Thus the *only* different Walsh coefficient between joint distributions
is the n-body parity C_+ - C_-. Joint TV=abs(C_+-C_-)/2.

Each independently stored register is retained with probability s_i
and when retained flipped with probability eps_i. The full recorded
distribution on alphabet {0,1,ERASE} obeys EXACTLY
TV_after = TV_before * product_i [s_i*abs(1-2*eps_i)].
All proper marginals remain identical for sigma +/-.
When ANY register is always erased or fully randomized, all
post-access differences disappear; that does NOT undo prior P1a events.

With equal prior over two candidate laws, optimal single-run Bayes
success = (1+TV)/2. For iid repeat runs, a PARITY-only Hoeffding
decision with midpoint threshold has per-law error <= exp(-N*gap²/8)
where gap = |C_+-C_-|*prod_i abs(1-2eps_i), with no erasure.
Thus N>=8 log(1/alpha)/gap² is a sufficient (loose) guarantee.
This is not a universal information-theory sample complexity lower
bound; it is one explicit strategy and assumes iid prepared trials.

Known Fourier-Walsh convolution / data processing. No P0-generated
physical stochasticity, sensors, erasure, times or JA law.
"""
from itertools import product
from math import exp,sinh,log,isclose
from collections import defaultdict

ERASE=2

def allmask(n):return (1<<n)-1

def walsh_moment(n,sgn,times,mask,delta=.5):
    if mask==0:return 1.
    k=(1<<n)
    if mask!=allmask(n):
        return exp(-k*max(times[j] for j in range(n) if mask>>j&1))
    return exp(-k*max(times)+sgn*k*delta*min(times))

def base_probabilities(n,sign,times,delta=.5):
    p={}
    for x in range(1<<n):
        p[x]=sum(((-1 if (x&mask).bit_count()%2 else 1) *
                  walsh_moment(n,sign,times,mask,delta))
                 for mask in range(1<<n))/(1<<n)
    assert min(p.values())>-1e-12,(n,times,min(p.values()))
    assert isclose(sum(p.values()),1,abs_tol=1e-12)
    return p

def tv(a,b):
    return .5*sum(abs(a.get(k,0.)-b.get(k,0.))
                  for k in set(a)|set(b))

def noisy(p,n,survival,eps):
    q=defaultdict(float)
    for x,weight in p.items():
        for obs in product((0,1,ERASE),repeat=n):
            prob=weight
            for i,yi in enumerate(obs):
                xi=(x>>i)&1
                if yi==ERASE:
                    prob*=1-survival[i]
                else:
                    prob*=survival[i]*(1-eps[i] if yi==xi else eps[i])
            q[obs]+=prob
    assert isclose(sum(q.values()),1,rel_tol=1e-12,abs_tol=1e-12)
    return q

def projected(a,subset,n):
    r=defaultdict(float)
    for obs,p in a.items():
        r[tuple(obs[i] for i in range(n) if subset>>i&1)]+=p
    return r

def run(n,times,survival,eps):
    p=base_probabilities(n,1,times)
    q=base_probabilities(n,-1,times)
    root=exp(-(1<<n)*max(times))*sinh((1<<n)*.5*min(times))
    assert isclose(tv(p,q),root,rel_tol=5e-12,abs_tol=2e-14)
    pn=noisy(p,n,survival,eps)
    qn=noisy(q,n,survival,eps)
    measured=tv(pn,qn)
    predict=root
    for s,e in zip(survival,eps):predict*=s*abs(1-2*e)
    assert isclose(measured,predict,rel_tol=1e-10,abs_tol=1e-12),(measured,predict)
    for subset in range(1,allmask(n)):
        assert tv(projected(pn,subset,n),projected(qn,subset,n))<2e-12
    print('n=',n,'read times=',times,'survival=',survival,'flip=',eps)
    print('  ideal TV=',round(root,12),'observed TV=',round(measured,12),
          'closed-form=',round(predict,12),
          'equal-prior optimal one-trial success=',round((1+measured)/2,12))
    if all(s==1 for s in survival) and all(e<.5 for e in eps) and min(times)>0:
        gap=2*root
        for e in eps:gap*=1-2*e
        N=8*log(1/.05)/gap**2
        print('  conservative iid parity-only runs for per-law error<=.05:',
              int(N)+1)
    return measured

def main():
    n=3;t=(.1,.15,.2)
    baseline=run(n,t,(1,1,1),(0,0,0))
    assert baseline>.08
    cases=[
        ((1,1,1),(.05,.1,.2)),
        ((1,1,1),(.1,.1,.1)),
        ((1,1,1),(.25,.25,.25)),
        ((1,.9,.8),(.05,.1,.2)),
        ((1,1,0),(.05,.1,.2)),
        ((1,1,1),(.05,.5,.2)),
        ((.8,.7,.6),(.05,.1,.2))
    ]
    for s,e in cases:run(n,t,s,e)
    run(4,(.08,.12,.16,.2),(1,.9,.8,.7),(.05,.1,.1,.2))
    run(5,(.05,.075,.1,.125,.15),(1,.95,.9,.85,.8),(.05,.08,.1,.12,.15))
    print('PASS all direct 3^n record probabilities, proper marginals,'
          ' exactly predicted TV and erasure/bitflip attenuation')
    print('CRITICAL P1a: later loss of records does not negate earlier physical individuation.')
    print('LIMIT: independent noise and erasure across sensors assumed; correlated'
          ' measurement errors can mimic the global source signature.')
if __name__=='__main__':main()
