from functools import lru_cache
from itertools import product
from collections import Counter

@lru_cache(None)
def shapes(n):
    if n == 1: return (None,)
    return tuple((p,q) for k in range(1,n) for p in shapes(k) for q in shapes(n-k))

def fill(shape, v):
    if shape is None: return next(v)
    return tuple(fill(t,v) for t in shape)

def code(t):
    if isinstance(t,int): return [('push',t)]
    return code(t[0])+code(t[1])+[('join',None)]

def eval_value(t):
    if isinstance(t,int): return t
    return eval_value(t[0]) ^ eval_value(t[1])

def size(t):
    if t is None: return 0
    return 1+size(t[0])+size(t[1])

def defect_count(t):
    if t is None: return 0
    return size(t[1])+defect_count(t[0])+defect_count(t[1])

def execute(t,h,bits,compensate):
    bits=list(bits)
    for instr,i in code(t):
        if instr=='push':
            bits.insert(0,h^i)
        else:
            y,x,*tail=bits
            val=(h^x)^(h^y)
            h^=1
            bits=[h^val]+([b^1 for b in tail] if compensate else tail)
    return h,tuple(b^h for b in bits)

prefixes=[p for n in range(4) for p in product((0,1),repeat=n)]
counts=Counter()
bad_shapes=Counter()
total_shapes=Counter()
for n in range(1,7):
    for shape in shapes(n):
        total_shapes[n]+=1
        N=size(shape)
        d=defect_count(shape)%2
        bad_shapes[n]+=d
        for vals in product((0,1),repeat=n):
            t=fill(shape,iter(vals))
            correct=eval_value(t)
            counts['tree_assignments']+=1
            for h,prefix in product((0,1),prefixes):
                bits=tuple(h^b for b in prefix)
                for comp in (False,True):
                    newh,out=execute(t,h,bits,comp)
                    expected=(correct,)+prefix if comp else (correct^d,)+tuple(b^(N%2) for b in prefix)
                    assert newh==h^(N%2)
                    assert out==expected
                    counts['full_state_comparisons']+=1
                    if not comp:
                        counts['uncompensated_wrong_value']+=out[0]!=correct
                        counts['uncompensated_changed_prefix']+=out[1:]!=prefix
                        counts['uncompensated_correct_value_changed_prefix']+=out[0]==correct and out[1:]!=prefix
print(dict(counts))
print('BAD_SHAPES_BY_LEAVES',[(n,bad_shapes[n],total_shapes[n]) for n in range(1,7)])
print('PASS')
