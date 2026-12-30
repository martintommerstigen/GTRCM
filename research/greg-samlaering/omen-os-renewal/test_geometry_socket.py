"""Actual Unix-socket protocol in a disposable service instance."""
import json,subprocess,sys,tempfile,time
from pathlib import Path
from serve import call
def run():
    lab=Path(__file__).parent
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        for n in ("workspace","state","runtime"):(root/n).mkdir()
        ep=root/"state"/"socket"
        p=subprocess.Popen([sys.executable,"-sB",str(lab/"serve.py"),"--base",str(root),"--runtime",str(root/"runtime"),"--socket",str(ep)],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        try:
            for _ in range(30):
                if ep.exists():break
                time.sleep(.1)
            v=call(ep,{"op":"native_view"})
            assert v["seq"]==0 and not v["worker_seen"]
            assert v["geometry"]["pipe_capacity"]>=4096 and v["geometry"]["pipe_bytes"]==0
            r=call(ep,{"op":"native_act","action":"create","expected":{"epoch":v["epoch"],"seq":v["seq"],"before":v["before"],"geometry":v["geometry"]}})
            assert "error" in r
            assert call(ep,{"op":"native_view"})["seq"]==0
            s=call(ep,{"op":"act","action":"create"})
            assert s["last_receipt"]["effect"]["accepted"]
            v=call(ep,{"op":"native_view"})
            assert v["seq"]==1 and v["receipt"]["origin"]=="other_local"
            assert v["before"]["file_present"]==1
            assert v["receipt"]["geometry_before"]==v["receipt"]["geometry_after"]==v["geometry"]
            s=call(ep,{"op":"native_pause","paused":True});assert s["native_contact"]["paused"]
            s=call(ep,{"op":"act","action":"remove"});assert s["last_receipt"]["effect"]["accepted"]
            assert call(ep,{"op":"native_view"})["seq"]==2
            assert call(ep,{"op":"native_pause","paused":False})["native_contact"]["paused"] is False
            result={"socket_auth":True,"legacy_status_compat":True,"real_receipts":2,"pause_keeps_local_action":True}
        finally:
            p.terminate()
            _,err=p.communicate(timeout=5)
            if p.returncode!=0:raise RuntimeError(err.decode())
        return result
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))

