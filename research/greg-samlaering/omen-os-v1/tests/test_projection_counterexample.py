"""NEG: same visual/normalized relation, different physical next operation."""
import os,fcntl,json,tempfile
from pathlib import Path
from contact import Contact
def run():
    outputs=[]
    with tempfile.TemporaryDirectory() as td:
        for label,target in [("large",None),("small",4096)]:
            c=Contact(Path(td)/label)
            try:
                if target is not None:
                    c.capacity=fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,target)
                assert c.capacity>=4096 and c.capacity%2==0
                remaining=c.capacity//2
                while remaining:
                    n=os.write(c.w,b"\0"*min(4096,remaining))
                    remaining-=n
                before=c.measure()
                r=c.operate("write")
                outputs.append({"label":label,"capacity":c.capacity,"before":before,"effect":r})
            finally:c.close()
    assert outputs[0]["before"]==outputs[1]["before"]=={"file_present":0.0,"pipe_fill":0.5}
    assert outputs[0]["effect"]["accepted"] and outputs[1]["effect"]["errno"]=="EAGAIN"
    return {"same_projection":True,"different_effect":True,"results":outputs}
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))

