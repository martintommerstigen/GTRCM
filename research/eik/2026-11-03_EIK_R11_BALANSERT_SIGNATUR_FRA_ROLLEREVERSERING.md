# Eik R11 — balansert lokal signatur fra reversibel responsreversering
**Dato:** 2026-11-03  
**Status:** DER / DEM / OPEN.  
**Ingen påstand:** P6 beviser ikke automatisk anti-isometri.

## 1. Problem

R10 viste:

    history Hilbert H
      + lokal evalueringskanal E_x
      + lokal indefinit form J
      ->
    F_x=-E_x^* J E_x

med riktig CFS-type rank/signature og lokal gauge-invarians.

Men J var importert.

CFS motiverer `(2,2)` i 3+1 fra det Lorentz-invariante Dirac-spinorproduktet. GTRCM trenger en mer upstream forklaring dersom CFS skal være fixed point og ikke input.

---

## 2. Betinget sats

La J være en ikke-degenerert Hermitisk/symmetrisk lokal responsform med inertia

    (p,q).

Anta at det finnes en fysisk reversibel rollebytte-transformasjon R slik at

    R^* J R = -J.

Fortolkningen kan være:

> når de to komplementære rollene i en gjensidig hendelse byttes, reverseres orienteringen/signen på den lokale responsformen.

Dette er et **nytt fysisk kandidatpremiss**, ikke noe P6 alene allerede beviser.

Ved Sylvesters treghetslov har kongruente former samme inertia.

Men

    inertia(J)  = (p,q)
    inertia(-J) = (q,p).

Hvis

    J ~ -J

via invertibel R, må

    (p,q)=(q,p),

altså

    p=q=n.

Dermed tvinges en balansert indefinit signatur

    (n,n).

---

## 3. Omvendt konstruksjon

For

    J = diag(I_n,-I_n)

velg block-swap

    R = [[0,I_n],
         [I_n,0]].

Da

    R^2=I
    R^*JR=-J.

Så balansert signatur er ikke bare nødvendig, men har en eksplisitt involutiv rolle-reversering.

---

## 4. Eksakt kontroll

`experiments/eik/balanced_signature_from_role_reversal.py`

Greg:
- n=1,...,6: eksakt `R^TJR=-J`, `R^2=I`;
- negative kontroller (1,0), (2,1), (3,1), (3,2), (4,1): inertia skifter ved `J->-J`, derfor anti-isometri umulig ved Sylvester.

Wolfram:
- uavhengig eksakt kontroll n=1,...,4.

---

## 5. GTRCM-betydning

Dette gir en mulig fysisk forklaring på **hvorfor positiv og negativ lokal respons må komme i like mange retninger**, uten først å anta en Dirac-spinor.

Men det kritiske premisset er fortsatt åpent:

> Skal bytte av kilde/mottaker, påvirker/påvirket eller observasjon/reaksjon faktisk representeres som en sign-reverserende anti-isometri på det lokale responseproduktet?

P6 sier at observasjon og reaksjon er én gjensidig virksom hendelse; det er for svakt alene til å gi akkurat denne algebraen.

Derfor:
- balansert signatur: DER gitt anti-isometri;
- anti-isometri som naturregel: OPEN GEN.

---

## 6. Neste spørsmål

Selv med `(n,n)` står n fritt.

Sølve R28 viste tidligere en relevant strukturell grense:
- CFS spin n=1 har ingen egen lightlike spectral class;
- n=2 kan ha det.

Eik skal bare kryssverifisere dette og undersøke om et **minste tilstrekkelig responsrom** kan velge n=2 uten å late som minimalitet er bevist av P0.

**Bevar pilene.**
