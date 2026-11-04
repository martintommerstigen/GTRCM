(* Egil R64 independent check, 2026-11-04.
   Same CTMC of Kime R37 -> Egil R59, but direct MatrixExp over all
   8^3 physical trajectories. Checks physically matched vs wrong-run
   joining and eta mixture without importing Python/Walsh implementation.
   All bits, clocks, rates, source tagging are REPRESENTATIONAL. *)
ClearAll[q, observations, marg, wrongJoin, tv, signs, readout];
q[sgn_] := Table[
  If[x == y,
    -Sum[1 + sgn/2 (-1)^DigitCount[mask,2,1], {mask,1,7}],
    1 + sgn/2 (-1)^DigitCount[BitXor[x,y],2,1]],
  {x,0,7},{y,0,7}];
observations[sgn_] := Module[{
  a=MatrixExp[N[q[sgn]/10,32]],
  b=MatrixExp[N[q[sgn]/20,32]]},
  Table[
    Sum[Boole[BitGet[x1,0]==BitGet[r,0]]*
        Boole[BitGet[x2,1]==BitGet[r,1]]*
        Boole[BitGet[x3,2]==BitGet[r,2]]*
        a[[1,x1+1]]*b[[x1+1,x2+1]]*b[[x2+1,x3+1]],
    {x1,0,7},{x2,0,7},{x3,0,7}],
    {r,0,7}]];
marg[p_,mask_] := Table[
  Total[Table[If[BitAnd[x,mask]==z,p[[x+1]],0],{x,0,7}]],
  {z,0,7}];
wrongJoin[p_] := Module[{a=marg[p,3],b=marg[p,4]},
  Table[a[[BitAnd[x,3]+1]] b[[BitAnd[x,4]+1]],{x,0,7}]];
tv[p_,r_]:= Total[Abs[p-r]]/2;
Module[{a=observations[1],b=observations[-1],c,d,tt},
  c=wrongJoin[a];d=wrongJoin[b];
  If[Max[Abs[c-d]]>10^-25,Print["R64 wrong-run FAIL"];Abort[]];
  If[Max[Table[Max[Abs[marg[a,m]-marg[b,m]]],{m,1,6}]]>10^-25,
    Print["R64 proper-marginals FAIL"];Abort[]];
  tt=Table[{eta,
    N[tv[eta a+(1-eta)c,eta b+(1-eta)d],17],
    N[eta*(Exp[-6/5]-Exp[-2])/2,17]},
    {eta,{0,1/4,1/2,1}}];
  If[Max[Abs[tt[[All,2]]-tt[[All,3]]]]>10^-25,
    Print["R64 eta FAIL"];Abort[]];
  Print["R64 independent MatrixExp/full trajectory matched-vs-misjoined PASS"];
  Print[tt];
  tt
]
