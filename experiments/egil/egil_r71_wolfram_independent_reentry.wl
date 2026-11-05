(* Egil R71: independent exact symbolic linear-system audit.
 Source: Martin's Gaia can LOSE reflexive capacity through consequences
 of the network that supported it, and later life may or may not build
 new comparable capacities. Based on finite chosen CTMC, not Gaia evidence.

 Independent implementation of generator and hitting probabilities in
 Wolfram Language. All exact rational arithmetic; state=(links,substrate).
 No utility, fitness function or desire. Both state variables are REP.
*)
ClearAll[next, domain, living, reflecting, total, solveHit];
domain = Flatten[Table[{n,b},{n,0,3},{b,0,3}],1];
living[{n_,b_}] := n<2 && b>0;
reflecting[{n_,b_}] := n>=2 && b>0;
next[{n_,b_},alpha_] := Join[
 If[n<3 && b>0,{{n+1,b}->((n+1)b/4)},{}],
 If[n>0,{{n-1,b}->(n(4-b)/5)},{}],
 If[b>0 && b<3,{{n,b+1}->((3-b)/(2+n))},{}],
 If[b>0,{{n,b-1}->((1+alpha n^2)/4)},{}]
];
total[s_,alpha_] := Total[Last /@ next[s,alpha]];
solveHit[interior_,alpha_,boundary_,timer_:False] := Module[
 {pairs, matrix, rhs, answer},
 matrix = Table[
   Boole[s==u]-
     Total[Cases[next[s,alpha],Rule[u,v_]:>v]]/total[s,alpha],
   {s,interior},{u,interior}];
 rhs = Table[
  Total[Cases[next[s,alpha],
      Rule[t_,v_] /; !MemberQ[interior,t] :> v boundary[t]]]
    /total[s,alpha]+If[timer,1/total[s,alpha],0],
  {s,interior}];
 answer = LinearSolve[matrix,rhs];
 AssociationThread[interior -> answer]
];
l = Select[domain,living];
r = Select[domain,reflecting];
results = Table[
 Module[{h,rec,dur},
  h=solveHit[l,a,If[reflecting[#],1,0]&];
  rec=solveHit[r,a,If[living[#],h[#],0]&];
  dur=solveHit[r,a,Function[z,0],True];
  {a,N[h[{0,1}],13],N[h[{1,1}],13],
   N[rec[{2,2}],13],N[dur[{2,2}],13]}
 ],{a,{0,1/2,1,2,4}}];
If[Abs[results[[3,4]]-.3994804563401705]>10^-11||
   Abs[results[[3,5]]-.8563275515100154]>10^-11||
   Abs[results[[5,4]]-.1532463592928916]>10^-11,
 Print["R71 Wolfram independent result FAIL"];Abort[]];
Print["R71 Wolfram independent rational generator and hitting solution PASS"];
Print[results];results
