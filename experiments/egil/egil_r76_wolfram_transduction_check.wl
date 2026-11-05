(* Egil R76 — independent exact symbolic control of a chosen
   transduction chain, aliasing and reversible output-equivalent actions.
   Provenance: Martin GTRCM 2026-11-05 -> Alda/Eik/Kime R73 ->
   Egil R76. Standard classical information theory, no physics GEN. *)
ClearAll[stage, gateA, gateB, h2, noise, peff, phases, gates];
noise = {1/10,1/20,1/5,0,1/10};
peff = (1- Times @@ (1-2 noise))/2;
h2[p_] := If[p==0||p==1,0,-p Log[2,p]-(1-p) Log[2,1-p]];
phases = Table[{k, Mod[4 k,4], Mod[4 k+1,4]},{k,0,12}];
gateA[w_,r_]:={w,BitXor[r,w]};
gateB[w_,r_]:={BitXor[w,1],BitXor[r,w]};
gates=Table[
 {w,gateA[w,0],gateB[w,0]},
 {w,0,1}];
If[peff=!=409/1250||
   !And@@(#[[2]]==0 && #[[3]]==1& /@ phases)||
   !And@@(#[[2,2]]==#[[3,2]] && #[[2,1]]!=#[[3,1]]& /@ gates)||
   Length[DeleteDuplicates[Flatten[Table[gateA[w,r],{w,0,1},{r,0,1}],1]]]!=4||
   Length[DeleteDuplicates[Flatten[Table[gateB[w,r],{w,0,1},{r,0,1}],1]]]!=4,
 Print["R76 Wolfram independent FAIL"];Abort[]];
Print["R76 independent alias, reversible same-record backaction and exact BSC check PASS"];
{peff,N[1-h2[peff],14],Take[phases,3],gates}
