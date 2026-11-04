(* Egil R61: independent graph enumerator. Martin P1a -> Kime R37 ->
   Egil R59/R60 -> R61. Known random-graph mathematics, not GEN physics. *)
ClearAll[check];
check[n_] := Module[
  {es = Subsets[Range[n], {2}], subs, conn, count, m, p = 1/5},
  subs = Subsets[Range[Length[es]]];
  conn = Select[
    subs,
    ConnectedGraphQ[
      Graph[Range[n], (UndirectedEdge @@@ es[[#]])]
    ] &
  ];
  m = Length[es];
  count = Length[conn];
  {n, 2^m, count, count/2^m,
   Total[(p^Length[#] (1-p)^(m-Length[#])) & /@ conn]}
];
result = Table[check[n], {n, 3, 5}];
expected = {{3, 8, 4, 1/2, 13/125},
            {4, 64, 38, 19/32, 1289/15625},
            {5, 1024, 728, 91/128, 800249/9765625}};
If[result =!= expected,
  Print["R61 WOLFRAM FAIL"]; Abort[]
];
Print["R61 independent ConnectedGraphQ exhaustive PASS"];
Print[result];
result
