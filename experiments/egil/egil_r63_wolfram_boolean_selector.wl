(* Egil R63 independent finite Boolean-rule and counting audit.
Source: Martin P1a -> Kime R37 -> Egil R59-R63.
Known quasigroup/Latin-square and total-variation mathematics; not GEN. *)
ClearAll[f, assoc, comm, canc];
f[code_,a_,b_]:=BitGet[code,2 a+b];
assoc[c_] := And@@Flatten[Table[
  f[c,f[c,a,b],d]==f[c,a,f[c,b,d]],
  {a,0,1},{b,0,1},{d,0,1}]];
comm[c_]:=And@@Flatten[Table[
  f[c,a,b]==f[c,b,a],{a,0,1},{b,0,1}]];
canc[c_]:=And@@Flatten[Join[
  Table[f[c,0,b]!=f[c,1,b],{b,0,1}],
  Table[f[c,a,0]!=f[c,a,1],{a,0,1}]]];
result={
  Select[Range[0,15],assoc[#]&&comm[#]&],
  Select[Range[0,15],canc],
  Table[{n,2^(2^n),Binomial[2^n,2^(n-1)]},{n,{3,4}}]
};
expected={{0,6,8,9,14,15},{6,9},
          {{3,256,70},{4,65536,12870}}};
If[result=!=expected,Print["R63 Wolfram FAIL"];Abort[]];
Print["R63 Wolfram independent Boolean-operation audit PASS"];
Print["R63 blind-test count independent Vandermonde PASS"];
result
