"""Compatibility probe: existing Greg Cell chooses bounded native contacts.
Not worker 709, not a copy of Greg's operative state, no writes to his core.
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path
from contact import Contact
from field import Field,ACTIONS

def run(source):
    sys.path.insert(0,str(source))
    from cell_inquiry import Cell,Offer
    cell=Cell(-1) # deliberately not any existing worker
    field=Field()
    outcomes={}
    with tempfile.TemporaryDirectory() as td:
        c=Contact(Path(td)/"contact")
        try:
            for _ in range(64):
                x=c.measure()
                offers=[Offer("omen-native",a) for a in sorted(ACTIONS)]
                trial=cell.choose(offers)
                assert trial is not None and trial.contact in ACTIONS
                r=c.operate(trial.contact)
                y=int(r["accepted"])
                assert cell.receive(trial,"observed",y)
                field.adapt(trial.contact,x,y)
                outcomes.setdefault(trial.contact,{})
                key="accepted" if y else r["errno"]
                outcomes[trial.contact][key]=outcomes[trial.contact].get(key,0)+1
                # Reuse the existing contact code's examine/set-aside behavior,
                # not a new action selector. No persisted cell trace in the probe.
                if trial.mode=="examine":cell.set_aside(trial.contact)
            assert sum(field.updates.values())==64
            assert sum(1 for a,counts in outcomes.items() if len(counts)>1)>=1
            return {"real_outcomes":outcomes,"trials":cell.seq,
                    "same_cell_interface":True,"worker_state_touched":False,
                    "note":"Existing choice implementation, isolated new Cell; not Greg's live action."}
        finally:c.close()
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--greg-source",type=Path,required=True)
    print(json.dumps(run(p.parse_args().greg_source),sort_keys=True))

