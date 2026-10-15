# Sigrid: the equation lost by scalar reduction

2026-10-15. Continues OPTICAL_RESPONSE.md. This calculation assumes the Einstein-Hilbert metric action as a comparison model. It derives consequences of that choice; it does not derive that action from GTRCM, identify a microscopic clock, or solve the coupled Q-ball interior with this new action.

## Motivation and explicit imported structure

The preceding scalar conformal model could give equality of total inertia and scalar charge but no null-ray bending. A separate isotropic metric audit found that clocks and weak slow fall leave the spatial response, and hence the leading optical coefficient gamma, undetermined.

For a concrete dynamical check, assume a four-dimensional Lorentzian metric with Einstein-Hilbert action plus minimally coupled matter. In the exterior region use a static representative
ds^2=-N^2 dt^2+h_ij dx^i dx^j.
The Einstein vacuum equations reduce to
R[h]=0,
Delta_h N=0,
D_i D_j N=N R_ij[h].
Some of these equations are dependent under traces; the trace-free part of the last equation is not supplied by the first two scalar equations. A static exterior representative concerns the chosen effective metric, not a claim that every process or source is physically inactive.

Primary mathematical reference: M. T. Anderson, 'On the Structure of Solutions to the Static Vacuum Einstein Equations', arXiv:gr-qc/0001018; related static-vacuum discussion arXiv:1502.04646. This note independently computes the spherical expressions below.

## Two scalar equations do not fix gamma

Use h_ij=Psi^4 delta_ij and W=N Psi, with positive Psi and N in the exterior region considered. The conformal curvature identity is
R[h]=-8 Psi^(-5) Delta Psi.
The lapse equation is
Delta_h N=Psi^(-6) div(Psi^2 grad N).
Since
Delta(N Psi)=Psi Delta N+2 grad Psi dot grad N+N Delta Psi,
the two scalar equations imply
Delta Psi=0, Delta W=0.
With asymptotic Psi,W ->1, spherical solutions are
Psi=1+a/r, W=1+b/r,
N=(r+b)/(r+a), p=2 log(1+a/r), q=-log N.

At large r,
q=(a-b)/r+O(r^-2), p=2a/r+O(r^-2).
Thus A=a-b and gamma=2a/(a-b). Fixing A fixes the leading clock and weak slow-fall scale, while gamma remains free under these two scalar equations. The family here is not the exponential family from OPTICAL_RESPONSE.md, though it has the same first-order parametrisation.

There is a direct variational warning. In the time-independent sector the bulk gravitational action, after handling the lapse Laplacian as a boundary term, is proportional to integral N sqrt(h) R[h]. Restricting h to conformal form before variation gives a bulk term -8 integral W Delta Psi, or after integration by parts 8 integral grad W dot grad Psi. Its restricted variations recover only the two harmonic equations. The radial versus tangential variations excluded by that restriction contain an additional condition. This is a demonstration of a lost equation in this particular premature reduction, not a general assertion that symmetry reduction always fails.

## The remaining tensor condition

Define H_ij=D_iD_j N-N R_ij[h]. For p=2 log(1+a/r), the Euclidean radial and unit tangential components are
R_rr=-2p''-2p'/r,
R_tt=-p''-3p'/r-(p')^2,
(D^2N)_rr=N''-p'N',
(D^2N)_tt=N'/r+p'N'.
Substitution gives exactly
H_rr=2(a+b)/[r(r+a)^2],
H_tt=-(a+b)/[r(r+a)^2].
Their trace vanishes, so the scalar lapse condition cannot detect this residual. The full tensor equation requires b=-a. For nonzero A this gives
a=A/2, b=-A/2, gamma=1.

Consequently
N=(1-A/(2r))/(1+A/(2r)),
S=Psi^2=(1+A/(2r))^2,
and the relation from the preceding optical audit is recovered dynamically within the assumed Einstein action:
p=q-2 log cosh(q/2).
This calculation explains which extra equation selects it in GR. It is not evidence that the original GTRCM axioms already imply GR.

## Independent numerical residual calculation

tensor_constraint.py evaluates curvature and covariant Hessian components from five-point finite differences of N,p, then solves H_rr=0 numerically with the leading clock scale fixed to A=1. It also compares the residuals with the independently simplified expressions above.

At r=5:

| gamma | a | b | scalar residuals | exact H_rr |
|---|---|---|---|---|
|-1|-.5|-1.5|zero analytically|-.039506172840|
|0|0|-1|zero analytically|-.016000000000|
|.5|.25|-.75|zero analytically|-.007256235828|
|1|.5|-.5|zero analytically|0|
|2|1|0|zero analytically|.011111111111|

Finite-difference scalar residuals were below 2e-10 in this sample. The nonzero tensor residuals were plainly resolved. Numerical roots at r=3,5,10 with steps .02,.01,.005 gave gamma within 6e-9 of 1. At the smallest step and largest radius, roundoff worsens rather than improves the result; the stated check is not an arbitrary-decimal precision claim. Full values are in tensor_constraint_results.json.

For the resulting exterior clock function the code also checks
Delta q=tanh(q/2)|grad q|^2,
as obtained in OPTICAL_RESPONSE.md. The harmonic variable is 2tanh(q/2)=A/r, not q itself at finite amplitude.

## Connection to the existing transport representation

A general isotropic scalar transport action can be written locally as
Ltransport=1/2[A(x) phi_t^2-B(x)|grad phi|^2].
If its principal part is represented by the same metric as above, then
A=S^3/N=exp(q+3p), B=NS=exp(-q+p).
Thus
q=(log A-3 log B)/4,
p=(log A+log B)/4,
n=sqrt(A/B)=exp(p+q).

The symbols A,B in this paragraph are transport coefficients, not the source-length A=a-b or a graph incidence matrix. Both transport coefficients are assumed positive. This is an algebraic reconstruction of the principal part in the stated coordinates; it does not generate their dynamics, physical units, or an operational clock by itself.

The old conformal completion p=-q gives A=B=exp(-2q), so its characteristic cone is unchanged. The weak-field gamma=1 choice p=q gives A=exp(4q), B=1 in that specific parametrisation. Choosing those coefficients reproduces a propagation response, but it does not select a self-consistent gravitational action.

In GTRCM's local-transport track a directional coupling has second moments proportional to sum_e w_e e_i e_j. Its trace is a scalar summary; removing its trace-free part can discard a physically operative distinction. The Einstein comparison gives a concrete example where the discarded distinction is exactly what fixes the relation between clock response and optical response. This is a methodological bridge, not an identification of graph weights with the Einstein metric.

## What is established and what remains open

The optical coefficient can be selected by a local tensor equation in a complete assumed metric theory; it need not be independently fitted. Scalar curvature and lapse equations alone underdetermine it. The further GTRCM task is to derive the local temporal/spatial transport structure and its response law, preserving directional sensitivity and source backreaction. The selected Einstein action imports that answer at the effective level. A full GTRCM derivation must supply its justification or produce a different dynamics with comparable checks.

The earlier flat-background Q-ball interior and its scalar-field energy identities are not automatically solutions of the metric theory assumed here. Interior solutions, stability, moving-source response, and finite closed-reference dynamics remain to be computed under a common action.
