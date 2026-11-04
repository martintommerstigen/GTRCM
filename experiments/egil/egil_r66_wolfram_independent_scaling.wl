(* Egil R66: independent high-precision finite ER connectivity and sensing.
   Known threshold theorem: p=(log n+c)/n, Pconn -> exp(-exp(-c)).
   CTMC contact-rate scaling and 2%-sensor error are CHOSEN REP.
   First 65-digit recurrence FAILED under cancellation in 200 steps;
   300 input digits restore sufficient propagated significance (verified).
   Source: Martin GTRCM -> Kime R37 -> Egil R59-R65 -> R66.
*)
ClearAll[conn, dScaled, cp, cm, noise, q, kl];
conn[n_Integer,c_]:=Module[
 {p=N[(Log[n]+c)/n,300], arr=ConstantArray[0,n],r,m},
 arr[[1]]=1;
 Do[
   arr[[m]]=1-Sum[
     Binomial[m-1,k-1] arr[[k]] (1-p)^(k (m-k)),
     {k,1,m-1}],{m,2,n}];
 N[arr[[n]],18]
];
dScaled = Exp[-8/5] Sinh[2/5];
cp=Exp[-6/5];
cm=Exp[-2];
noise[n_,e_]:=(1-2e)^n;
q[c_,n_,e_]:=(1+c noise[n,e])/2;
kl[p_,r_]:=p Log[p/r]+(1-p) Log[(1-p)/(1-r)];
result = {
 {3,N[conn[3,0],16]}, (* p=(log3)/3, not 1/2 *)
 {100,N[conn[100,0],16]},
 {200,N[conn[200,0],16]},
 {200,N[conn[200,-2],16]},
 {200,N[conn[200,2],16]},
 N[dScaled,18],
 N[conn[200,0]*dScaled*noise[200,1/50],16],
 N[conn[200,0]*dScaled*noise[200,1/200],16],
 N[8 (1/10)^2/(conn[200,0]*kl[q[cp,200,1/50],q[cm,200,1/50]]),13]
};
Print["R66 Wolfram high precision check outputs"];
Print[result];
If[
 Abs[result[[3,2]]-0.3832666]>10^-6
 || Abs[result[[4,2]]-0.0005786]>10^-6
 || Abs[result[[7]]-0.0000090460]>10^-8,
 Print["R66 independently replicated values FAIL"];Abort[]
];
Print["R66 independent high-precision connectivity/scaling PASS"];
result
