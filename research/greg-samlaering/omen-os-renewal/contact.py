"""Actual OS constraints, narrowly scoped. No shell/exec primitive, arbitrary paths,
privilege changes, network, or reading the user's document content."""
import errno
import fcntl
import json
import math
import os
import stat
import struct
import termios
from pathlib import Path
from field import observed

class Contact:
    def __init__(self,root):
        self.root=Path(root)
        self.root.mkdir(mode=0o700,exist_ok=True)
        self.fd=os.open(self.root,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        self.r,self.w=os.pipe2(os.O_NONBLOCK|os.O_CLOEXEC)
        self.capacity=fcntl.fcntl(self.w,fcntl.F_GETPIPE_SZ)
    def close(self):
        for fd in (self.fd,self.r,self.w): os.close(fd)
    def present(self):
        try: s=os.stat("material",dir_fd=self.fd,follow_symlinks=False)
        except FileNotFoundError: return 0.0
        if not stat.S_ISREG(s.st_mode): raise ValueError("unexpected lab object")
        return 1.0
    def snapshot(self):
        # Actual current kernel limits/occupancy, not an assumed capacity.
        cap=fcntl.fcntl(self.w,fcntl.F_GETPIPE_SZ)
        n=struct.unpack("i",fcntl.ioctl(self.r,termios.FIONREAD,struct.pack("i",0)))[0]
        atom=os.fpathconf(self.w,"PC_PIPE_BUF")
        if not 0<=n<=cap or cap<=0 or atom<=0:raise ValueError("unavailable geometry")
        return ({"file_present":self.present(),"pipe_fill":n/cap},
                {"pipe_bytes":n,"pipe_capacity":cap,"pipe_atomic":atom})
    def measure(self):
        return self.snapshot()[0]
    def operate(self,action):
        try:
            if action=="create":
                f=os.open("material",os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=self.fd)
                os.close(f); n=1
            elif action=="remove":
                self.present()
                os.unlink("material",dir_fd=self.fd);n=1
            elif action=="write":
                n=os.write(self.w,b"\0"*4096)
            elif action=="drain":
                n=len(os.read(self.r,4096))
            else: raise ValueError("unsupported action")
            return {"accepted":True,"amount":n,"errno":None}
        except OSError as e:
            if e.errno not in (errno.EEXIST,errno.ENOENT,errno.EAGAIN,errno.EWOULDBLOCK):
                raise
            return {"accepted":False,"amount":0,"errno":errno.errorcode[e.errno]}

class Host:
    def __init__(self,runtime,document):
        self.runtime=Path(runtime); self.document=Path(document)
        self.cpu=None;self.eye={};self.source_seq={}
        self.last={}
    def json(self,name):
        # Existing authorized local aggregate sensors only. No pixels, microphone
        # samples, typed text, process arguments, filenames or document bytes.
        try:
            p=self.runtime/name
            if p.stat().st_size>65536: return None
            d=json.loads(p.read_text())
            return d if isinstance(d,dict) else None
        except (OSError,ValueError): return None
    def read(self):
        v={}
        try:
            a=[int(n) for n in Path("/proc/stat").read_text().splitlines()[0].split()[1:9]]
            total=sum(a); idle=a[3]+a[4]
            if self.cpu is not None:
                dt=total-self.cpu[0]; di=idle-self.cpu[1]
                if dt>0:v["cpu_busy"]=max(0,min(1,1-di/dt))
            self.cpu=total,idle
        except (OSError,ValueError,IndexError): self.cpu=None
        try:
            lines={}
            for s in Path("/proc/meminfo").read_text().splitlines():
                a=s.split()
                if a[0] in ("MemTotal:","MemAvailable:"):lines[a[0]]=int(a[1])
            v["memory_available"]=lines["MemAvailable:"]/lines["MemTotal:"]
        except (OSError,ValueError,KeyError,ZeroDivisionError): pass
        try:
            s=os.statvfs(self.document.parent)
            v["disk_available"]=s.f_bavail/s.f_blocks
        except (OSError,ZeroDivisionError): pass
        for key,fn in (("pressure_cpu","cpu"),("pressure_mem","memory"),("pressure_io","io")):
            try:
                # kernel pressure value, not subjective time or a learning clock
                line=Path("/proc/pressure/"+fn).read_text().splitlines()[0]
                v[key]=float(line.split()[1].split("=")[1])/100
            except (OSError,ValueError,IndexError): pass
        d=self.json("kropp.json")
        if d and d.get("gpu_at")!=self.source_seq.get("gpu") and isinstance(d.get("gpu_at"),int):
            self.source_seq["gpu"]=d["gpu_at"]
            for key,src,div in (("gpu_load","gpu_bruk",100),("gpu_temp","gpu_c",120)):
                x=d.get(src)
                if isinstance(x,(int,float)) and math.isfinite(x):v[key]=max(0,min(1,x/div))
        d=self.json("to-orer.json")
        if d and isinstance(d.get("siste"),dict):
            e=d["siste"]
            if isinstance(e.get("seq"),int) and e["seq"]!=self.source_seq.get("ear"):
                self.source_seq["ear"]=e["seq"]
                for key,src in (("ear_left","nivaa1_db"),("ear_right","nivaa2_db")):
                    x=e.get(src)
                    if isinstance(x,(int,float)) and math.isfinite(x):v[key]=max(0,min(1,(x+100)/100))
        for key,name in (("eye_motion","vertsyn-status.json"),("eye2_motion","vertsyn-2-status.json")):
            e=self.json(name)
            if e and type(e.get("frames")) is int and type(e.get("changed")) is int:
                frame,change=e["frames"],e["changed"]
                old=self.eye.get(key)
                if old and frame>old[0] and change>=old[1]:
                    v[key]=min(1,(change-old[1])/(frame-old[0]))
                self.eye[key]=frame,change
        try:
            s=self.document.lstat()
            if stat.S_ISREG(s.st_mode):
                v["document_present"]=1.0
                v["document_extent"]=min(1,math.log1p(s.st_size)/math.log1p(65536))
        except FileNotFoundError: v["document_present"]=0.0
        except OSError: pass
        self.last={k:round(x,4) for k,x in observed(v).items()}
        return self.last.copy()

