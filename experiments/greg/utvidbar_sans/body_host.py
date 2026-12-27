"""G94 local hardware receipts. Read-only, aggregate counters, no device control."""
from pathlib import Path
import time, math, os
def rd(p):
    try:return Path(p).read_text().strip()
    except OSError:return None
def num(v,scale=1):
    try:
        q=float(v)/scale
        return min(2.,max(0.,q)) if math.isfinite(q) else None
    except (TypeError,ValueError,ZeroDivisionError):return None
def rate(v,old,seconds,scale):
    return num(math.log1p((v-old)/seconds),scale) if v is not None and old is not None and v>=old and seconds>0 else None
class Host:
    def __init__(self):
        self.last=0;self.prev={}
        self.hw={}
        for p in Path('/sys/class/hwmon').glob('hwmon*'):
            name=rd(p/'name')
            if name in ('hp','nvme'):self.hw[name]=p
        self.disks=[p for p in Path('/sys/block').glob('*') if (p/'device').exists()]
        self.nics=[p for p in Path('/sys/class/net').glob('*') if (p/'device').exists()]
    def poll(self):
        t=time.monotonic_ns()
        if t-self.last<2_000_000_000:return {}
        dt=(t-self.last)/1e9 if self.last else 0
        self.last=t
        mem={}
        for line in (rd('/proc/meminfo') or '').splitlines():
            a=line.split()
            if len(a)>1 and a[1].isdigit():mem[a[0].rstrip(':')]=int(a[1])
        ratio=lambda a,b:num(mem[a]/mem[b]) if a in mem and mem.get(b,0)>0 else None
        avail=ratio('MemAvailable','MemTotal');swap=ratio('SwapFree','SwapTotal')
        memory=[None if avail is None else 1-avail,None if swap is None else 1-swap,ratio('Cached','MemTotal')]
        def total(paths,idx):
            vals=[]
            for p in paths:
                try:vals.append(int((rd(p) or '').split()[idx]))
                except (IndexError,ValueError):return None
            return sum(vals) if vals else None
        def diff(k,v,scale):
            old=self.prev.get(k);self.prev[k]=v
            return rate(v,old,dt,scale)
        ds=[p/'stat' for p in self.disks]
        try:
            a=os.statvfs(Path.home());used=1-a.f_bavail/a.f_blocks if a.f_blocks else None
        except OSError:used=None
        nv=self.hw.get('nvme')
        storage=[num(used),diff('read',total(ds,2),16),diff('write',total(ds,6),16),
                 num(rd(nv/'temp1_input'),100000) if nv else None]
        hp=self.hw.get('hp')
        fans=[num(rd(hp/f'fan{i}_input'),6000) if hp else None for i in (1,2)]
        net=[diff(k,total([p/'statistics'/f'{k}_bytes' for p in self.nics],0),22) for k in ('rx','tx')]
        proc={}
        for line in (rd('/proc/stat') or '').splitlines():
            a=line.split()
            if len(a)==2 and a[1].isdigit():proc[a[0]]=int(a[1])
        osvals=[num(proc.get('procs_running'),max(1,os.cpu_count() or 1)),diff('ctxt',proc.get('ctxt'),16)]
        stamp=time.time_ns()
        return {k:(stamp,v) for k,v in [('memory',memory),('storage',storage),('fans',fans),('network',net),('os',osvals)]}
