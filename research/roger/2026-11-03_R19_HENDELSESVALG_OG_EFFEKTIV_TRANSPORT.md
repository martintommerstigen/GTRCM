# Roger R19 — identical reversible microcontact, inequivalent physical transport from event selection
2026-11-03. Martin Tømmerstigen GTRCM, Roger independent test after Eik R13–R16 and Roger R18. Status REP / exact conditional DER / DEM / NEG / OPEN. Not a micro-law GEN.

## Question
After Eik's conditional unique reversible gate F and R18's exact integer conservation, is an effective dynamical transport law automatically selected? NO. The scheduling of real events is an additional physical constraint, not a harmless implementation detail.

## Chosen four-state sector
On a single edge with a!=b and mediator m, Eik's F cycles through:
(0,1,0) -> (0,1,1) -> (1,0,0) -> (1,0,1) -> (0,1,0).
One contact is invertible. The node-only record is identical in states 0 and 1, but their FIRST possible forward-event node responses differ: state 0 changes only m, while state 1 exchanges the nodes. Therefore there is no autonomous homogeneous Markov model on node positions alone for all physical mediator initializations.

Choose explicitly a Poisson contact clock with rate gamma>0, and write mu=gamma*t. This is a separate REP with an external continuous time parameter, not the generation of GTRCM local time.

## Case A: forward-only actualization
Allow F at rate gamma but no F^-1 event. The four-state generator (row convention) is Q_F = S_F-I in units gamma. Solve p' = Q_F^T p, p(0)=(1,0,0,0). The exact probability that the node values have exchanged is:

    P_swap_F(mu) = [1 - exp(-mu)*(cos(mu)+sin(mu))]/2.

It has zero initial derivative, a damped oscillatory approach to 1/2 and overshoots equilibrium. The full Markov generator has a directional cycle and does NOT satisfy detailed balance, even though each individual F is invertible. Thus a reversible CONTACT is not a time-reversible STOCHASTIC CONTINUATION by virtue of invertibility alone.

## Case B: both orientations actualized symmetrically
Allow F and F^-1 each at rate gamma/2. Now Q_B=(S_F+S_F^-1)/2-I, with symmetric physical transition matrix and detailed balance at uniform stationarity. Exact solution from the SAME initial full-state:

    P_swap_B(mu) = [1 - exp(-mu)]/2.

It is monotone, with initial derivative 1/2 in mu. Both processes preserve uniform stationary distribution on four cyclic microstates, but exhibit different accessible physical histories, rates of effective transport and time reversibility.

## Other boundary regimes
If one physically re-prepares the mediator to m=0 before every forward event, node values NEVER exchange. If one re-prepares m=1 before every event, each event swaps nodes. These are different physical preparation/contact environments, not new consequences of the original reversible F alone. Resetting the physical register has to be accounted for in the full world, not simply hidden in a pure Markov rule.

## Exact independent verification
- Greg, SymPy 1.13.3, R19 SYMBOLIC ODE AND POISSON CHECKS PASS: both four-component p(mu) solve their full generators with p(0) and normalization; analytic P_swap identities; symbolic first derivatives and monotonicity control; 8 independent Poisson-series numeric checks; forward-only detailed-balance failure and symmetric bidirectional detailed balance.
- Wolfram independently verified the same forward and bidirectional four-component ODEs by exact symbolic cancellation and recovered both P_swap formulas.
- The FIRST R19 script version had an overly literal SymPy equality test on the derivative of P_swap_B; it failed because the equivalent expressions were not canonicalized. Corrected assertion uses simplify(diff - exp(-mu)/2)==0. Preserve this instrument/test correction; no change in physical claim.
- Full source: experiments/roger_r19_event_selection_transport_law.py. No empirical measurement of nature.

## Consequence for full GTRCM
A single reversible local law and even a complete orbit theorem DO NOT select the physical occurrence rate, event orientation, correlation structure, or statistical time arrow. Those are integral to the missing endogenously generated actualization mechanism. Invoking an external Poisson scheduler is a useful reference test, not the solution to P9 (not-NEI != JA).

An additional mathematical warning: the same locally invertible F does not imply that a stochastic process applying ONLY F events is time reversal invariant; the inverse local map may exist physically in algebra while its occurrence is prohibited or weighted differently by the actual event process.

Future physical trial: Give a source and an internal mediator clock separately observable time-indexed contact records and test forward/bidirectional discrimination, hidden memory and resource cost with independent instrument calibration. For RustWorld, retain both candidate laws until actual probe can distinguish them. Do not claim continuum hydrodynamics, gravity, Born or Standard Model.
