"""Second candidate: a new worker's first actual consequence modulates
its inherited prior. The observed consequence is used once for the local
Field update; comparison is of the two priors, not a synthetic return."""
import tempfile,json
from pathlib import Path
from test_worker_cycles import Field,uniform,mixing,loss,read,learn,q,p_error,actual

def fresh(teacher,y):
    prior=read(teacher);blank=uniform()
    # Existing metaplastic contrast; context determines direction, not age.
    g=max(-6.,min(6.,4*(loss(blank,y+8)-loss(prior,y+8))))
    a=mixing(g);mix=[a*x+(1-a)*z for x,z in zip(prior,blank)]
    f=Field();learn(f,y,mix)
    return f,a
def run():
    with tempfile.TemporaryDirectory() as td:
        p=Path(td);i=0
        def get(cap):
            nonlocal i
            i+=1;return actual(p/str(i),cap)
        first=Field()
        for _ in range(100):learn(first,get(65536))
        results=[]
        for cap in (65536,4096):
            b,wb=fresh(first,get(cap));c,wc=fresh(b,get(cap))
            direct=Field();learn(direct,get(cap))
            truth=get(cap)
            results.append({'capacity':cap,'truth':truth,'B_inherited_weight':wb,'C_inherited_weight':wc,
                            'B_q':q(read(b)),'C_q':q(read(c)),
                            'C_brier':p_error(read(c),truth),
                            'blank_brier':p_error(read(direct),truth)})
        return {'real_contacts':i,'results':results}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
