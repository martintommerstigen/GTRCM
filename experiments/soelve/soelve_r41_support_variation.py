#!/usr/bin/env python3
"""R41: exact support-variation falsifies restricted R40 stationary claim.

Two-atom positive universal measure, CFS spin n=1 H=C3.
R40 optimized weight only. Here the *physical operator* y(q)
changes by an exactly orthogonal rational 0-1 rotation R(q), preserving
eigenvalues, signature, rank and local trace.
A timelike branch of true CFS L=Delta/2 is verified for q=0 and -1/1000.
With fixed lambda*=21515/222121, the action strictly DECREASES, while
volume=trace=1 and T<2 remain true, and CFS temporal C remains nonzero.
The first-order tangent derivative is strictly nonzero.
Hence R40 is NOT stationary under actual CFS support variations.
No claim of full CFS dynamics or actual quantum instrument evolution.
"""
import json
from pathlib import Path
import sympy as s
from soelve_r40_timelike_joint_variation import alpha,beta,Lstar,action as old_action
from soelve_r30_time_orientation import pair,orientation

x,y,px,py=pair(alpha,beta)
K=s.zeros(3);K[0,1]=1;K[1,0]=-1

def rotate(q):
 q=s.S(q)
 c=(1-q*q)/(1+q*q);h=2*q/(1+q*q)
 R=s.Matrix([[c,h,0],[-h,c,0],[0,0,1]])
 assert s.simplify(R.T*R-s.eye(3))==s.zeros(3)
 Y=s.simplify(R*y*R.T);PY=s.simplify(R*py*R.T)
 assert s.simplify(s.trace(Y)-1)==0 and Y.rank()==2
 assert s.simplify(Y.H-Y)==s.zeros(3)
 return Y,PY,R

def state(q):
 Y,PY,R=rotate(q)
 prod=x*Y
 tr=s.simplify(s.trace(prod))
 delta=s.factor(2*s.trace(prod*prod)-tr**2)
 pairprod=s.factor((tr*tr-delta)/4)
 assert delta>0 and tr>0 and pairprod>0
 Lxy=delta/2
 S=s.factor(Lstar**2*s.Rational(9,2)+(1-Lstar)**2*s.Rational(2601,5000)+2*Lstar*(1-Lstar)*Lxy)
 T=s.factor(Lstar**2*25+(1-Lstar)**2*(alpha**2+beta**2)**2+2*Lstar*(1-Lstar)*tr**2)
 C=s.simplify(orientation(x,Y,px,PY))
 return {"action":S,"boundedness":T,"C":C,"discriminant":delta,
         "trace_xy":tr,"cross_L":Lxy}

def tangent():
 dy=s.simplify(K*y-y*K)
 prod=x*y;tr=s.trace(prod)
 dtr=s.simplify(s.trace(x*dy))
 dL=s.simplify(2*s.trace(prod*x*dy)-tr*dtr)
 dS=s.factor(2*Lstar*(1-Lstar)*dL)
 assert dtr==s.Rational(203,100)
 assert dL==s.Rational(203,300)
 assert dS==s.Rational(87615573227,740066079615)
 # independent derivative from full rational rotation, q=tan(t/2)
 q=s.symbols("q",real=True)
 c=(1-q*q)/(1+q*q);h=2*q/(1+q*q)
 R=s.Matrix([[c,h,0],[-h,c,0],[0,0,1]])
 P=x*(R*y*R.T)
 D=2*s.trace(P*P)-s.trace(P)**2
 S=Lstar**2*s.Rational(9,2)+(1-Lstar)**2*s.Rational(2601,5000)+Lstar*(1-Lstar)*D
 assert s.simplify(s.diff(S,q).subs(q,0)-2*dS)==0
 return dtr,dL,dS

def run(out="r41_cfs_support_variation_descent.json"):
 dtr,dL,dS=tangent()
 before=state(0);after=state(-s.Rational(1,1000))
 assert before["action"]==old_action(Lstar)
 assert after["action"]<before["action"]
 assert after["boundedness"]<2 and before["boundedness"]<2
 assert after["C"]!=0 and before["C"]!=0
 assert after["discriminant"]>0
 data={"status":"R41 exact negative: R40's weight-only CFS minimum is not a local stationary support variation",
       "weight_lambda":str(Lstar),
       "operator_path":"Y(q)=R(q)Y R(q)^T, cos=(1-q^2)/(1+q^2), sin=2q/(1+q^2)",
       "infinitesimal_tr_xy_derivative":str(dtr),
       "infinitesimal_cross_L_derivative":str(dL),
       "infinitesimal_full_S_derivative":str(dS),
       "descent_rational_q":"-1/1000",
       "initial":{k:str(v) for k,v in before.items()},
       "after":{k:str(v) for k,v in after.items()},
       "physical_constraints":"volume1, trace1, rank2 signature(+,-), T<2, timelike pair and C!=0 preserved",
       "interpretation":"The two-point R40 solution satisfies only weight stationarity; changing the internal correlation operator provides a strictly feasible action descent.",
       "not_claimed":["CFS itself invalid","All timelike 2-point CFS measures nonstationary","CFS field evolution or GTRCM universal microevent law generated"],
       "theory":"https://causal-fermion-system.com/theory/math/el-equations/"}
 Path(out).write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")
 print("PASS R41: exact first support derivative",dS)
 print("PASS R41: strict finite rational unitary descent, boundedness slack, timelike C!=0")
 return data
if __name__=="__main__":run()
