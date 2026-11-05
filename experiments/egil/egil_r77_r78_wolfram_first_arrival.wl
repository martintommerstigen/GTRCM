(* EGIL R77-R78: independent combinatorial checks, not physical evidence.
Source Martin 2026-11-05 -> GTRCM P1a/P3/P4/P6/P9 ->
Eik R103/R104, Kime R63 -> Egil R77/R78.

Chosen no-terminal tree T={0,1}^<omega. A single q-signal at address
0^L at time 0 propagates toward root by
q_s(t+1)=q_s(t) XOR q_s0(t).
The root coefficient is Mod[Binomial[t,L],2].
No physical clock, branches, GR, simulation, observer or JA law is
derived by this combinatorial identity.
*)
ClearAll[q,first,examples,prefixQ];
q[t_,L_] := Mod[Binomial[t,L],2];
first[L_] := First@Select[Range[0,L+8],q[#,L]==1&];
checks = AllTrue[Range[1,30],
 Function[depth,
   first[depth] == depth &&
   AllTrue[Range[0,depth-1], Function[t, q[t,depth] == 0]]
 ]
];
examples = Table[{L,first[L],Table[q[t,L],{t,0,L+5}]},
                 {L,{1,3,5,10,30}}];
prefixQ[a_,b_] := StringStartsQ[a,b] || StringStartsQ[b,a];
paths={"1","01","001","0001"};
prefixFree=And@@Flatten@Table[!prefixQ[paths[[i]],paths[[j]]],
                          {i,1,Length[paths]},{j,i+1,Length[paths]}];
(* R78 same current represented root (x=0,r=1,q=0), different
   local gain 1/2 and p=3; next x and rate differ in interpretation. *)
r78 = {Mod[0+1*1,3],Mod[0+2*1,3],Mod[1+1+0,3]};
If[!checks || !prefixFree || r78=!={1,2,2},
 Print["R77/R78 independent Mathematica FAIL"];Abort[]];
Print["R77/R78 independent binomial first-arrival and prefix-free check PASS"];
Print["Root witness: difference reaches root exactly at depth L"];
{examples,prefixFree,r78}
