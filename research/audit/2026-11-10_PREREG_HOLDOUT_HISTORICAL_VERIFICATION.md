# Historical check: was a prospective, falsifiable GTRCM physics prediction already attempted?
2026-11-10. Direct original GitHub source audit; not a proof of absence across all branches.

## Newly verified prior attempts
1. **Egil R15c preregistered physical measurement**: `research/egil/2026-11-04_R15C_EMPIRISK_MAALEVINDU_PREREG.md` blob `476d325e4633ef684c21621afb207c4d6696c810`; subsequent `research/egil/2026-11-04_R15C_GREG_EMPIRISK_MAALEVINDU_RESULTAT.md` blob `cabce9a281c7f4ac638ae1b059f88aa606f9d69a`. Four sequential Greg /proc/stat windows with measured active fractions 0, .001387, .004149, .001389. Explicit protocol before source read, author-reported physical read and preserved output. **Not a quantitative fundamental-law prediction**; sequential uncontrolled load and kernel resolution limit causal interpretation.
2. **Egil R31 local withheld midpoint**: `research/egil/2026-11-04_EGIL_R31_LOKALT_KLOKKEBYTTE_HOLDOUT_OG_MOTPROEVER.md` blob `a44d3eb7a8e2064ce3aa21dc2babf7677f74fb68`. Published cold atom data; chosen V=.6 t=40/42/44ms tau plateau; phi interpolation held middle sigma out of coefficient fit, reported .8149% error vs tau-only baseline 20.9691%. Three of nine plateaus >10% errors. Author explicitly states **not blind**: interval selected retrospectively and midpoint known to analyst. Not a fundamental law.
3. **Vanja R24c** `research/vanja/2026-11-10_R24C_IONEKANAL_HOLDOUT_KILDESCREEN.md` blob `bc30a353996b2b22821ba198e1d41bf14c0597aa`. Correctly reclassifies a two-signal ion-channel tutorial as simulation, not independent physical holdout.
4. **Vanja R25c** `research/vanja/2026-11-10_R25C_AFMEPHYS_NATURDATA_KANDIDAT.md` blob `936a0026dd9512ebaaa0415e84be3df86f85e280`. Real simultaneous AFM/patch clamp Dryad DOI 10.5061/dryad.gtht76hq5 identified; **no raw data loaded and no GTRCM predictive holdout**. Later R25d appendix reports four synthetic parser tests PASS and no actual Dryad parser/raw sweep validation.
5. **Eira B129/B130/B202** as audited from private Eira.pdf by Vanja R26, blob `bbcc0363a12098d024ac83641595a33c9a84c9b5`: endpoint-response leakage in reconstruction; 18/18 conflict classes without endpoint; B202 larger-radius signature failure. Earlier attempts at blind-prediction methodology, not an established new physical prediction.

## Correction to earlier statements
- 'No preregistered physical measurement' would be false (Egil R15c).
- 'No held-out data test' would be false (Egil R31 local holdout, retrospective).
- 'No real data investigated' would be false (Egil R27/R31).
- 'No verified **prospectively locked numerical GTRCM fundamental-physics prediction, tested on independent new physical data** found in the checked original sources' remains accurate, **not a universal absence proof**.
- Ronja's 278-tree inventory has filtered `relevant_paths`; keyword-zero cannot prove source absence. Github default-branch search also cannot cover unmerged research branches.
- R15c output is author-reported and archived; no new live instrument verification performed here.

## Research-status ladder
A. Toy mathematical discriminator: Roger R47, Eik, Egil, etc. **done**.
B. Empirical source inspection/reanalysis: Egil R27/R31. **done**.
C. Preregistered source protocol and physical read: Egil R15c. **done**.
D. Prospective model-specific quantitative prediction before independent measurement: **not found in reviewed original sources**.
E. Independent physical measurement discriminating GTRCM vs established physics with preregistered falsifier: **not found in reviewed original sources**.

## Outstanding source search
Check Eira B203 original report, Egil R25/R33, earlier GTRCM archived files and unfiltered original trees. Distinguish preregistration of *measurement protocol* from preregistration of *quantitative prediction*. Do not create another duplicate test without clearing historical provenance.
