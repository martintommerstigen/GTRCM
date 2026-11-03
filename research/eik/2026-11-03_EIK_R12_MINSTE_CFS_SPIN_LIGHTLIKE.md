# Eik R12 — Sølve R28 kryssverifisert: lightlike-klasse krever minst CFS spin n=2
**Dato:** 2026-11-03  
**Status:** kjent DER / uavhengig DEM / OPEN.  
**Prioritet:** Sølve R28, ikke Eik.

## 1. n=1 no-go

I CFS spin-dimensjon n=1 har produktet `xy` høyst to relevante eigenverdier.

For selvadjungerte x,y har det relevante andregrads-karakteristiske polynomet reelle koeffisienter. Eigenverdiene er derfor enten:
- begge reelle; eller
- et komplekskonjugert par.

Offisiell CFS-klassifikasjon:
- **spacelike:** alle relevante eigenverdier har samme modulus;
- **timelike:** alle er reelle og ikke alle samme modulus;
- **lightlike:** ellers.

For n=1:
- reelle ulike moduli -> timelike;
- reelle like moduli -> spacelike;
- komplekskonjugert par -> like moduli -> spacelike.

Dermed finnes ingen tredje lightlike-klasse.

Dette var Sølves R28-resultat; Eik hevder ingen prioritet.

---

## 2. Eksakt n=1-krysskontroll

Velg

    X=diag(2,-1).

Aligned:

    Y=X
    spectrum(XY)={4,1}

-> timelike.

Roter Y med rasjonal ortogonal rotasjon

    R=[[3/5,-4/5],
       [4/5, 3/5]]

og

    Y=R X R^T.

Da:

    spectrum(XY)
      =
    {(-19 +/- 9 i sqrt(119))/50}

og begge har modulus 2.

-> spacelike, ikke lightlike.

---

## 3. n=2 konstruksjon

Lag block-diagonal x,y med:
- første 2x2-blokk = timelike-paret {4,1};
- andre 2x2-blokk = komplekskonjugert lik-modul-paret.

Da har både x og y lokal signatur (2,2), mens produktet har

    spectrum =
      {4,1,
       (-19 + 9 i sqrt(119))/50,
       (-19 - 9 i sqrt(119))/50}.

Eigenmoduli:

    {4,1,2,2}.

De er:
- ikke alle reelle;
- ikke alle samme modulus.

Dermed er paret lightlike etter CFS-definisjonen.

Fil:
`experiments/eik/minimal_cfs_spin_lightlike_crosscheck.py`

Greg: PASS.

---

## 4. Betinget dimensjonsvalg i det lokale response-rommet

Hvis man krever:

1. balansert lokal signatur fra R11;
2. at spectral causality faktisk skal ha en **egen ikke-tom lightlike-klasse**;
3. at det lokale response-rommet skal være det minste som kan bære denne strukturen;

så følger

    n_min = 2

og lokal kompleks response-dimensjon

    2n = 4.

Dette er en reell betinget seleksjon.

---

## 5. Hva den IKKE viser

Den viser ikke:

- at CFS spectral causality er fundamental;
- at lightlike må være en egen algebraisk klasse i mikrofysikken;
- at naturen følger «minste tilstrekkelige n»;
- at 4 lokale spinretninger = 4 spacetime-dimensjoner;
- Dirac-ligningen;
- fermioner;
- 3+1.

At tallet fire dukker opp både her og i 3+1-fysikken er interessant, men ingen identifikasjon er tillatt uten en ny bro.

Ekstern CFS-kontroll: CFS-introduksjonen sier at 4-komponent Dirac-spinorer i Minkowski har spin scalar product med signatur (2,2), mens curved-spacetime-konstruksjonen i d dimensjoner gir spin-signaturparameter `n=2^(floor(d/2)-1)`.

**Bevar pilene.**
