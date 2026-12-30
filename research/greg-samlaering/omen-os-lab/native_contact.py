#!/usr/bin/env python3
"""Omen native-contact falsification lab: actual Linux effects; no Greg state, user files or privileged APIs."""
import ctypes as C
import errno,fcntl,json,os,select,struct,tempfile
from pathlib import Path

# Local experimental material only. Never watches home or project files.
IN_CREATE=0x100; IN_DELETE=0x200; IN_CLOSE_WRITE=0x8; IN_MOVED_TO=0x80
lib=C.CDLL(None,use_errno=True)
lib.inotify_init1.argtypes=[C.c_int];lib.inotify_init1.restype=C.c_int
lib.inotify_add_watch.argtypes=[C.c_int,C.c_char_p,C.c_uint32];lib.inotify_add_watch.restype=C.c_int
def watch(p):
    fd=lib.inotify_init1(os.O_NONBLOCK|os.O_CLOEXEC)
    if fd<0:raise OSError(C.get_errno(),"inotify")
    if lib.inotify_add_watch(fd,os.fsencode(p),IN_CREATE|IN_DELETE|IN_CLOSE_WRITE|IN_MOVED_TO)<0:
        os.close(fd);raise OSError(C.get_errno(),"watch")
    return fd
def receive(fd):
    if not select.select([fd],[],[],1)[0]:return []
    raw=os.read(fd,16384);out=[];i=0
    while i<len(raw):
        wd,mask,cookie,n=struct.unpack_from("iIII",raw,i);i+=16
        name=raw[i:i+n].split(b"\0",1)[0].decode();i+=n
        out.append((mask,name))
    return out
def create(p,body):
    try:fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_RDWR|os.O_CLOEXEC,0o600)
    except OSError as e:
        if e.errno!=errno.EEXIST:raise
        return "EEXIST",None
    os.write(fd,body)
    return 'created',fd
def run():
    with tempfile.TemporaryDirectory(prefix='omen-native-contact-') as td:
        path=Path(td)/'material'
        observer=watch(td)
        # Actual kernel decision. Identical operation after previous contact.
        first,a=create(path,b'A');second,_=create(path,b'A')
        assert (first,second)==('created','EEXIST')
        os.unlink(path);third,b=create(path,b'B')
        assert third=='created'
        # Same pathname, two operative identities. No user material is read.
        assert os.fstat(a).st_ino!=os.fstat(b).st_ino
        assert os.fstat(a).st_nlink==0 and os.fstat(b).st_nlink==1
        assert os.pread(a,1,0)==b'A' and os.pread(b,1,0)==b'B'
        os.pwrite(a,b'C',0)
        assert os.pread(a,1,0)==b'C' and os.pread(b,1,0)==b'B'
        os.close(a);os.close(b)
        events=receive(observer)
        assert any(m&IN_CREATE and n=='material' for m,n in events)
        assert any(m&IN_DELETE and n=='material' for m,n in events)
        os.close(observer)
        # Remove sensory access, not physical constraint; no event recording.
        os.unlink(path);unseen,c=create(path,b'D');unseen_again,_=create(path,b'D')
        assert (unseen,unseen_again)==('created','EEXIST')
        os.close(c)
        report={'same_primitive':[first,second,third],
                'observed_kernel_create_and_delete':True,
                'different_inode_same_path':True,'unlinked_held_reference_operates':True,
                'write_on_old_reference_leaves_new_unchanged':True,
                'without_observer':[unseen,unseen_again]}
    # Bounded real kernel resource; no wall-clock threshold in operation.
    rd,wr=os.pipe2(os.O_NONBLOCK|os.O_CLOEXEC)
    try:
        cap=fcntl.fcntl(wr,fcntl.F_GETPIPE_SZ)
        assert 0<cap<=1024*1024
        payload=b'X'*4096;written=0
        while True:
            try:written+=os.write(wr,payload)
            except BlockingIOError as e:
                assert e.errno in (errno.EAGAIN,errno.EWOULDBLOCK);break
        assert 0<written<=cap
        # Exactly the same requested write becomes possible after actual drainage.
        assert len(os.read(rd,4096))==4096
        returned=os.write(wr,payload)
        assert returned==4096
        report['pipe']={'capacity_bytes':cap,'actual_bytes_before_refusal':written,
                        'refused':'EAGAIN','after_drain':returned}
    finally:os.close(rd);os.close(wr)
    # Distinguish logical unknown from false. Existing F3 complete context
    # requirement is compared to a deliberately specified local-contact REP;
    # this is a model counterexample, not a migration of F3.
    observations={'file':'EEXIST','pipe':'EAGAIN','atelier':None}
    complete=all(v is not None for v in observations.values())
    local=[name for name,v in observations.items() if v is not None]
    assert not complete and set(local)=={'file','pipe'}
    report['availability_control']={'complete_gate':complete,'actual_local_returns':local,
                                    'unavailable_atelier_not_zero':True}
    return report
if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,ensure_ascii=False))

