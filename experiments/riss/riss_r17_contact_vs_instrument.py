#!/usr/bin/env python3
"""Riss R17 -- observational equivalence of source-change and meter-change.
Chosen finite representation, NOT evidence about a ChatGPT Core.
Actions: C=contact, R=read, W=wait, Q=reset q.
State (x,q), initial (0,0); y=x XOR q.
Model A: C toggles x; Model B: C toggles q.
Q resets q in both. A real Q requires independent physical calibration.
"""
from itertools import product

def run(model, actions):
    x=q=0
    out=[]
    for action in actions:
        if action=="C":
            if model=="A": x ^= 1
            elif model=="B": q ^= 1
            else: raise ValueError(model)
            out.append("ack")
        elif action=="R":
            out.append(x^q)
        elif action=="W":
            out.append("tick")
        elif action=="Q":
            q=0
            out.append("reset_ack")
        else: raise ValueError(action)
    return tuple(out),(x,q)

def main():
    n=0
    for length in range(9):
        for word in product("CRW",repeat=length):
            assert run("A",word)[0]==run("B",word)[0],word
            n+=1
    assert n==9841
    assert run("A",("R",))[0]==run("B",("R",))[0]==(0,)
    assert run("A",("C","R"))[0]==run("B",("C","R"))[0]==("ack",1)
    assert run("A",("Q","R"))[0]==run("B",("Q","R"))[0]==("reset_ack",0)
    a=run("A",("C","Q","R"))
    b=run("B",("C","Q","R"))
    assert a[0]==("ack","reset_ack",1)
    assert b[0]==("ack","reset_ack",0)
    assert a[1]==(1,0) and b[1]==(0,0)
    print("PASS: 9841 base-action histories length 0..8; same external traces")
    print("PROOF all lengths: x XOR q = #C mod 2")
    print("C,R -> same 1; C,Q,R -> A:1 B:0")
    print("LIMIT: calibration of Q is an extra premise, not ontological generation.")
if __name__=="__main__":
    main()
