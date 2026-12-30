"""Candidate tests on actual copy of 709's retained state, never live writes."""
import copy,hashlib,json,tempfile
from pathlib import Path
from contact import Contact
from native_protocol import Native,StaleContact,ContactPaused
import native_worker as w

def run():
    original=w.FIELD
    sha=hashlib.sha256(original.read_bytes()).hexdigest()
    before=json.loads(original.read_text())
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);state=root/"operative.json";state.write_bytes(original.read_bytes())
        # Existing Whole and Cell, cloned state only; no inbox attached.
        whole=w.Whole(709,root=None);cell=w.inquiry.Cell(709);whole.restore_cell(cell)
        b=w.restore(whole,cell,state)
        old=copy.deepcopy(whole.meta.dump())
        assert len(old)==4096
        c=Contact(root/"contact")
        try:
            n=Native(c,root/"pause");worker={"worker":True};other={"worker":False}
            def req(m):
                if m["op"]=="native_view":return n.view(worker)
                return n.act(m["action"],worker,m["expected"])
            v=n.view(worker);b.observe(v)
            n.act("create",other)
            b.once(req,own=False)
            assert b.count["other_local_witness"]==1
            b.once(req,own=False)
            assert b.count["other_local_witness"]==1
            # Stale snapshot cannot execute, even if physical state happens
            # to be same; sequence identifies intervening contact.
            v=n.view(worker)
            n.act("create",other) # EEXIST; same physical state
            oldseq=n.seq
            try:n.act("remove",worker,{"epoch":v["epoch"],"seq":v["seq"],"before":v["before"]})
            except StaleContact:pass
            else:raise AssertionError("stale contact executed")
            assert n.seq==oldseq and c.present()==1
            b.once(req,own=False)
            assert b.count["other_local_witness"]==2
            # Exact sender route and pause, no action or update.
            x=n.view(worker)
            try:n.act("remove",other,{"epoch":x["epoch"],"seq":x["seq"],"before":x["before"]})
            except PermissionError:pass
            else:raise AssertionError("other used worker motor")
            n.toggle(True)
            try:n.act("remove",worker,{"epoch":x["epoch"],"seq":x["seq"],"before":x["before"]})
            except ContactPaused:pass
            else:raise AssertionError("pause ignored")
            assert not b.once(req) and n.seq==oldseq
            n.toggle(False)
            for _ in range(64):b.once(req)
            assert b.count["own_contact"]==64
            assert b.count["own_accepted"]>0 and b.count["own_refused"]>0
            # No duplicate own receipt or unrelated row changes.
            b.once(req,own=False)
            assert b.count["other_local_witness"]==2
            assert whole.meta.dump()==old
            w.save(b,state)
            after=json.loads(state.read_text())
            assert after["meta"]==before["meta"] and after["rask"]==before["rask"]
            another=w.Whole(709,root=None);cell2=w.inquiry.Cell(709)
            restored=w.restore(another,cell2,state)
            assert restored.native.dump()==b.native.dump()
            assert restored.seen==b.seen and cell2.seq==cell.seq
            assert another.meta.dump()==old
            # Interrupted observation: only actual latest witness, gap counted.
            n.act("create",other);n.act("remove",other)
            restored.once(req,own=False)
            assert restored.count["unseen_gap"]==1 and restored.count["other_local_witness"]==1
            # New producer lifetime has no retrospective witness.
            n2=Native(c,root/"pause");n2.act("create",other)
            restored.observe(n2.view(worker))
            assert restored.count["other_local_witness"]==1
            out={"legacy_exact":len(old),"native_rows":len(b.native.rows),
                 "counts":dict(b.count),"stale_refused":True,"pause_refused":True,
                 "duplicate_refused":True,"gap_unknown":True,"roundtrip":True}
        finally:c.close()
    # Production may write at stop, but no call in this test writes it.
    assert hashlib.sha256(original.read_bytes()).hexdigest()==sha
    return out
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))

