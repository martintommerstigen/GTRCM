"""Detached routing and continuation tests. Never write production state."""
import collections,hashlib,json,os,socket,sys,tempfile,threading,time
from pathlib import Path
from unittest.mock import patch
LAB=Path(__file__).resolve().parent
G=Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'
sys.path[:0]=[str(LAB/'src'),str(G),str(G.parent/'spread')]
from greg_population import Layout,partition,make_partition,preflight,MANIFEST,from_partition
import greg_learn_checkpoint as cp
import greg_whole as whole
import greg_contact_device as contact
import greg_relation_observer as relation
from greg_relation_checkpoint import WIRE
from greg_inquiry_peers import Peers
from greg_cv_peers import AcousticPeers
P,Q=2500,5000
def check_fail(f):
    try:f()
    except (ValueError,TypeError):return
    raise AssertionError('invalid input accepted')
def pairs():
    xs=[socket.socketpair(socket.AF_UNIX,socket.SOCK_DGRAM) for _ in range(7)]
    for p in xs:
        for s in p:s.setblocking(False)
    return xs
def recv_all(s):
    out=[]
    while True:
        try:out.append(s.recv(262144))
        except BlockingIOError:return out
def monitor_contact(layout,root,workers):
    pairs_=pairs();stop=threading.Event()
    class FakeDevice:
        def __init__(self,n,generations):assert n==Q and generations==(P,Q)
        def step(self,rows):
            out=[]
            for row in rows:
                w,seq,*_=contact.EVENT.unpack(row);r=list(contact.RESULT.unpack(bytes(contact.RESULT.size)))
                r[0]=w;r[1]=seq;r[22]=1;out.append(tuple(r))
            return out
    class Guard:
        def ok(self):return True
    with patch.object(contact,'Device',FakeDevice),patch('greg_heat_reader.shared',lambda:Guard()):
        t=threading.Thread(target=contact.monitor,args=([p[1] for p in pairs_],stop,root/'contact-test.json',Q),kwargs={'layout':layout});t.start()
        try:
            # Send deliberately wrong group then correct group: invalid sender must not advance sequence.
            for w in workers:
                g=layout.owner[w];row=contact.EVENT.pack(w,1,*([0.]*154))
                pairs_[(g+1)%7][0].send(row);pairs_[g][0].send(row)
            result=set();deadline=time.monotonic()+5
            while len(result)<len(workers) and time.monotonic()<deadline:
                for g,p in enumerate(pairs_):
                    for blob in recv_all(p[0]):
                        for r in contact.RESULT.iter_unpack(blob):
                            assert layout.owns(g,r[0]);result.add(r[0])
                time.sleep(.01)
            assert result==set(workers),result
        finally:stop.set();t.join(5)
        assert not t.is_alive()
    report=json.loads((root/'contact-test.json').read_text())
    assert report['invalid_sequence']==len(workers) and report['delivered_results']==len(workers),report
    for p in pairs_:
        for s in p:s.close()
    return len(result)
def monitor_relation(layout,root,workers):
    x,y=socket.socketpair(socket.AF_UNIX,socket.SOCK_DGRAM);x.setblocking(False);y.setblocking(False)
    ps=pairs();stop=threading.Event()
    def collect(packet):
        offers=[(row[0],row[1],1.,1) for row in WIRE.iter_unpack(packet)]
        return dict(encounters=len(offers),waves=1,comparable=0),offers
    with patch.object(relation,'collect',collect):
        t=threading.Thread(target=relation.monitor,args=(x,stop,root/'relation-test.json',ps,Q),kwargs={'layout':layout});t.start()
        try:
            y.send(b''.join(WIRE.pack(w,1,1,1,*([0]*6),-1,0) for w in workers))
            seen=set();deadline=time.monotonic()+5
            while len(seen)<len(workers) and time.monotonic()<deadline:
                for g,p in enumerate(ps):
                    for blob in recv_all(p[0]):
                        name,rows=json.loads(blob);assert name=='relation_attention'
                        for w,seq,bonus,via in rows:assert layout.owns(g,w);seen.add(w)
                time.sleep(.01)
            assert seen==set(workers),seen
        finally:stop.set();t.join(5)
        assert not t.is_alive()
    x.close();y.close()
    for p in ps:
        for s in p:s.close()
    return len(seen)
