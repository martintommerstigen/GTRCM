# Eik R9 — lokal CFS-form fra glatt selektiv likegyldighet
**Dato:** 2026-11-03  
**Gren:** `research/eik-full-physics-2026-11-03`  
**Status:** DER / DEM / NEG / OPEN. Kjent Taylor-/symmetrialgebra anvendt på GTRCM/CFS-broen.

## 1. Premisset fra R8 kan svekkes

R8 antok globalt at pair-responsen var en homogen kvadratisk form av spektralmodulene

    a_i = |lambda_i|.

Det var nok til å gjøre CFS-formen unik opp til skala.

Men fundamental mikrofysikk trenger ikke være nøyaktig kvadratisk. Vi trenger bare spørre hva som er den **første lokale responsen** når et system forlater en likegyldighetsmanifold.

---

## 2. Betinget lokal sats

La

    L : R^m -> R

være C^2 i en omegn av linjen

    M = {c * 1 : c in I},
    1=(1,...,1).

Anta:

1. `L(a)>=0`;
2. `L(c1)=0` for alle c i intervallet;
3. L er invariant under alle permutasjoner av de m kanalene.

Da:

### A. Førsteordensresponsen forsvinner

Hvert punkt på M er et minimum av en ikke-negativ funksjon, derfor

    grad L(c1)=0.

### B. Hessianen har bare to mulige koeffisienter

Permutasjonsinvarians gjør Hessianen H invariant under hele S_m.

Dermed må H ha:
- én felles diagonalverdi;
- én felles off-diagonalverdi.

Ekvivalent:

    H = alpha I + beta J.

### C. Fellesmodul-retningen er null

Siden `grad L(c1)=0` for alle c, differensiering langs M gir

    H 1 = 0.

Dermed

    alpha + m beta = 0

og

    H = alpha (I - J/m).

### D. Positivitet

Fordi c1 er et minimum er H positiv semidefinit, så

    alpha >= 0.

Hvis første transversale respons er ikke-degenerert:

    alpha > 0.

Da blir Taylor-leddet

    L(c1+delta)
      =
    (alpha/2)
    [sum_i delta_i^2 - (1/m)(sum_i delta_i)^2]
      + o(||delta||^2).

Dette er eksakt CFS-variansformen, opp til positiv skala, som **universell lokal andreordensrespons**.

---

## 3. Eksakt kontroll og negativt moteksempel

Fil:
`experiments/eik/smooth_indifference_cfs_hessian.py`

For m=4 ble fire glatte permutasjonsinvariante, ikke-negative funksjoner med samme nullmanifold kontrollert.

Tre ikke-degenererte eksempler:

    L1 = Q
    L2 = Q + (7/5) Q^2
    L3 = exp(Q)-1

med

    Q = sum a_i^2 - (sum a_i)^2/4.

Alle tre har på equal-modulus-linjen eksakt Hessian

    2 (I-J/4)

altså matrisen

    [ 3/2 -1/2 -1/2 -1/2
     -1/2  3/2 -1/2 -1/2
     -1/2 -1/2  3/2 -1/2
     -1/2 -1/2 -1/2  3/2 ].

På den transversale banen delta=(1,-2,3,-2):

    Q                    = 18 eps^2
    Q+(7/5)Q^2          = 18 eps^2 + (2268/5)eps^4
    exp(Q)-1             = 18 eps^2 + 162 eps^4 + ...
    
Den lokale andreordenen er identisk selv om global respons er forskjellig.

### NEG

Velg

    L4 = Q^2.

Den er:
- glatt;
- ikke-negativ;
- permutasjonsinvariant;
- null på nøyaktig samme equal-modulus-manifold.

Men Hessianen på manifolden er identisk null og

    L4 = 324 eps^4

på samme bane.

Dermed følger ikke kvadratisk respons av likegyldighet alene.

**Nødvendig ekstra betingelse:** en ikke-degenerert andreordens transvers respons.

Greg: PASS.  
Wolfram: uavhengig bekreftelse av samme tre Hessianer og null-Hessian for Q^2.

---

## 4. GTRCM-betydning

R8/R9 reduserer CFS-actionens lokale arbitraritet betydelig.

Hvis GTRCM kan generere et regime der:

- lokale fysiske responskanaler beskrives av en uordnet spektralmodulvektor;
- fellesmodulendring er selektivt likegyldig;
- relative forskjeller gir en glatt ikke-degenerert respons,

så følger CFS' lokale spektrale kvadratikk **uten** å postulerere akkurat dens koeffisienter.

Dette er nærmere en fysisk utledning enn å importere hele actionen.

---

## 5. Det nye hovedgapet

Det mest konkrete gjenværende upstream-spørsmålet er nå:

> Hvorfor skulle GTRCMs histories-/GNS-representasjon gi lokale fysiske korrelasjonsoperatorer hvis relevante parvise invariantdata er eigenverdimodulene til operatorproduktet?

CFS har en standard konstruksjon:

    local evaluation Psi(x)
      ->
    local correlation operator
      x = -Psi(x)^* Psi(x).

Dette bør nå rekonstrueres fra Eiks history-response-Hilbert som en **representasjonsbro**, med eksplisitt merking av hva som fortsatt må antas.

**Bevar pilene.**
