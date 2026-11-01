#!/usr/bin/env python3
"""R37: two globally minimizing joint CFS measures with the SAME fixed
apparatus atoms and all FIRST/SECOND response moments, but a PHYSICAL
three-copy response can distinguish their source-only third moments.

Known spherical 2-design and higher quantum state moments; conditional
exact model, NOT novel theorem or dynamical CFS measurement.

Both measures mu_A/B = (octahedron_2design + tri_bipyramid_2design)/2,
with tri equator rotated theta=pi/3 vs pi/2, respectively.
NORTH apparatus atom weight 1/6, EAST reference atom weight 1/12
in BOTH. Total CFS rank-one action=1/6, boundedness T=1/3, trace=1.
Both source-only Bloch first x-moment=-1/9 and second x-moment=1/3.
But source-only THIRD x moment=-2/9 (A), -1/9 (B).

If physically REPREPARING three copies of the SAME randomly selected
source state, measured in the EAST apparatus basis with standard Born
probabilities, P(all three +x) = 13/72 (A), 7/36 (B).
All copies/same source and instrument projected Born model are assumed.
The response is NOT available from the CFS variational action alone.

The whole interpolation mu_lambda=(1-lambda)muA+lambda muB remains
an EXACT minimizer with same apparatus mass, but detectable response
varies linearly: 13/72+lambda/72. It is a flat, operationally distinct
direction of the variational functional, not two different physical laws.
"""
import json
from pathlib import Path
import sympy as s

I=s.eye(3)
N=s.Matrix([0,0,1]);S=-N;E=s.Matrix([1,0,0]);W=-E
Y=s.Matrix([0,1,0]);YM=-Y
SIGX=s.Matrix([[0,1],[1,0]])
IDENT=s.eye(2)
def same(a,b):
 return all(s.simplify(a[i]-b[i])==0 for i in range(3))
def octa():
 return [(q,s.Rational(1,6)) for q in (N,S,E,W,Y,YM)]
def tri(angle):
 pts=[(N,s.Rational(1,6)),(S,s.Rational(1,6))]
 for k in range(3):
  a=angle+2*s.pi*k/3
  pts.append((s.Matrix([s.simplify(s.cos(a)),s.simplify(s.sin(a)),0]),
             s.Rational(2,9)))
 return pts
def distribution(theta):
 # Duplicate points are allowed in list, combined by summation of masses.
 return [(p,w/2) for p,w in octa()+tri(theta)]
def mstats(rho):
 mass=s.factor(sum(w for _,w in rho))
 m=s.simplify(sum((w*p for p,w in rho),s.zeros(3,1)))
 M=s.simplify(sum((w*p*p.T for p,w in rho),s.zeros(3)))
 return mass,m,M
def action(rho):
 mass,m,M=mstats(rho)
 assert mass==1
 return s.factor((1+2*(m.T*m)[0]+s.trace(M*M))/8)
def at(rho,v):
 return s.simplify(sum(w for p,w in rho if same(p,v)))
def source_only(rho):
 # These 'two fixed apparatus operators' are included in the SAME
 # universal measure; separate physical labels would need source access.
 return [(p,w) for p,w in rho if not(same(p,N) or same(p,E))]
def moment(rho,axis,k):
 tot=s.factor(sum(w for _,w in rho))
 return s.simplify(sum(w*(p[axis]**k) for p,w in rho)/tot)
def projector(p):
 assert s.simplify((p.T*p)[0]-1)==0
 return (IDENT+p[0]*SIGX+p[1]*s.Matrix([[0,-s.I],[s.I,0]])+
         p[2]*s.diag(1,-1))/2
def triple_response(rho):
 src=source_only(rho)
 den=sum(w for _,w in src)
 assert den==s.Rational(3,4)
 # Quantum Born on three identically PREPARED copies of one sampled
 # source response; this requires controllable re-preparation, no cloning.
 P_E=(IDENT+SIGX)/2
 val=s.S.Zero
 for v,w in src:
  q=s.simplify(s.trace(projector(v)*P_E))
  assert s.simplify(q-(1+v[0])/2)==0
  val+=w*q**3
 return s.simplify(val/den)

def run(out="r37_fixed_internal_apparatus_higher_order_probe.json"):
 A=distribution(s.pi/3);B=distribution(s.pi/2)
 for rho in (A,B):
  tot,m,M=mstats(rho)
  assert tot==1 and m==s.zeros(3,1) and M==I/3
  assert action(rho)==s.Rational(1,6)
  assert at(rho,N)==s.Rational(1,6)
  assert at(rho,E)==s.Rational(1,12)
  assert moment(source_only(rho),0,1)==-s.Rational(1,9)
  assert moment(source_only(rho),0,2)==s.Rational(1,3)
 assert moment(source_only(A),0,3)==-s.Rational(2,9)
 assert moment(source_only(B),0,3)==-s.Rational(1,9)
 assert triple_response(A)==s.Rational(13,72)
 assert triple_response(B)==s.Rational(7,36)
 l=s.symbols("l",real=True)
 C=[(v,(1-l)*w) for v,w in A]+[(v,l*w) for v,w in B]
 assert action(C)==s.Rational(1,6)
 assert at(C,N)==s.Rational(1,6)
 assert at(C,E)==s.Rational(1,12)
 assert s.simplify(triple_response(C)-(s.Rational(13,72)+l/72))==0
 assert s.diff(action(C),l)==0
 assert s.diff(action(C),l,2)==0
 data={"status":"R37 exact conditional CFS/quantum higher moment operational counterexample, observer+reference BOTH included with fixed mass in universal measure",
   "math_prior_art":"spherical quantum 2-designs and higher-copy state-moment distinguishability; neither result claimed new general theorem",
   "fixed_apparatus_operator_masses":{"north":"1/6","east_phase_reference":"1/12"},
   "all_interpolated_universal_measures":{"causal_action":"1/6","boundedness_T":"1/3","volume":"1","trace":"1","first_moment":"0","second_moment":"I3/3"},
   "same_source_first_and_second_x_moments":["-1/9","1/3"],
   "source_third_x_moment":{"A":"-2/9","B":"-1/9"},
   "three_copy_source_same_preparation_Born_plus_east_probability":{"A":"13/72","B":"7/36"},
   "entire_continuum":{"action":"1/6","first_derivative":"0","second_derivative":"0","operational_response":"13/72+lambda/72"},
   "interpretation":"Even with two identical fixed physical instrument/reference atoms included in total rho, the CFS action and all low response moments remain identical along a continuous family while a selected higher-order actual quantum probe can distinguish states.",
   "limits":[
       "Static variational CFS rank-one-projector subset, NOT unrestricted CFS global minimizer or physical time evolution.",
       "Same-source triple re-preparation and a 3-copy Born measurement are assumed physical gates/capabilities; arbitrary unknown-state quantum cloning is NOT assumed.",
       "The internal designation of instrument roles is externally prepared, though their operator masses are part of the same rho.",
       "A multi-copy distinguishable state family is NOT multiple different fundamental laws.",
       "No full self-consistent CFS quantum-measurement or gravity-dynamics generated from GTRCM P0–P11."]}
 Path(out).write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")
 print("PASS R37: two exact 2-design minimizers with the SAME north+east apparatus atoms.")
 print("PASS R37: all first/second response moments match; third-order witness 13/72 != 7/36.")
 print("PASS R37: entire interpolating measure flat action, operational response varies.")
 return data
if __name__=="__main__":run()
