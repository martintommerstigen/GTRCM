#!/usr/bin/env python3
"""R44: GLOBAL fixed-spectrum two-atom CFS variational minimum eliminates
the timelike relation for the chosen rank2 source/instrument spectra.

CFS spin n=1 H=C3. Fix local spectra of X=diag(2,-1,0) and
Y=U diag(101/100,-1/100,0)U†, allow ALL unitary conjugations of X,Y,
and ALL positive two-atom weights lambda in [0,1]. Both local traces=1;
global volume=1; boundedness T<=2.

Self-L values stay A=9/2, B=2601/5000. Since true CFS L(X,Y)>=0,
S>=A lambda²+B(1-lambda)² >= AB/(A+B)=2601/5578,
with equality iff lambda=B/(A+B)=289/2789 AND L(X,Y)=0.
An explicit R41 rational support conjugation q=-1/10 makes the product
spacelike (Delta<0) and L(X,Y)=0; T<2 so it realizes the EXACT global
minimum in this entire FIXED-SPECTRA TWO-ATOM class.

Thus any such globally minimizing measure with two positive masses
has spacelike (NOT timelike) pair, and the official temporal C(x,y)
does not provide future/past between these two points, even though
the scalar C may be nonzero.

The theorem is NOT about all CFS, unrestricted F operators, other
spectra, multiple supports, full nonlinear field dynamics or nature.
"""
import json
from pathlib import Path
import sympy as s
from soelve_r41_support_variation import x,px,rotate
from soelve_r40_timelike_joint_variation import alpha,beta,Lstar,action as R40_action
from soelve_r30_time_orientation import orientation

A=s.Rational(9,2)
B=s.Rational(2601,5000)
opt_lam=s.factor(B/(A+B))
floor=s.factor(A*B/(A+B))
q=-s.Rational(1,10)

def run(out='r44_cfs_fixed_spectra_timelike_minimum_obstruction.json'):
 z=s.symbols('z',real=True)
 assert opt_lam==s.Rational(289,2789)
 assert floor==s.Rational(2601,5578)
 assert s.simplify(A*z*z+B*(1-z)**2-floor-(A+B)*(z-opt_lam)**2)==0
 Y,PY,R=rotate(q)
 P=x*Y
 tr=s.factor(s.trace(P))
 delta=s.factor(2*s.trace(P*P)-tr**2)
 det=s.factor((tr*tr-delta)/4)
 assert delta<0 and det>0
 assert det==s.Rational(101,15000)
 # For the CFS n=1 SPACELIKE pair: both nonzero eigenvalues are
 # complex conjugates => same absolute modulus sqrt(det).
 # Hence Lxy=0, |xy|²=4*det.
 cross_L=s.S.Zero
 S=s.factor(opt_lam**2*A+(1-opt_lam)**2*B+2*opt_lam*(1-opt_lam)*cross_L)
 T=s.factor(opt_lam**2*25+(1-opt_lam)**2*(alpha*alpha+beta*beta)**2+
            2*opt_lam*(1-opt_lam)*4*det)
 C=s.simplify(orientation(x,Y,px,PY))
 assert S==floor
 assert T==s.Rational(103583927,93342252) and T<2
 assert C==159817*s.sqrt(3)/510050 and C>0
 assert S<R40_action(Lstar)
 # Equality requires BOTH the minimizing weight and vanishing cross L;
 # if a pair is timelike, Lxy>0, hence STRICT greater S for interior w.
 assert A>0 and B>0 and 0<opt_lam<1
 result={
  "status":"R44 exact global minimum in all fixed-spectra positive two-support CFS measures; no timelike pair at such minimum",
  "scope":"H=C3, spin n=1, exactly two positive atoms with fixed individual operator spectra X:(2,-1,0), Y:(101/100,-1/100,0), volume1, mean trace1, T<=2; all unitary support rotations and weights allowed",
  "global_lower_bound":"S>=A lambda²+B(1-lambda)²>=AB/(A+B)=2601/5578",
  "proof":"L(X,Y)>=0 always; equality at positive weights requires L=0; minimizer lambda=B/(A+B)",
  "minimizing_weight":str(opt_lam),
  "attaining_rational_support_rotation_q":str(q),
  "cross_product_discriminant":str(delta),
  "cross_product_nonzero_eigenvalue_product":str(det),
  "cross_classification":"spacelike",
  "cross_Lagrangian":"0",
  "global_minimum_action":str(S),
  "boundedness_T":str(T),
  "temporal_scalar_C_even_though_spacelike":str(C),
  "R40_previous_weight_only_action":str(R40_action(Lstar)),
  "temporal_direction_not_defined_for_spacelike":True,
  "necessary_result":"Every global minimizer within this fixed-spectrum 2-atom family has Lxy=0 and spacelike CFS separation; no timelike temporal orientation between the two support points at a global minimum.",
  "not_claimed":["General CFS all-spectra global minimizers have no timelike links.",
    "The CFS time-orientation functional is identically zero (it is NOT).",
    "A physical dynamical trajectory necessarily relaxes to this toy minimum.",
    "Any fundamental quantum, gravity or GTRCM microevent law has been generated."]
 }
 Path(out).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print('PASS R44: exact global fixed-spectrum two-atom bound S=',S,'lambda=',opt_lam)
 print('PASS R44: explicit spacelike attaining q=-1/10, T<2; temporal C nonzero but not chronological.')
 return result
if __name__=='__main__':run()
