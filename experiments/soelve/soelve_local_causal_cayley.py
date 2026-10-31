#!/usr/bin/env python3
"""Exact causal audit of the simultaneous Cayley generator.

Global Cayley of a local graph derivative generally becomes NONLOCAL.
Repair: compose only physically local two-site Cayley events. Disjoint
events commute; overlapping ones need a physical causal order.
No fundamental ontology or Einstein equation is assumed.
"""
import json
from fractions import Fraction as Q
from pathlib import Path

N=8
q=Q(1,2)
R=((Q(15,17),Q(-8,17)),(Q(8,17),Q(15,17)))

def eye(n):
 return [[Q(int(i==j)) for j in range(n)] for i in range(n)]
def mul(A,B):
 return [[sum((A[i][k]*B[k][j] for k in range(len(B))),Q(0))
          for j in range(len(B[0]))] for i in range(len(A))]
def inv(A):
 n=len(A)
 M=[list(A[i])+eye(n)[i] for i in range(n)]
 for k in range(n):
  p=next(i for i in range(k,n) if M[i][k]!=0)
  M[k],M[p]=M[p],M[k]
  d=M[k][k];M[k]=[v/d for v in M[k]]
  for i in range(n):
   if i==k:continue
   f=M[i][k]
   M[i]=[a-f*b for a,b in zip(M[i],M[k])]
 return [row[n:] for row in M]
def trans(A):return [list(r) for r in zip(*A)]
def graph_generator():
 J=[[Q(0) for j in range(N)] for i in range(N)]
 for i in range(N-1):
  J[i][i+1]=-q
  J[i+1][i]=q
 return J
def global_cayley():
 J=graph_generator()
 M=[[Q(int(i==j))-J[i][j]/2 for j in range(N)] for i in range(N)]
 P=[[Q(int(i==j))+J[i][j]/2 for j in range(N)] for i in range(N)]
 return mul(inv(M),P)
def edge_gate(i):
 U=eye(N)
 for x,a in enumerate((i,i+1)):
  for y,b in enumerate((i,i+1)):U[a][b]=R[x][y]
 return U
def apply(A,x):
 return [sum((a*b for a,b in zip(row,x)),Q(0)) for row in A]
def norm(x):
 return sum((v*v for v in x),Q(0))

def run():
 C=global_cayley()
 assert mul(trans(C),C)==eye(N)
 x=[Q(1)]+[Q(0)]*(N-1)
 y=apply(C,x)
 global_support=[i for i,v in enumerate(y) if v!=0]
 assert global_support==list(range(N))
 assert y[7]!=0 # spatially remote change in ONE implicit global update
 assert norm(y)==1

 # Two locally ordered event matchings: at most two edges per complete sweep.
 E=eye(N); O=eye(N)
 for i in (0,2,4,6):E=mul(edge_gate(i),E)
 for i in (1,3,5):O=mul(edge_gate(i),O)
 U=mul(O,E)
 assert mul(trans(U),U)==eye(N)
 z=apply(U,x)
 local_support=[i for i,v in enumerate(z) if v]
 assert local_support==[0,1,2]
 assert norm(z)==1

 # Algebraic Bell-style causal independence applies only to disjoint contacts.
 A,B,D=edge_gate(0),edge_gate(1),edge_gate(3)
 assert mul(A,D)==mul(D,A)
 assert mul(A,B)!=mul(B,A)
 left=apply(mul(A,B),[Q(int(i==1)) for i in range(N)])
 right=apply(mul(B,A),[Q(int(i==1)) for i in range(N)])
 assert left!=right

 res={'status':'exact conditional REP/DER/NEG; graph and local gate chosen',
       'global_implicit_cayley':{'vertex_count':N,
              'one_step_support_from_vertex0':global_support,
              'remote_vertex7_amplitude':str(y[7]),
              'norm_preserved':True,'strict_one_edge_locality':False},
       'layered_contact_composition':{'one_sweep_support_from_vertex0':local_support,
              'norm_preserved':True,'at_most_two_graph_edges_per_two_layers':True,
              'disjoint_gates_commute':True,'overlapping_gates_do_not_commute':True},
       'lesson':'Unitarity plus skew reciprocity does NOT imply spatial causality. A global implicit Cayley update is nonlocal; local-event composition restores a finite dependence cone but needs physically instantiated order for overlapping events.'}
 Path('local_vs_global_cayley.json').write_text(json.dumps(res,indent=2)+'\n')
 print('PASS: global Cayley preserves norm but instantly reaches vertex 7.')
 print('PASS: local-event composition preserves norm; support confined to 0,1,2.')
 print('PASS: disjoint contacts commute; overlapping contacts do not.')
 return res
if __name__=='__main__':run()
