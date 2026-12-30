from pathlib import Path
import sys
src=Path(sys.argv[1]); dst=Path(sys.argv[2]); s=src.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
rep("from contact import Contact,Host","from contact import Contact,Host\nfrom native_protocol import Native,peer")
rep('    host=Host(runtime,base/"workspace"/"shared.txt")','    host=Host(runtime,base/"workspace"/"shared.txt")\n    native=Native(contact,base/"state"/"pause-native")')
rep('                "core_connected":False}', '                "native_contact":native.view({"worker":False}),"core_connected":False}')
rep('    def request(req):','    def request(req,caller):')
rep('        if req=={"op":"status"}:return status()\n        if set(req)=={"op","action"} and req["op"]=="act" and req["action"] in ACTIONS:\n            a=req["action"]',
'''        if req=={"op":"status"}:return status()
        if req=={"op":"native_view"}:return native.view(caller)
        if set(req)=={"op","paused"} and req["op"]=="native_pause" and not caller["worker"]:
            native.toggle(req["paused"])
            return status()
        legacy=set(req)=={"op","action"} and req["op"]=="act" and not caller["worker"]
        motor=set(req)=={"op","action","expected"} and req["op"]=="native_act" and caller["worker"]
        if (legacy or motor) and req["action"] in ACTIONS:
            a=req["action"]''')
rep('            result=contact.operate(a)', '''            receipt=native.act(a,caller,req.get("expected") if motor else None)
            result=receipt["effect"]''')
rep('            last_report={"action":a,"prior_prediction":round(p,4),"effect":result}', '            last_report={"action":a,"prior_prediction":round(p,4),"effect":result,"origin":receipt["origin"]}')
rep('            return status()\n        raise ValueError("unsupported contact")', '            return receipt if motor else status()\n        raise ValueError("unsupported contact")')
rep('                    response=request(req)', '                    response=request(req,peer(conn))')
dst.write_text(s)

