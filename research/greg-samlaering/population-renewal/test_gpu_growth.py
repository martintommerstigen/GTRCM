"""Compare the next physical operation at 2500 and 5000 from one saved state.
No production writes. Only the population parameter and appended blank rows differ.
The pipe receipts are test stimuli, not asserted live Greg observations."""
import ctypes as C,hashlib,json,os,struct,sys,tempfile,subprocess
from pathlib import Path
import collections
H=Path.home();G=H/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'
NATIVE=H/'claude/hel-greg/omen-os-v0/src'
sys.path[:0]=[str(G),str(G.parent/'spread'),str(NATIVE)]
if os.environ.get('GREG_CANDIDATE_TEST')=='1':sys.path.insert(0,str(Path(__file__).parent/'src'))
from greg_contact_device import Device,EVENT,RESULT
HDR=struct.Struct('<QIIII');P,Q,D=2500,5000,10
def sha(x):return hashlib.sha256(x).hexdigest()
def child(n,root,tag):
    original=(root/'initial.bin').read_bytes()
    magic,ver,p,stride,res=HDR.unpack_from(original)
    assert (ver,p,res)==(2,P,0)
    raw=HDR.pack(magic,ver,n,stride,0)+original[HDR.size:]+bytes((n-P)*D*stride)
    dev=Device(n,(P,n) if n>P else (P,)) if tag.startswith("candidate") else Device(n);dev.receive_handoff(C.create_string_buffer(raw,len(raw)))
    assert dev.handoff().raw==raw
    receipts=(root/'receipts.bin').read_bytes()
    outputs=[]
    for i in range(0,len(receipts),EVENT.size*512):
        rows=[receipts[j:j+EVENT.size] for j in range(i,min(i+EVENT.size*512,len(receipts)),EVENT.size)]
        outputs.extend(RESULT.pack(*r) for r in dev.step(rows))
    (root/f'{tag}-results.bin').write_bytes(b''.join(outputs))
    (root/f'{tag}-old.bin').write_bytes(dev.handoff().raw[HDR.size:HDR.size+P*D*stride])
def run(pid):
    args=Path(f'/proc/{pid}/cmdline').read_bytes().decode().split('\0');root=Path(args[args.index('--learn-state')+1])
    raw=(root/'contact-gpu-field-v2.bin').read_bytes();assert hashlib.sha256(raw[32:]).digest()==raw[:32]
    initial=raw[32:];stride=HDR.unpack_from(initial)[3];assert len(initial)==HDR.size+P*D*stride
    # Actual pipe fill and attempt; encode only the observed change as a test-domain contrast.
    import fcntl
    def sample(cap):
        r,w=os.pipe2(os.O_NONBLOCK)
        try:
            cap=fcntl.fcntl(w,fcntl.F_SETPIPE_SZ,cap)
            half=cap//2;os.write(w,b'\0'*half)
            try:y=int(os.write(w,b'x'*4096)==4096)
            except BlockingIOError:y=0
            import array,termios
            fill=array.array('i',[0]);fcntl.ioctl(r,termios.FIONREAD,fill,True)
            return cap,half,fill[0],y
        finally:os.close(w);os.close(r)
    def packet(w):
        cap,used,after,y=sample(65536 if w%2 else 4096)
        r=[0.]*48;future=[0.]*48
        r[0]=2*cap/65536-1;r[1]=used/cap;future[0]=r[0];future[1]=after/cap
        return EVENT.pack(w,1,*([0.]*48),*r,*future,*([-1.]*9+[float(y)]))
    with tempfile.TemporaryDirectory(prefix='gpu-counterfactual-',dir=Path(__file__).parent) as td:
        lab=Path(td);(lab/'initial.bin').write_bytes(initial)
        (lab/'receipts.bin').write_bytes(b''.join(packet(w) for w in range(P)))
        for n,tag in ((P,"legacy2500"),(Q,"legacy5000"),(P,"candidate2500"),(Q,"candidate5000")):
            env=dict(os.environ,GREG_CANDIDATE_TEST="1" if tag.startswith("candidate") else "0")
            subprocess.run([sys.executable,__file__,'child',str(n),str(lab),tag],env=env,check=True)
        def read(tag,kind):return (lab/f'{tag}-{kind}.bin').read_bytes()
        a,b=[read(tag,'results') for tag in ("legacy2500","legacy5000")]
        aa,bb=[read(tag,'old') for tag in ("legacy2500","legacy5000")]
        assert read("candidate2500","results")==a and read("candidate2500","old")==aa,"candidate base regression"
        assert read("candidate5000","results")==a and read("candidate5000","old")==aa,"blank growth regression"
        print("candidate comparison: exact old results AND operative state, at 2500 and 5000",flush=True)
        diff_out=[w for w in range(P) if a[w*RESULT.size:(w+1)*RESULT.size]!=b[w*RESULT.size:(w+1)*RESULT.size]]
        diff_state=[w for w in range(P) if aa[w*D*stride:(w+1)*D*stride]!=bb[w*D*stride:(w+1)*D*stride]]
        sources_changed=[w for w,(x,y) in enumerate(zip(RESULT.iter_unpack(a),RESULT.iter_unpack(b))) if x[73:93]!=y[73:93]]
        domain_changed=collections.Counter()
        for w in diff_state:
            for d in range(D):
                i=(w*D+d)*stride
                if aa[i:i+stride]!=bb[i:i+stride]:domain_changed[d]+=1
        print(json.dumps(dict(old=P,expanded=Q,identical_start_prefix=True,physical_test_receipts=P,old_workers_with_different_result=len(diff_out),old_workers_with_different_state=len(diff_state),different_sources=len(sources_changed),different_state_by_domain=domain_changed,examples=diff_state[:20],source_sha256=sha(initial),test_receipts_sha256=sha((lab/'receipts.bin').read_bytes()),limits='one identical detached probe per old worker; not live learning; no new worker trained'),sort_keys=True))
if __name__=='__main__':
    if sys.argv[1]=='child':child(int(sys.argv[2]),Path(sys.argv[3]),sys.argv[4])
    else:run(int(sys.argv[1]))

