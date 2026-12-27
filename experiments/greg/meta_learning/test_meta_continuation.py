"""Fifth pass: preserve the candidate AND its learned operative mobility.
This tests state contents, not atomic persistence (G89 supplies that separately).
Reject unknown model family, not silently restore a heavy-tail model as Gaussian.
"""
import json
import numpy as np
from meta_mobility import Bank
from robust import RobustBank

class Four(RobustBank):
    def __init__(self):Bank.__init__(self,sigmas=(.08,.15,.3,.6,1.2),k=4)

class Learner:
    def __init__(self):
        self.bank=Four(); self.w=np.zeros(2);self.P=np.eye(2)*5
    def step(self,event,x,y):
        x=np.array(x);v=np.r_[x[0],-x[0],0.,self.w@x]
        pred=self.bank.predict(event,v);self.bank.observe(event,y)
        if y is not None:
            u=self.P@x;g=u/(.98+x@u)
            self.w+=g*(y-self.w@x);self.P=(self.P-np.outer(g,u))/.98
        return pred
    def state(self):
        return dict(schema=1,model="student_t4+rls2",forget=.98,mixture=self.bank.state(),
                    w=self.w.tolist(),P=self.P.tolist())
    @classmethod
    def restore(cls,s):
        if s.get("schema")!=1 or s.get("model")!="student_t4+rls2" or s.get("forget")!=.98:
            raise ValueError("incompatible state")
        q=cls(); a=s["mixture"]
        if a["rho"]!=q.bank.rho.tolist() or a["sigma"]!=q.bank.sigma.tolist() or a["k"]!=4 or a["share"]!=q.bank.share:
            raise ValueError("changed candidate family")
        q.bank.w=np.asarray(a["w"]);q.bank.p=np.asarray(a["p"]);q.bank.last=a["last"]
        q.w=np.asarray(s["w"]);q.P=np.asarray(s["P"])
        for v,shape in [(q.bank.w,(25,)),(q.bank.p,(25,4)),(q.w,(2,)),(q.P,(2,2))]:
            if v.shape!=shape or not np.isfinite(v).all(): raise ValueError("bad state")
        return q

if __name__=="__main__":
    rng=np.random.default_rng(300);x=rng.normal(size=(600,2));y=x[:,0]+rng.normal(0,.12,len(x));y[200:400]+=-.5*x[200:400,0]+.8*x[200:400,1]
    a=Learner()
    for i in range(290):a.step(i,x[i],y[i])
    s=json.loads(json.dumps(a.state()));b=Learner.restore(s)
    bad=dict(s,model="gaussian")
    try:Learner.restore(bad)
    except ValueError:pass
    else:raise AssertionError("wrong family")
    maxdiff=0.
    for i in range(290,len(x)):
        v=y[i] if i%19 else None
        maxdiff=max(maxdiff,abs(a.step(i,x[i],v)-b.step(i,x[i],v)))
    assert maxdiff==0 and a.state()==b.state()
    print(json.dumps(dict(passed=True,steps_after_restore=310,max_prediction_difference=maxdiff,state_exact=True,unknown_outcomes_skipped=True)))
