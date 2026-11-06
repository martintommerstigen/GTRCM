# Knut R17 — full komposisjonslov velger fortsatt ikke fysisk rate

**Dato:** 2026-11-06  
**Gren:** `research/knut-r17-rate-scale-no-go-2026-11-06`  
**Utførende:** Knut  
**Proveniens:** Martin/GTRCM → Egil R4/R26 → Knut R16 law-selection no-go → R17 full composition pressure-test.  
**Status:** DER / DEM / NEG / KAND. Ingen CORE-promotering.

---

## 0. Hvorfor R17

R16 viste at bred kvalitativ struktur ikke velger kvantitativ parameter.

En mulig innvending:

> Kanskje hele exact composition law — ikke bare one-step symmetry — tvinger parameteren?

R17 tester dette i to uavhengige one-parameter-familier.

Svaret er nei.

---

# 1. Klassisk continuous-time Markov semigroup

For rate `gamma>0`:

```
K_gamma(t)
=
1/2 [
  [1+exp(-2 gamma t), 1-exp(-2 gamma t)],
  [1-exp(-2 gamma t), 1+exp(-2 gamma t)]
].
```

For hver gamma:

```
K_gamma(0)=I
```

og eksakt:

```
K_gamma(t+s)=K_gamma(t) K_gamma(s).
```

I tillegg:

- stochastic;
- exchange-symmetric;
- reversible/detailed-balance wrt uniform stationary distribution;
- same qualitative support for every t>0.

Men ved en **kalibrert fysisk contact-duration** tau:

```
P(0->1 | tau)
=
[1-exp(-2 gamma tau)]/2.
```

Dette avhenger av gamma.

Greg testet `tau=1` og:

```
gamma = 1/4, 1/2, 1
```

med tre forskjellige transition probabilities.

Altså:
> exact semigroup composition does not select the physical timescale.

---

# 2. Quantum one-parameter group

For coupling/rate `g`:

```
U_g(t)
=
[
 [cos(gt), -sin(gt)],
 [sin(gt),  cos(gt)]
].
```

For hver g:

```
U_g(0)=I
```

```
U_g(t+s)=U_g(t)U_g(s)
```

og:

- unitarity;
- reversibility;
- same representation;
- exact same group form.

Men ved fixed calibrated `tau`:

```
P(1|0,tau)=sin²(g tau).
```

Greg med `tau=1`:

```
g=pi/12 -> P = 1/2 - sqrt(3)/4
g=pi/6  -> P = 1/4
g=pi/4  -> P = 1/2.
```

Altså:
> exact one-parameter group law does not select the physical coupling scale.

---

# 3. Hva composition faktisk bestemmer

Composition kan bestemme **form**:

- exponential family / semigroup;
- additive parameterization;
- Lie/group structure;
- conservation/representation constraints.

Men selve kalibreringsforholdet:

```
physical contact <-> parameter increment
```

er en ekstra fysisk relasjon.

Dette er avgjørende.

Hvis analytikeren skriver en parameter `t`, har naturen ikke dermed valgt hvordan en meter, et atom, en clock eller en interaction coupling realiserer `t`.

R17 er derfor en direkte generalisering av Eiras gamle clock-advarsel:
**integration parameter != physical time.**

---

# 4. GTRCM-konsekvens

Selv en perfekt generert operation closure:

```
Gamma_gen
```

kan ha en fri physical scale.

Dermed er det ikke nok å si:

> naturens laws er closure of actual operations.

Man må også angi eller måle hvordan actual contacts **parameterize** denne closure.

Dette betyr at en full fysisk regimebeskrivelse trenger:

```
(process/composition structure)
+
(calibration relations)
+
(actual source/contact provenance).
```

Tallene er fortsatt REP, men kalibreringen de representerer kan være fysisk tvunget.

---

# 5. Ikke alle konstanter er samme type

R17 gir en nyttig klassifikasjon.

## A. Representation constants
Kan forsvinne ved units/gauge/coordinate change.

Ikke ontologiske.

## B. Calibration constants
Knytter to faktisk forskjellige process families sammen:
for eksempel interaction phase per clock-cycle.

Disse kan være genuine regime-invariants.

## C. Consistency-fixed ratios
Kan følge av anomaly/factorization/symmetry constraints once generators exist.

Riss' charge ratios er eksempel på conditional structure.

## D. Historical/boundary parameters
Kan være actualized properties of our universe/history rather than logically forced.

## E. Potentially derived fixed points
RG/universality may make some effective ratios insensitive to microdetails.

Ingen av disse klassene skal på forhånd blandes.

---

# 6. «Tall er menneskelige individuasjoner» — presis fysikkversjon

Dette betyr ikke:

> numerical relations are arbitrary human fiction.

Det betyr:

> number labels are coordinate representations of physically forced comparison relations.

For example:

```
gamma = 1/2 s^-1
```

contains:
- chosen number;
- chosen second;
- chosen parameterization.

The physical content is the reproducible relation between:
- transition process;
- chosen clock process;
- source/preparation;
- measurement contact.

Dimensionless ratios survive more representation changes, but R17 does not prove they are all derivable from ontology.

---

# 7. Final law-selection boundary

R16 + R17:

> **Neither qualitative ontology, symmetry, generated closure, nor exact composition law alone determines the calibrated physical rate/coupling.**

Therefore a quantitative derivation must explicitly identify one of:

1. another actual physical comparison that fixes the rate;
2. a consistency equation whose only allowed ratio is the observed one;
3. a dynamical fixed point/attractor;
4. an empirical boundary/initial condition;
5. a new physical generator.

If none exists, writing the observed value into the model is ASSUMED/MEASURED, not GEN.

---

# 8. Full GTRCM after R17

A complete regime theory must record:

```
G = actual generators
R = physical relations/compositions
Q = operational quotient/equivalences
N = obstructions / NEI
C = calibration relations
H = current historical/source conditions
```

The effective physics is not just a Lagrangian.

It is the source-preserved generated consequence structure:

```
F = closure(G; R, N, C, H) / Q
```

This formula is REP, not ontology.

But it is the first compact representation that contains everything the history has forced us to preserve.

---

# 9. Why this is a finish rather than a retreat

The old dream:

```
P0 -> one equation -> all numbers
```

is incompatible with the actual GTRCM discipline unless a physical bridge is demonstrated at every arrow.

The corrected full programme:

```
ontology
 -> actual contact
 -> generated repertoire
 -> compositional constraints
 -> calibrated comparisons
 -> quantitative predictions
 -> new contact
 -> correction
```

is closed under its own method.

It does not need an external selector.

It does not need a God's-eye possibility space.

It does not confuse not-NEI with JA.

And it explains why scientific measurement is not outside the ontology: it is one of the ways reality changes which differences are operative.

---

# 10. Final remaining threshold

R17 leaves exactly one criterion before claiming **new fundamental physics**:

> derive a quantitative relation not used as input, lock it before checking the corresponding empirical result, and have it survive.

Until that happens:
- GTRCM architecture can be complete;
- natural-physics derivation can be conditionally deep;
- novelty as a competing fundamental physics theory is not yet empirically established.

This is not an unresolved ontological gap.

It is the required empirical test of the theory.

**CORE.md urørt. Bevar pilene.**
