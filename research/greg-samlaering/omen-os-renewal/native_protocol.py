"""Transactional native contact. Current receipt, no replay log."""
import os
import secrets
import struct
import socket
from pathlib import Path
from field import ACTIONS

WORKER_UNIT="greg-omen-native-contact.service"
class StaleContact(ValueError):pass
class ContactPaused(ValueError):pass

def peer(conn):
    pid,uid,_=struct.unpack("3i",conn.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))
    if uid!=os.getuid():raise PermissionError("different uid")
    # OS provenance for one route, not proof of human identity or protection
    # from other code controlled by the same local account.
    try:
        c=Path(f"/proc/{pid}/cgroup").read_text().splitlines()
        worker=any(line.rsplit(":",1)[-1].split("/")[-1]==WORKER_UNIT for line in c)
    except OSError:worker=False
    return {"worker":worker}

class Native:
    def __init__(self,contact,pause):
        self.contact=contact
        self.pause=Path(pause)
        self.epoch=secrets.token_hex(16)
        self.seq=0
        self.last=None
        self.worker_seen=False
    def state(self):
        return self.contact.measure()
    def view(self,caller):
        if caller["worker"]:self.worker_seen=True
        current,geo=self.contact.snapshot()
        return {"epoch":self.epoch,"seq":self.seq,"before":current,"geometry":geo,
                "actions":sorted(ACTIONS),"receipt":self.last,
                "paused":self.pause.exists(),"worker_seen":self.worker_seen}
    def toggle(self,paused):
        if type(paused) is not bool:raise ValueError("pause bool")
        if paused:self.pause.touch(mode=0o600)
        else:self.pause.unlink(missing_ok=True)
    def act(self,action,caller,expected=None):
        if action not in ACTIONS:raise ValueError("bad action")
        worker=caller["worker"]
        if worker:
            if self.pause.exists():raise ContactPaused("worker paused")
            if expected is None:raise ValueError("worker requires exact contact")
        elif expected is not None:raise PermissionError("native motor reserved")
        pre,geo=self.contact.snapshot()
        if expected is not None:
            if expected!={"epoch":self.epoch,"seq":self.seq,"before":pre,"geometry":geo}:
                raise StaleContact("different contact now")
        effect=self.contact.operate(action)
        post,postgeo=self.contact.snapshot()
        self.seq+=1
        self.last={"epoch":self.epoch,"seq":self.seq,
                   "origin":"worker_route" if worker else "other_local",
                   "action":action,"before":pre,"after":post,"effect":effect,
                   "geometry_before":geo,"geometry_after":postgeo}
        if worker:self.worker_seen=True
        return self.last

