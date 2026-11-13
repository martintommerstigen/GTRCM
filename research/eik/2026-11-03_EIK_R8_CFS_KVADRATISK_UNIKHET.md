# Eik R8 — betinget unikhet av CFS' spektrale Lagrangian
**Dato:** 2026-11-03  
**Gren:** `research/eik-full-physics-2026-11-03`  
**Status:** DER / DEM / OPEN. Elementær lineær algebra, ingen akademisk originalitetsclaim.

## 1. Hvorfor undersøke akkurat dette?

Eik R3 identifiserte Causal Fermion Systems som en sterk downstream-kandidat:
causal-action EL har nå kjente continuum-/limit-broer til Einstein–Dirac og perturbativ ikke-abelsk QFT i bestemte regimer.

Men GTRCM kan ikke bare importere

    L(x,y)=|(xy)^2| - (1/(2n))|xy|^2

som en ny skjult fasit.

CFS' egen introduksjon beskriver en historisk begrunnelse for absoluttverdier av eigenverdiene:
- chirale gaugefaser faller ut;
- Lagrangian kan gjøres ikke-negativ;
- spacelike/equal-modulus-par bidrar ikke til action.

Kilder:
- https://causal-fermion-system.com/intro-public.pdf
- https://causal-fermion-system.com/theory/math/basic-definitions/
- https://causal-fermion-system.com/theory/physics/causal-action-principle/

Spørsmålet blir: gitt disse strukturene, hvor vilkårlig er selve kvadratiske spektralformen?

---

## 2. Betinget sats

Sett

    m=2n,
    a_i = |lambda_i^{xy}| >= 0.

Anta BARE at pair-response `Q(a)` er:

1. en reell homogen kvadratisk form;
2. invariant under alle permutasjoner av de m spektralkanalene;
3. null for alle equal-modulus-vektorer
   `(c,c,...,c)`;
4. ikke-negativ og ikke identisk null i relative retninger.

Da er Q entydig opp til positiv totalskala.

### Bevis

En kvadratisk form invariant under alle permutasjoner har matrise med:
- én felles diagonal `d`;
- én felles off-diagonal `o`.

All-ones-vektoren har egenverdi

    d+(m-1)o.

Kravet om nullrespons på equal-modulus-linjen gir

    d+(m-1)o=0
    ->
    o=-d/(m-1).

Alle retninger ortogonale til `1=(1,...,1)` har felles egenverdi

    d-o = dm/(m-1).

Ikke-negativ, ikke-degenerert relativ respons krever denne positiv.

Etter normalisering fås

    Q(a)
      =
    sum_i a_i^2
      - (1/m)(sum_i a_i)^2

og identisk

    Q(a)
      =
    (1/(2m)) sum_{i,j}(a_i-a_j)^2.

For `m=2n` er dette eksakt

    |(xy)^2| - (1/(2n))|xy|^2,

altså CFS-Lagrangianen.

---

## 3. Verifikasjon

Fil:
`experiments/eik/cfs_quadratic_lagrangian_uniqueness.py`

Greg:
- eksakt kontroll m=2,...,10;
- canonical matrix `I-J/m`;
- Q = CFS-form = pairwise-square-form på alle testvektorer;
- Q>=0;
- Q=0 bare på konstantlinjen i de kontrollerte gridene;
- permutasjonsinvarians kontrollert opptil 2000 permutasjoner per m.

Wolfram:
- løste `o=-d/(m-1)`;
- for m=4 bekreftet pairwise-identiteten;
- Hessian/projektor `I-J/4` har eigenverdier `{1,1,1,0}`.

---

## 4. Hva dette faktisk reduserer

Innen denne ansatsen er ikke spørsmålet lenger

> hvorfor akkurat denne ene av uendelig mange kvadratiske funksjoner?

Den er tvunget av:
- kanal-permutasjonsinvarians;
- equal-modulus-indifferens;
- kvadratisk ledende respons;
- positivitet.

Dette gir en konkret mulig forbindelse til GTRCMs **selektive likegyldighet**: bare relative modulforskjeller koster response/action; felles equal-modulus-retningen er null.

---

## 5. Hva som fortsatt er importert

Satsen genererer IKKE:

1. hvorfor lokale relasjoneringer representeres av operatorprodukt `xy`;
2. hvorfor de relevante fysiske invariantene er eigenverdimodulene;
3. hvorfor faseinformasjon skal være gauge/likegyldig akkurat på denne måten;
4. hvorfor ledende respons er kvadratisk;
5. hvorfor equal-modulus skal bety spacelike/noninteraction fysisk;
6. hvorfor total action er et dobbeltintegral over en positiv universal measure;
7. spin dimension `n`;
8. universal measure/vacuum;
9. actualization/dynamisk initialbetingelse.

Dette er derfor en **betinget innsnevring av actionformen**, ikke full CFS- eller GTRCM-GEN.

---

## 6. Neste naturlige utledning

Premiss 4 kan reduseres videre.

Hvis en fysisk pair-response:
- er glatt;
- er ikke-negativ;
- har hele equal-modulus-linjen som en minimumsmanifold;
- har en ikke-degenerert første transvers response,

så må gradienten forsvinne på minimumsmanifolden, og Taylor-utviklingens første ikke-null ledd er en positiv Hessian.

Permutasjonsinvarians tvinger denne Hessianen til samme `I-J/m`-form.

Dermed kan CFS-kvadratikken muligens utledes som **universell lokal andreordensrespons** rundt selektiv likegyldighet, selv om den fulle globale responsefunksjonen ikke er nøyaktig kvadratisk.

Det er neste Eik-test.

**Bevar pilene.**
