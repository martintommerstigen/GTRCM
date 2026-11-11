# R47 / C66 — Instrument-induced apparent symmetry, an explicit control of Riss R7c

**2026-11-11 · G2/G3/G4 · REP / DER-known / DEM / NEG; NOT GEN/EMP.**

## Historical priority

The original [Riss R7c](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r7-streng-lovseleksjon-2026-11-06/research/riss/2026-11-06_RISS_R7C_SYMMETRIEN_IKKE_GRATIS.md), blob `37a76ba191af43279e9824a9c1ab436104f70c0d`, already proved that the two corrected uninstrumented generators A=(1/2,2) and B=(3/4,3/2) have exactly the same full D4 automorphism group of order 8, while the complete qualitative support has S4 of order 24. Riss **also already specified** the instrument gain pairs that map both sources to (1,1). Thus the following is a **direct logical consequence of Riss's original numbers**, not a new theorem, physical law or historical priority claim. This note is a newly explicit computational cross-check of the instrument's effect on the *full observed dynamical symmetry*, not a discovery of S4 versus D4.

## Conditional exact result

Using the same chosen four-state generator `Q(a,b)`:
- uninstrumented A and B each have full `Aut(Q)=D4`, 8 permutations;
- the instrumented baseline `Q(1,1)` has full `Aut(Q)=S4`, 24 permutations;
- another relative contact setting `Q(2,3/2)` again has full `D4`, 8 permutations.

The **apparent full symmetry of the measured dynamics** can therefore increase from D4 to S4 under a chosen instrument and decrease under another setting, even when the underlying uninstrumented source is unchanged. An observed S4 should not be promoted to an ontological source symmetry without source/contact provenance. This is a method-level negative control, not a claim that every physical instrument inflates symmetry.

## Reproduction

`python3 research/vanja/r47/test_r47_contact_symmetry_inflation.py` enumerates all 24 permutations and checks every generator entry, using exact `fractions.Fraction` arithmetic. **5/5 PASS locally**, 2026-11-11; source SHA-256 `4cc8c96b324fa16ebfa7d2598d05d4eda55637c0237543fd52762ad7c8724e65`. The R47 CI workflow was amended to run both C65 and C66 controls; hosted status must be checked at its latest commit. The source Riss R7c was **re-read after the test** and the historical priority was retained.

**Physical blocker:** no independently calibrated instrument gain, natural source or blind natural holdout. The counterexample shows what *could* go wrong with source symmetry inference under this representation; it does not establish a new GTRCM selection principle. `CORE.md` unchanged.
