(* Egil R67 independent exact binomial majority and fidelity check.
   Classical measurement-error model only, NOT physical n-way law generator.
   Martin -> Alda -> Kime -> Egil R66 -> R67. *)
ClearAll[eff, fidelity];
eff[m_Integer, e_] /; OddQ[m] :=
 Sum[Binomial[m,k] e^k (1-e)^(m-k),
     {k,(m+1)/2,m}];
fidelity[n_,e_] := (1-2 e)^n;
e=1/50;
records=Table[
  {m, eff[m,e], N[fidelity[200,eff[m,e]],16]},
  {m,{1,3,5,7,9}}];
If[
 eff[3,e] =!= 37/31250 ||
 Abs[N[fidelity[200,eff[3,e]],20]-
     0.6224066453]>10^-9 ||
 Abs[N[fidelity[200,eff[5,e]],20]-
     0.9694270131]>10^-9,
 Print["R67 independent majority check FAIL"];Abort[]
];
Print["R67 independent exact binomial/classical vote PASS"];
Print[records];
records
