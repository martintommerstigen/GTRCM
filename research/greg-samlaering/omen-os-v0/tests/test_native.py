"""Real kernel outcomes; independent train/test contact instances and unseen nuisance.
No existing Omen user files, sensors or Greg learning state touched.
"""
import json
import math
import random
import tempfile
from pathlib import Path
from contact import Contact
from field import Field,Transition,basis

class Complete:
    def __init__(self):self.f=Field()
    def adapt(self,a,x,y):
        if "atelier" in x:self.f.adapt(a,x,y)
    def predict(self,a,x):return self.f.predict(a,x) if "atelier" in x else None
class Zero:
    def __init__(self):self.f=Field()
    def adapt(self,a,x,y):self.f.adapt(a,{"atelier":0.0}|x,y)
    def predict(self,a,x):return self.f.predict(a,{"atelier":0.0}|x)

def setup(c,rng):
    if c.present():c.operate("remove")
    if rng.randrange(2):c.operate("create")
    while c.operate("drain")["accepted"]:pass
    if rng.randrange(2):
        while c.operate("write")["accepted"]:pass

def run(seed=30122026):
    rng=random.Random(seed)
    fields={"local":Field(),"complete_gate":Complete(),"zero_imputed":Zero()}
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        train=Contact(root/"train");test=Contact(root/"test")
        train_updates=0
        try:
            # Physical state varied independently of the unrelated atelier signal.
            # Atelier signal itself is synthetic (availability control only).
            for i in range(384):
                setup(train,rng);a=rng.choice(("create","write","remove","drain"))
                x=train.measure()
                if i%4==0:x["atelier"]=float(rng.randrange(2))
                y=float(train.operate(a)["accepted"])
                for m in fields.values():m.adapt(a,x,y)
                train_updates+=1
            # Frozen parameters, separate resource, unfamiliar nuisance and
            # explicit removal of an unrelated modality. Evaluate real errno.
            metrics={m:{"correct":0,"covered":0,"brier_sum":0.0} for m in (*fields,"constant")}
            contexts={"all_known":0,"atelier_absent":0}
            for i in range(192):
                setup(test,rng);a=rng.choice(("create","write","remove","drain"))
                x=test.measure()
                if i%3==0:
                    x["atelier"]=float(rng.randrange(2));contexts["all_known"]+=1
                else:contexts["atelier_absent"]+=1
                x["aux"]=rng.random() # not seen in training
                predictions={k:m.predict(a,x) for k,m in fields.items()}|{"constant":0.5}
                y=float(test.operate(a)["accepted"])
                for m,p in predictions.items():
                    if p is None:continue
                    metrics[m]["covered"]+=1
                    metrics[m]["correct"]+=int((p>=0.5)==bool(y))
                    metrics[m]["brier_sum"]+=(y-p)**2
            for z in metrics.values():
                z["accuracy"]=round(z["correct"]/z["covered"],4) if z["covered"] else None
                z["brier"]=round(z.pop("brier_sum")/z["covered"],4) if z["covered"] else None
            f=fields["local"]
            assert not any(k.startswith("atelier") for k in basis({"file_present":0.0}))
            assert f.updates and sum(f.updates.values())==384
            assert sum(fields["complete_gate"].f.updates.values())==96
            assert metrics["local"]["covered"]==192 and metrics["complete_gate"]["covered"]==64
            assert metrics["local"]["accuracy"]>metrics["constant"]["accuracy"]+0.20
            # Restored field has identical operative response without replay data.
            cp=root/"current.json";f.save(cp);restored=Field.load(cp)
            assert restored.export()==f.export()
            for a in ("create","remove","write","drain"):
                x={"file_present":1.0,"pipe_fill":0.0}
                assert restored.predict(a,x)==f.predict(a,x)
            # Corruption refused rather than initialized anew.
            d=json.loads(cp.read_text());d["state"]["rate"]=0.12;cp.write_text(json.dumps(d))
            try:Field.load(cp)
            except ValueError:pass
            else:raise AssertionError("corrupt state accepted")
            # Unobserved target has no update while others remain plastic.
            t=Transition(Field())
            t.receive({"atelier":1,"cpu_busy":0,"memory_available":0.5})
            t.receive({"cpu_busy":0.5,"memory_available":0.4})
            t.receive({"cpu_busy":0.9,"memory_available":0.4})
            assert t.field.updates["next:cpu_busy"]==2
            assert "next:atelier" not in t.field.updates
            # Reappearance cannot bridge an unknown gap.
            t.receive({"atelier":0,"cpu_busy":0.2})
            assert "next:atelier" not in t.field.updates
            t.receive({"atelier":1,"cpu_busy":0.3})
            assert t.field.updates["next:atelier"]==1
            return {"train":train_updates,"metrics":metrics,"contexts":contexts,
                    "checkpoint_equivalence":True,"corruption_refused":True,
                    "unknown_gap_not_fabricated":True,
                    "scope":"Actual confined kernel operations; synthetic nuisance/availability; not Greg behavior."}
        finally:train.close();test.close()
if __name__=="__main__":
    import sys
    print(json.dumps(run(int(sys.argv[1]) if len(sys.argv)>1 else 30122026),sort_keys=True))

