#!/usr/bin/env python3
"""Kime R78: A structural 'no extra substance' relation of composable
differential operations to Bianchi compatibility.

ASSUMED coordinate base R3 and standard so(3) 3x3 real skew matrices.
D_i=partial_i+[A_i,.] where A_x=y T1,A_y=z T2,A_z=x T3.
F_ij=partial_i A_j-partial_j A_i+[A_i,A_j].
Then D_x F_yz + D_y F_zx + D_z F_xy=0.
This is THE KNOWN NONABELIAN BIANCHI/JACOBI IDENTITY for any smooth
connection, not a selected Yang-Mills dynamical equation.
All three constituent covariant-derivative terms are individually
nonzero, so the result is a meaningful cancellation of contact order.
Physical space, Lie algebra, connection and fields ALL imported;
no GTRCM proof of GR or gauge group SU(2).
"""
import sympy as s
x,y,z=s.symbols('x y z',real=True)
O=s.zeros(3)
T1=s.Matrix([[0,0,0],[0,0,-1],[0,1,0]])
T2=s.Matrix([[0,0,1],[0,0,0],[-1,0,0]])
T3=s.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
T=(T1,T2,T3)
V=(x,y,z)
AM=(y*T1,z*T2,x*T3)
def bracket(A,B):return A*B-B*A
def F(i,j):
    return s.simplify(AM[j].diff(V[i])-AM[i].diff(V[j])
                      +bracket(AM[i],AM[j]))
def D(i,X):
    return s.simplify(X.diff(V[i])+bracket(AM[i],X))
def main():
    assert bracket(T1,T2)==T3
    assert bracket(T2,T3)==T1
    assert bracket(T3,T1)==T2
    Fxy,Fyz,Fzx=F(0,1),F(1,2),F(2,0)
    assert Fxy==-T1+y*z*T3
    assert Fyz==-T2+z*x*T1
    assert Fzx==-T3+x*y*T2
    terms=(D(0,Fyz),D(1,Fzx),D(2,Fxy))
    assert terms[0]==z*T1-y*T3
    assert terms[1]==x*T2-z*T1
    assert terms[2]==y*T3-x*T2
    assert all(t!=O for t in terms)
    assert sum(terms,O)==O
    abelian_only=sum((Fyz.diff(x),Fzx.diff(y),Fxy.diff(z)),O)
    assert abelian_only==z*T1+x*T2+y*T3
    assert abelian_only!=O
    print("ordinary derivative cyc sum is NONZERO:",abelian_only)
    print("Fxy=",Fxy)
    print("Fyz=",Fyz)
    print("Fzx=",Fzx)
    print("covariant cyclic derivative terms:")
    for t in terms:print(t)
    print("Bianchi cyc sum exactly zero; all terms nonzero")
    for sub in ({x:s.Rational(1,2),y:s.Rational(2,3),z:s.Rational(3,4)},
                {x:-2,y:3,z:5}):
        assert all(t.subs(sub)!=O for t in terms)
        assert sum((t.subs(sub) for t in terms),O)==O
    print("PASS exact nonabelian Jacobi/Bianchi with nonzero constituent terms")
    print("LIMIT: Bianchi is kinematic; no source equation D_i F_ij=J_j selected")
if __name__=='__main__':main()
