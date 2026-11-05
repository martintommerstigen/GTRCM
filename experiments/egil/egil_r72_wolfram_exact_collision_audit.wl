(* Egil R72 independent Wolfram exact symbolic audit.
   Martin's "utelukkelse" and different micro/macro consequences,
   GTRCM P1a/P6/P7/P9, Eik/Kime/Andreas -> Egil R70/R72.
   All physical laws and two named projectile source probes are
   imported REPRESENTATIONS, NOT emergent GEN physics. *)
ClearAll[collision, m, M, u, v, a, first, second, test];
collision[M_,m_,V_,u_] :=
  {((M-m)V+2m u)/(M+m),
   ((m-M)u+2 M V)/(M+m)};
a=(M-m)/(M+m);
first=collision[M,m,0,1];
second=collision[M,m,first[[1]],-a];
test=FullSimplify[{
 first[[1]] == 2 m/(M+m),
 first[[2]] == -a,
 second == {0,1},
 M first[[1]] + m first[[2]] + m (-a) == m-m a,
 (M first[[1]]^2+m first[[2]]^2+m a^2)/2 == m(1+a^2)/2,
 0 == second[[1]],
 ((1+Cos[Pi])/2)==0,
 ((1+0 Cos[Pi])/2)==1/2,
 Sqrt[1+(1*2/(2*1*1^2))^2]==Sqrt[2]
},Assumptions->{M>m>0}];
If[!And@@test,Print["R72 Wolfram exact check FAIL: ",test];Abort[]];
Print["R72 independent symbolic 2-collision, conserved energy, "
      <>"coherent quantum exclusion and free dispersion PASS"];
{first,second,test}
