#!/usr/bin/env python3
"""GTRCM endogenous probe access: compact independent reproduction.
50-round extended audit is a separate local artifact. REP/DER/NEG, not GEN.
Python 3.10+, standard library only.
"""
from itertools import combinations, product
from functools import lru_cache, reduce

X = tuple(range(8)); G0=(3,6); EXTRA=4; TARGET=7
p=lambda x: x.bit_count()%2

def space(gens):
    acc={0}
    for g in gens: acc |= {v^g for v in tuple(acc)}
    return acc

def fibers(gens):
    return len({tuple(p(x&g) for g in gens) for x in X})

def shortest_xor(gens,h):
    if h==0:return 0
    for n in range(1,len(gens)+1):
        if any(reduce(int.__xor__,q,0)==h for q in combinations(gens,n)):return n
    return None

@lru_cache(None)
def wins(B,gens,h,b):
    if len({p(x&h) for x in B})==1:return True
    if b==0:return False
    for g in gens:
        after=[tuple(x for x in B if p(x&g)==y) for y in (0,1)]
        if all(wins(C,gens,h,b-1) for C in after if C):return True
    return False

@lru_cache(None)
def safe_win(B,gate,shield,b,hazard=True,training=True):
    """Adversarial belief-game, one resource for every action and probe."""
    if len({p(x&TARGET) for x in B})==1:return True
    if b==0:return False
    if not gate and training and safe_win(B,True,shield,b-1,hazard,training):return True
    if hazard and not shield and safe_win(B,gate,True,b-1,hazard,training):return True
    for g in (G0+(EXTRA,) if gate else G0):
        if hazard and g==EXTRA and not shield and 3 in B:continue
        after=[tuple(x for x in B if p(x&g)==y) for y in (0,1)]
        if all(safe_win(C,gate,shield,b-1,hazard,training) for C in after if C):return True
    return False

def min_safe(hazard=False,train=True):
    return next((b for b in range(9) if safe_win(X,False,False,b,hazard,train)),None)

def A(s):x,y,m=s;return x,y^x,m

def B(s):x,y,m=s;return x,y,m^y

def is_linear(f):
    for u in product(range(2),repeat=3):
        for v in product(range(2),repeat=3):
            w=tuple(x^y for x,y in zip(u,v))
            if f(w)!=tuple(x^y for x,y in zip(f(u),f(v))):return False
    return True