def run():
    pid=int(sys.argv[1]);args=Path(f'/proc/{pid}/cmdline').read_bytes().decode().split('\0')
    assert int(args[args.index('--initial')+1])==P
    live=Path(args[args.index('--learn-state')+1])
    old=preflight(live,P);new=old.grow(Q);naive=Layout.balanced(Q)
    assert new.owner[:P]==old.owner
    assert len(new.owner)==Q and len(set(w for m in new.groups for w in m))==Q
    assert new.grow(7500).owner[:Q]==new.owner
    assert new.grow(5001).owner[:Q]==new.owner
    check_fail(lambda:Layout.make(3,[[(0,2)],[(1,3)]]))
    check_fail(lambda:Layout.make(3,[[(0,1)],[(2,3)]]))
    check_fail(lambda:Layout.make(3,[[(0,4)]]))
    check_fail(lambda:Layout.make(3,[[(0,True)],[(1,3)]]))
    with tempfile.TemporaryDirectory(prefix='greg-membership-',dir=LAB) as td:
        root=Path(td);legacy=root/'legacy';legacy.mkdir();expanded=root/'expanded';expanded.mkdir()
        count=0;sanitized=0;serialized_delta=0;old_empty=0;workers=[];sample_hashes=[]
        for g,m in enumerate(old.groups):
            src=live/f'group-{g}.json';obj=partition(src,m)
            # use one verified atomic observation of each live group, not a globally synchronized snapshot.
            sample_hashes.append(hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest())
            (legacy/src.name).write_text(json.dumps(obj,separators=(',',':')))
            (expanded/src.name).write_text(json.dumps(make_partition(new.groups[g],obj['workers']),separators=(',',':')))
            count+=len(obj['workers']);assert obj['workers']==partition(expanded/src.name,new.groups[g])['workers']
            # Compare new code against its legacy range entry point, including normal sanitizing.
            previous=cp.restore(legacy,g,*m.ranges[0]);restored=cp.restore(expanded,g,new.groups[g],None)
            assert previous==restored
            sanitized+=sum(previous[int(w)]!=v for w,v in obj['workers'].items())
            serialized_delta+=sum(json.dumps(previous[int(w)],sort_keys=True)!=json.dumps(v,sort_keys=True) for w,v in obj["workers"].items())
            old_empty+=sum(not v for v in previous.values())
            workers.extend([m.ranges[0][0],new.groups[g].ranges[-1][0]])
        assert count==P,count
        check_fail(lambda:preflight(expanded,Q))
        (expanded/MANIFEST).write_text(json.dumps(new.record()))
        assert preflight(expanded,Q)==new
        # Wrong range/identity must fail rather than produce blank workers.
        path=expanded/'group-0.json';saved=path.read_bytes();obj=json.loads(saved)
        obj['workers'][str(new.groups[1].ranges[-1][0])]={};path.write_text(json.dumps(obj))
        check_fail(lambda:preflight(expanded,Q));path.write_bytes(saved)
        assert preflight(expanded,Q)==new
        # Body lookup and actual checkpoint save, including an appended empty worker.
        for w in workers:
            g,row=whole.read_worker(w,expanded);assert g==new.owner[w]
            if w>=P:assert row=={}
        # Ordinary save must not silently discard prior rows with retained fields.
        g=0;m=new.groups[g];before=cp.restore(expanded,g,m,None)
        w=m.ranges[-1][0]
        # A copy is used ONLY to exercise the serialization path, not as inherited learning.
        exemplar=next(v for v in before.values() if v)
        before[w]=exemplar
        cp.save(expanded,g,m,None,before)
        assert cp.restore(expanded,g,m,None)=={k:v for k,v in before.items() if v}
        # Verify actual physical-body inbox routing and exactly-once receipt, not only lookup.
        state={};stats=collections.Counter();seen=[]
        for w in workers:
            token=f"{w:08x}"
            whole.write_inbox(root/whole.INBOX/f"{w}-{token}.json",w,token,None,[{"n":1,"revised":True}],final=True)
        for g,m in enumerate(new.groups):
            def state_for(w):
                assert new.owns(g,w)
                return state.setdefault(w,{})
            done=whole.absorb(root,m,None,state_for,lambda *args:seen.append(args),stats)
            assert len(done)==2
            whole.finish(done,stats)
        assert set(state)==set(workers) and stats['worker_whole_inbox_finished']==len(workers)
        from greg_etterrom import Host
        room=root/'room';room.mkdir();host=Host(room)
        for w in workers:
            g=new.owner[w];ticket=w+1;host.offer=(g,ticket,ticket+100,None)
            request=dict(id=ticket,worker=w,kind='look',i=4,d=1)
            assert host.action((g+1)%7,request,ticket,Q,7,layout=new) is None
            assert host.action(g,request,ticket,Q,7,layout=new)['worker']==w
        Peers(expanded).refresh()
        AcousticPeers().update(0,partition(expanded/'group-0.json',new.groups[0]))
        count_contact=monitor_contact(new,root,workers)
        count_relation=monitor_relation(new,root,workers)
        print(json.dumps(dict(population_old=P,population_candidate=Q,naive_relocated=sum(a!=b for a,b in zip(old.owner,naive.owner)),explicit_relocated=sum(a!=b for a,b in zip(old.owner,new.owner)),group_sizes=[len(m) for m in new.groups],retained_raw_rows=count,ordinary_restore_python_representation_diff_rows=sanitized,ordinary_restore_json_diff_rows=serialized_delta,body_inbox_routes=len(state),etterroom_routes=len(workers),ordinary_restore_empty_rows=old_empty,body_lookup=len(workers),contact_routes=count_contact,contact_wrong_group_rejected=count_contact,relation_routes=count_relation,checkpoint_sha256=sample_hashes,live_pid=pid,limits='monitor devices simulated; detached real checkpoint read; no live restart'),sort_keys=True))
if __name__=='__main__':run()

