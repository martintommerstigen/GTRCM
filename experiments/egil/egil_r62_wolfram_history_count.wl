(* Egil R62 independent algebraic verification, 2026-11-04.
   Source: Martin GTRCM -> Eik event-confluence -> Kime -> Egil R62.
   Complete graph K_n: at k clusters choose any of Binomial[k,2]
   unordered pairs for next merger. Product counts possible event orders.
   This verifies only K_n history counts; not arbitrary graph closure. *)
ClearAll[count, nand];
count[n_] := Product[Binomial[k, 2], {k, 2, n}];
nand[a_, b_] := 1-a b;
counts = Table[{n, count[n], Ceiling[Log[2, count[n]]]}, {n, 3, 6}];
left = nand[nand[0, 0], 1];
right = nand[0, nand[0, 1]];
If[
 counts =!= {{3,3,2},{4,18,5},{5,180,8},{6,2700,12}}
   || {left,right} =!= {0,1},
 Print["R62 independent check FAIL"]; Abort[]
];
Print["R62 independent complete-graph merge-history count PASS"];
Print["R62 nonassociative local NAND counterexample PASS"];
{counts,{left,right}}
