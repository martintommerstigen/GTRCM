(* Egil R73 independent Wolfram check:
   two coherent contributions can cancel despite equal nonzero supports;
   refining arbitrary labels changes forbidden-description count.
   Martin GTRCM -> Eik/Kime/Andreas -> Egil R72 -> R73.
   This verifies chosen standard quantum math, NOT a GEN physics law. *)
ClearAll[p,g,phi];
p[g_,phi_] := FullSimplify[
  Abs[(1+Exp[I phi])/2]^2*(1+g)/2+
  Abs[(1-Exp[I phi])/2]^2*(1-g)/2
];
phaseValues = {p[1,0],p[1,Pi],p[0,Pi],p[1/2,Pi]};
counts=Table[{n,2^(n-1),2^n},{n,1,12}];
If[phaseValues=!={1,0,1/2,1/4}||
 counts[[3]]=!={3,4,8}||
 counts[[-1]]=!={12,2048,4096},
 Print["R73 Wolfram independent FAIL"];Abort[]];
Print["R73 independent coherent phase and labeling checks PASS"];
{phaseValues,Take[counts,{3,3}],Take[counts,-1]}