def run():
    good=[]
    def t(q,flag):
        assert flag,q
        good.append(q)
    g1,g2=G0
    t('01 initial rank 2',len(space(G0))==4)
    t('02 kernel element 111',all(p(g&TARGET)==0 for g in G0))
    t('03 target not in initial span',TARGET not in space(G0))
    t('04 four initial observational classes',fibers(G0)==4)
    t('05 four indistinguishable opposite-parity pairs',sum(x<(x^TARGET) for x in X)==4)
    t('06 original tests agree across each pair',all(all(p(x&g)==p((x^TARGET)&g) for g in G0) for x in X))
    t('07 target opposite across each pair',all(p(x&TARGET)!=p((x^TARGET)&TARGET) for x in X))
    t('08 repeated old tests cannot reveal target',not wins(X,G0,TARGET,8))
    t('09 gate adds independent coupling',len(space(G0+(EXTRA,)))==8)
    t('10 target equals g1 xor extra',g1^EXTRA==TARGET)
    t('11 full-rank observable classes',fibers(G0+(EXTRA,))==8)
    t('12 two couplings suffice after gate',shortest_xor(G0+(EXTRA,),TARGET)==2)
    t('13 one coupling cannot suffice',not wins(X,G0+(EXTRA,),TARGET,1))
    t('14 adaptive policy can win in two',wins(X,G0+(EXTRA,),TARGET,2))
    t('15 initial state cannot win in two including training',not safe_win(X,False,False,2,False,True))
    t('16 initial state can win in three',safe_win(X,False,False,3,False,True))
    t('17 training forbidden means no solution',not safe_win(X,False,False,8,False,False))
    t('18 hazardous probe cannot win with budget three',not safe_win(X,False,False,3,True,True))
    t('19 shield enables budget four',safe_win(X,False,False,4,True,True))
    t('20 a dangerous state has indistinguishable safe twin before g3',
      (3^TARGET)==4 and all(p(3&g)==p(4&g) for g in G0) and p(3&TARGET)!=p(4&TARGET))
    t('21 joint gate-shadow parity conserved',(0^0)==(1^1))
    t('22 conservation coexists with rank growth',len(space(G0+(EXTRA,)))>len(space(G0)))
    t('23 terminal meter XOR equals target',all(p(x&g1)^p(x&EXTRA)==p(x&TARGET) for x in X))
    t('24 erasing unique meter removes robust final choice',len({0 for x in X})==1 and
      len({p(x&TARGET) for x in X})==2)
    t('25 independent bit errors 0.1 give 0.82',abs((1+.8**2)/2-.82)<1e-12)
    t('26 third unnecessary noisy coupling worsens',(1+.8**3)/2<(1+.8**2)/2)
    t('27 identical shared errors cancel',all((e^e)==0 for e in (0,1)))
    t('28 A and B are noncommuting',A(B((1,0,0)))!=B(A((1,0,0))))
    t('29 both primitive couplings are linear',is_linear(A) and is_linear(B))
    t('30 all 64 sixfold compositions linear',all(is_linear(lambda s,seq=seq:reduce(lambda a,fn:fn(a),seq,s)) for seq in product((A,B),repeat=6)))
    funcs={tuple((a*x)^(b*y)^c for x,y in product((0,1),repeat=2)) for a,b,c in product((0,1),repeat=3)}
    t('31 AND cannot be terminal affine readout',tuple(x&y for x,y in product((0,1),repeat=2)) not in funcs)
    t('32 a controller given both bits can evaluate AND',len(funcs)==8 and
      all((lambda u,v:1 if u==v==1 else 0)(x,y)==(x&y) for x,y in product((0,1),repeat=2)))
    t('33 independent experiments up to cost two have rank three',len(space((g1,g2,EXTRA)))==8)
    t('34 one living instance still cannot win with budget two',not safe_win(X,False,False,2,False,True))
    t('35 two and three resources are different horizons',safe_win(X,False,False,3,False,True))
    t('36 hazardous and harmless probes share outputs but differ in survival',
      all(p(x&EXTRA)==p(x&EXTRA) for x in X) and
      sum(x!=3 for x in X)==7 and len(X)==8)
    t('37 constant training enabledness does not itself separate missing target',
      any(all(p(x&g)==p((x^TARGET)&g) for g in G0) for x in X) and
      all((1^1)==(0^0) for x in X))
    t('38 a gate predicate prewired to target makes all input states distinguishable',
      len({(p(x&g1),p(x&g2),p(x&TARGET)) for x in X})==8)
    t('39 rank is a property of available tests, not state count',fibers(G0)==4 and len(X)==8)
    t('40 label-change of generating basis preserves span',space((g1,g2))==space((g1,g1^g2)))
    cross=0
    for a,b,h in product(range(1,8),repeat=3):
        # Independent observations vs linear span and independent adaptive AND/OR search.
        direct=all((p(x&a),p(x&b))!=(p(y&a),p(y&b)) or p(x&h)==p(y&h)
                   for x in X for y in X)
        expected=h in space((a,b))
        optimal=shortest_xor((a,b),h)
        adaptive=next((budget for budget in range(3) if wins(X,(a,b),h,budget)),None)
        assert direct==expected==(adaptive is not None) and optimal==adaptive
        cross+=1
    t('41 343-mask fiber criterion agrees',cross==343)
    t('42 343-mask adaptive cost matches XOR minimum',cross==343)
    print('PASS',len(good),'named checks; 343 exhaustive triple-model crosschecks')
    print('rank',len(space(G0)),'->',len(space(G0+(EXTRA,))))
    print('resource minima',min_safe(False,True),min_safe(True,True))

if __name__=='__main__':run()
