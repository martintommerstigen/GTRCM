from pathlib import Path
p=Path(__file__).parent/'native_worker.py'
s=p.read_text()
def edit(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
edit('from native_transfer import Transfer,loss as transfer_loss','from native_transfer import Transfer,loss as transfer_loss\nfrom native_peers import Relation')
edit('        self.transfer=Transfer(transfer)','        self.transfer=Transfer(transfer)\n        self.peer=None\n        self.peer_relation=Relation()')
edit('            else:self.count["own_not_replayed"]+=1','            else:self.count["worker_route_not_replayed" if self.peer else "own_not_replayed"]+=1')
edit('        trial=self.cell.choose([inquiry.Offer("omen-native",k) for k in offered])','''        order=list(offered);peer_preview={}
        if self.peer is not None:
            order,peer_preview=self.peer_relation.order(offered,self.geometry.rows,self.peer.geometry.rows)
        # The same local Cell chooses. A peer can alter equal-access inquiry
        # order, never take over an open inquiry or invent an affordance.
        baseline=min(offered,key=lambda k:len(self.cell.trace.get(k,()))) if not self.cell.open else None
        trial=self.cell.choose([inquiry.Offer("omen-native",k) for k in order])''')
edit('            self.learn(k,legacy,y,forecast)\n            self.admitted(a)','''            self.learn(k,legacy,y,forecast)
            if k in peer_preview:
                if self.peer_relation.encounter(k,peer_preview[k],y):
                    self.count["peer_compared"]+=1
                if peer_preview[k][2]>0 and trial.mode=="contact":
                    self.count["peer_contact_available"]+=1
                    if baseline is not None and k!=baseline:self.count["peer_inquiry_changed"]+=1
            self.admitted(a)''')
edit('def status(b,active):\n    atomic(STATUS,{','''# Both links and the second cell's native field are one current checkpoint.
# The existing 709 file stays in its old schema, including rollback support.
PEER_ID=710
PEER_FIELD=BASE/"state"/"native-peer-710.json"
def peer_restore(b,whole,cell,path):
    whole.restore_cell(cell)
    if not path.exists():
        peer=Bridge(whole,cell)
    else:
        if path.stat().st_size>8_000_000:raise ValueError("peer field size")
        v=json.loads(path.read_text())
        if (v.get("version")!=1 or v.get("workers")!=[709,PEER_ID] or type(v.get("seq")) is not int or v["seq"]<0
            or type(v.get("seq709")) is not int or v["seq709"]<0 or v["seq709"]>b.cell.seq):raise ValueError("peer field")
        seen=v["native_cursor"]
        if seen is not None:
            if not isinstance(seen,list) or len(seen)!=2:raise ValueError("peer cursor")
            cursor({"epoch":seen[0],"seq":seen[1]})
        cell.seq=max(cell.seq,v["seq"])
        peer=Bridge(whole,cell,v["native_meta"],seen,v["native_geometry"],v["native_order"],v["native_transfer"])
        b.peer_relation=Relation(v["relation709"]);peer.peer_relation=Relation(v["relation710"])
    b.peer=peer;peer.peer=b
    return peer

def peer_save(b,path):
    x=b.peer
    if x is None:raise ValueError("missing peer")
    atomic(path,{"version":1,"workers":[709,PEER_ID],"seq709":b.cell.seq,"seq":x.cell.seq,
        "native_meta":x.native.dump(),"native_geometry":x.geometry.dump(),
        "native_cursor":list(x.seen) if x.seen else None,"native_order":x.order,"native_transfer":x.transfer.dump(),
        "relation709":b.peer_relation.dump(),"relation710":x.peer_relation.dump()})
    x.dirty=False

def peer_summary(b):
    x=b.peer
    if x is None:return {}
    def evidence(z):
        return {k:[round(r[0],6),round(r[1],6),r[3]] for k,r in z.peer_relation.state.items()}
    return {"worker":PEER_ID,"seq":x.cell.seq,"session":x.whole.session,"geometry_rows":len(x.geometry.rows),
            "counts":dict(x.count),"relation709":evidence(b),"relation710":evidence(x)}

def status(b,active):
    atomic(STATUS,{''')
edit('"transfer_supported":sum(e[3] and e[0]>0 for e in b.transfer.st.values())})','"transfer_supported":sum(e[3] and e[0]>0 for e in b.transfer.st.values()),"native_peer":peer_summary(b)})')
edit('    b=restore(whole,cell,FIELD)\n    out=','''    b=restore(whole,cell,FIELD)
    pg,pw=read_worker(PEER_ID)
    if pg is None or not pw:raise RuntimeError("live peer worker unavailable")
    peer=peer_restore(b,Whole(PEER_ID),inquiry.Cell(PEER_ID),PEER_FIELD)
    out=''')
edit('    def witness(r):\n        # Timestamp is reception by the existing worker, not implied instant of motor act.\n        atomic(out,{"v":1,"at_ns":time.time_ns(),"receipt":r})\n    b.witness=witness','''    def witness(w,r):
        # Worker attribution is local to this single writer, not a claim
        # that the kernel socket independently distinguishes the two cells.
        v={"v":1,"at_ns":time.time_ns(),"receipt":r}
        if r["origin"]=="worker_route":v["local_worker"]=w
        atomic(out,v)
    b.witness=lambda r:witness(709,r)
    peer.witness=lambda r:witness(PEER_ID,r)''')
edit('            b.observe(req({"op":"native_view"}));break','            v=req({"op":"native_view"});b.observe(v);peer.observe(v);break')
edit('    save(b,FIELD);status(b,True)','    save(b,FIELD);peer_save(b,PEER_FIELD);status(b,True)')
edit('    portion=0\n    print','    portion=0;turn=0\n    print')
edit('            before=b.count["own_contact"]+b.count["other_local_witness"]\n            try:b.once(req)\n            except (Unavailable,ValueError,OSError,KeyError,TypeError):b.count["unavailable"]+=1\n            after=b.count["own_contact"]+b.count["other_local_witness"]','''            # A bounded pair shares the existing transport budget. This is
            # a pilot access scheduler, not an endogenous biological cycle.
            x=(b,peer)[turn];turn=1-turn
            before=x.count["own_contact"]+x.count["other_local_witness"]
            try:x.once(req)
            except (Unavailable,ValueError,OSError,KeyError,TypeError):x.count["unavailable"]+=1
            after=x.count["own_contact"]+x.count["other_local_witness"]''')
edit('                save(b,FIELD);portion=0','                save(b,FIELD);peer_save(b,PEER_FIELD);portion=0')
edit('        if b.dirty:save(b,FIELD)\n        status(b,False)','        if b.dirty or peer.dirty:\n            save(b,FIELD);peer_save(b,PEER_FIELD)\n        status(b,False)')
p.write_text(s)
