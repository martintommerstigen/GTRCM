"""Second iteration: observational equivalence, changed activity, and relational
transfer through a shared source. No source labels/latent/intervention flags to Bank.
New seeds 200..205. Measurements are observer-side, not learning objectives.
"""
import numpy as np,copy,json
from ordered_relations import OrderedBank as Bank
def train_pair(bank,a,b,x,y,start=0):
    for i,(v,w) in enumerate(zip(x,y),start):
        bank.contact(a,i,v);bank.contact(b,i,w)
def contingency(seed):
    rng=np.random.default_rng(seed);z=rng.normal(size=400)
    b=Bank();train_pair(b,'a','b',z[:,None],z[:,None])
    c=copy.deepcopy(b);d=copy.deepcopy(b)
    before=float(b.edges[('a','b')].C[0,0]);assert np.array_equal(c.edges[('a','b')].C,d.edges[('a','b')].C)
    act=rng.normal(size=400);external=rng.normal(size=400)
    # Worlds observationally identical during prior activity; new activity is
    # unlabelled to both learners, only its actual following receipt differs.
    train_pair(c,'a','b',act[:,None],act[:,None],400)
    train_pair(d,'a','b',act[:,None],external[:,None],400)
    return dict(before=before,contingent=float(c.edges[('a','b')].C[0,0]),
        independent=float(d.edges[('a','b')].C[0,0]))
def transfer(seed):
    rng=np.random.default_rng(seed);a=rng.normal(size=16);b=rng.normal(size=5);c=rng.normal(size=11)
    z1=rng.normal(size=400);z2=rng.normal(size=400);z3=rng.normal(size=250)
    def sample(z,d):return z[:,None]*d+rng.normal(0,.25,(len(z),len(d)))
    A,B=sample(z1,a),sample(z1,b);B2,C=sample(z2,b),sample(z2,c)
    AT,CT=sample(z3,a),sample(z3,c)
    t=Bank();train_pair(t,'a','b',A,B)
    true=copy.deepcopy(t);yoked=copy.deepcopy(t);reverse=copy.deepcopy(t)
    train_pair(true,'b','c',B2,C,400)
    train_pair(yoked,'b','c',B2,C[rng.permutation(len(C))],400)
    train_pair(reverse,'b','c',B2,-C,400)
    ans={}
    for key,k in [('true',true),('yoked',yoked),('reverse',reverse)]:
        assert k.edges.get(('a','c')) is None or k.edges[('a','c')].count==0
        # Chain is a candidate, never inserted as direct evidence.
        X=np.array([k.sources['a'].project(x) for x in AT])
        Y=np.array([k.sources['c'].project(x) for x in CT])
        chain=k.edges[('a','b')].C@k.edges[('b','c')].C
        # Signed compatibility; standardized cosine of all heldout pairs.
        P=X@chain
        compat=float(np.sum(P*Y)/np.sqrt(np.sum(P*P)*np.sum(Y*Y)))
        energy=float(np.linalg.norm(chain))
        observed=float(np.mean(np.sum(P*Y,axis=1)))
        train_pair(k,'a','c',AT,CT,800)
        direct=k.edges[('a','c')].C
        # Compare direct direction to the untested candidate after new contacts.
        align=float(np.sum(direct*chain)/(np.linalg.norm(direct)*np.linalg.norm(chain)+1e-12))
        ans[key]=dict(chain_compat=compat,chain_strength=energy,paired_transfer=observed,direct_alignment=align,direct_count=k.edges[('a','c')].count)
    return ans
if __name__=='__main__':
    # Predefined criteria on independent seeds:
    # contingent retained >.6 & independent falls to abs<.25 in >=4/6;
    # true transferred compatibility >.7 and strength >2*yoked in >=4/6;
    # reversed link predicts wrong sign (<-.7), later direct link opposes it (<-.7), >=4/6.
    r=[contingency(s) for s in range(300,306)]; t=[transfer(s) for s in range(300,306)]
    c=sum(x['contingent']>.6 and abs(x['independent'])<.25 for x in r)
    p=sum(x['true']['chain_compat']>.7 and x['true']['chain_strength']>2*x['yoked']['chain_strength'] for x in t)
    q=sum(x['reverse']['chain_compat']<-.7 and x['reverse']['direct_alignment']<-.7 for x in t)
    print(json.dumps(dict(contingence={k:float(np.mean([x[k] for x in r])) for k in r[0]},contingence_pass=c,
        transfer={k:{v:float(np.mean([x[k][v] for x in t])) for v in t[0][k]} for k in t[0]},transfer_pass=p,negative_transfer_pass=q,all_pass=min(c,p,q)>=4),indent=2))
