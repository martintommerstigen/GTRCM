(* Egil R59: Independent Wolfram Language check of staggered local records.

   Source lineage:
   Martin GTRCM -> Kime R37 (two CTMC rate laws) -> Egil R59 (staggered
   observer records). This independently computes MatrixExp on the full
   8-by-8 world generator and sums all 8^3 underlying world histories.
   It does NOT call the Python uniformization or its Walsh transforms.
   Chosen model/time/contact representation, NOT fundamental GEN physics.
*)

ClearAll[q, records, a, b, cPlus, cMinus, tv, r59Result];

q[sgn_] := Table[
  If[x == y,
     -Sum[1 + sgn/2 (-1)^DigitCount[mask, 2, 1],
          {mask, 1, 7}],
     1 + sgn/2 (-1)^DigitCount[BitXor[x, y], 2, 1]],
  {x, 0, 7}, {y, 0, 7}
];

records[sgn_] := Module[
  {p1 = MatrixExp[N[q[sgn]/10, 30]],
   p2 = MatrixExp[N[q[sgn]/20, 30]]},
  Table[
    Sum[
      Boole[BitGet[x1, 0] == BitGet[r, 0]] *
      Boole[BitGet[x2, 1] == BitGet[r, 1]] *
      Boole[BitGet[x3, 2] == BitGet[r, 2]] *
      p1[[1, x1 + 1]] *
      p2[[x1 + 1, x2 + 1]] *
      p2[[x2 + 1, x3 + 1]],
      {x1, 0, 7}, {x2, 0, 7}, {x3, 0, 7}],
    {r, 0, 7}]
];

a = records[1];
b = records[-1];
cPlus = Sum[(-1)^DigitCount[r, 2, 1] a[[r+1]], {r, 0, 7}];
cMinus = Sum[(-1)^DigitCount[r, 2, 1] b[[r+1]], {r, 0, 7}];
tv = Total[Abs[a-b]]/2;

r59Result = N[{
   Total[a], Total[b],
   cPlus, Exp[-6/5],
   cMinus, Exp[-2],
   tv, (Exp[-6/5]-Exp[-2])/2
}, 16];

If[
  Max[Abs[r59Result - N[{1,1,Exp[-6/5],Exp[-6/5],
      Exp[-2],Exp[-2],(Exp[-6/5]-Exp[-2])/2,
      (Exp[-6/5]-Exp[-2])/2},16]]] > 10^-13,
  Print["R59 WOLFRAM FAIL"];
  Abort[]
];
Print["R59 WOLFRAM INDEPENDENT MATRIX EXPONENTIAL PASS"];
Print["n=3 times 0.10 0.15 0.20"];
Print["C+ = ", N[cPlus, 20], ", C- = ", N[cMinus, 20]];
Print["TV = ", N[tv, 20]];
Print["Not GEN physics: all source, rate and clocks preselected."];
r59Result
