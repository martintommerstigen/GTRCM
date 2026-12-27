"""Run actual G89 main with synthetic contact and fully isolated state/output.
No real microphone, utterance, body, arm, or shared output is read/written.
"""
import pathlib,sys,time,types
import numpy as np
import greg_oeyeblikk as G
p=pathlib.Path(sys.argv[1]).resolve()
G.STATE=p;G.LOGG=p/"test.jsonl";G.DEL=p/"out.json";G.SEK=2.4
G.HAND=p/"synthetic-hand.json";G.KROPP=p/"synthetic-body.json";G.ATEL=p/"synthetic-atelier.json";G.INK=p/"synthetic-ink.json";G.ARM=p/"synthetic-arm.jsonl"
class U:
    N=64000
    def __init__(s):s.siste=None;s.mtime=0;s.x=np.zeros(s.N);s.har=np.zeros(s.N,bool)
    def les(s):return False
G.H.Utring=U
def ring():
    t=time.time_ns()
    # Synthetic non-musical impulse-like numerical data; no audio output.
    y=np.zeros(16000);y[::401]=10.
    return y,t
G.H.ring=ring
sys.modules["greg_heat_reader"]=types.SimpleNamespace(shared=lambda:types.SimpleNamespace(ok=lambda:True))
G.main()
