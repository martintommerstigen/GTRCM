#!/usr/bin/env python3
"""Kime R4: isolated real RustWorld Zero CLI ingress negative control.
No production world or network is touched. Temporary lab key is never printed.
"""
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import tempfile

ROOT = Path("/home/olliver/Dokumenter/rustworld_zero_neo")
BIN = ROOT / "target/debug/rustworld_zero"

def call(*args):
    r = subprocess.run([str(BIN), *map(str,args)],
      check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return r.stdout

def main():
    assert BIN.is_file(), "First compile RustWorld Zero in an isolated build"
    with tempfile.TemporaryDirectory(prefix="kime_rw0_holdout_") as td:
        t=Path(td)
        world=t/"world"; inbox=t/"inbox"; key=t/"labkey"
        key.write_text(secrets.token_hex(32),encoding="utf-8")
        os.chmod(key,0o600)
        assert "version-3" in call("init-v3",world)
        ids=call("identity",world)
        m=re.search(r"RW0_EFFECTIVE_RECIPIENT_ID=([a-f0-9]{64})",ids)
        assert m, ids
        recipient=m.group(1)
        queued=call("queue",inbox,key,recipient,"noaa",
                    "spire_1","geomagnetic",320,"kimeR4n1")
        assert "SPOOLED_UNTRUSTED" in queued
        ingested=call("ingest",world,inbox,key)
        assert "accepted=1" in ingested and "processed=1" in ingested
        call("step",world,1)
        state=json.loads(call("json",world))
        child=next(n for n in state["nodes"] if n["label"]=="spire_1")
        assert state["external_field"]==0
        assert child["declines"]==1 and child["accepts"]==0
        verified=call("verify",world)
        assert "PASS" in verified
        print("isolated CLI chain: init → signed Skin queue → Core ingest → T → replay PASS")
        print("mailbox enveloped, authenticated + journaled:",True)
        print("claimed 'noaa' promoted to source authority:",False)
        print("physical external_field after T:",state["external_field"])
        print("spire_1 declines / accepts:",child["declines"],child["accepts"])
        print("temporary key/world/inbox removed automatically")

if __name__=="__main__":
    main()
