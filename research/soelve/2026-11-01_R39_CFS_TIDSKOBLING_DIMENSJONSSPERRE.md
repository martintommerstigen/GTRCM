# SISTE STATUS: R40 reparerer R39-sperren på et begrenset variasjonsnivå

**2026-11-01 · [R40 full forskningsrapport](./2026-11-01_R40_TIMELIKE_FELLES_UNIVERSALMAAL_VEKTMINIMUM.md) · [RUN_R25_R40.py](../../experiments/soelve/RUN_R25_R40.py)**

**70 av 70 automatiserte R25–R40-tester BESTÅTT på både Greg og Mac.** R40 bruker H=C³, to rank2 CFS-operatorer med samme spor og timelike ikke-null temporal C. EN positiv to-støtte universalmål-rho har et EKSAKT unikt INDRE minimum når BARE vekten lambda får variere, med lambda*=21515/222121, S*=592091908/1249430625, og T<2. Under global konjugasjon snus C, men S og T er uendret. Denne MODELLEN reparerer R39s rent algebraiske representasjonssperre uten å overstyre R39-teoremet.

**KRITISK NEG/OPEN:** Dette er IKKE globalt CFS-minimum over hele operator-F, ikke CFS dynamisk måleinstrument med fysisk endret kilde og felt, og ikke GTRCMs genererte universelle mikrohendelsesregel. Ikke kopier resultatet inn i CORE. R40 er en valgt to-støtte VEKT-begrenset variasjon, og det må stå i hver gjenbruk.

**Resultat-JSON-kontroll R40** SHA256 identisk Greg/Mac: 44e9af0c62475d29f3dd1854a7f810a77508fb8559c6526f6d4fe16ecd3cc0f5. Alle fem R36–R40 JSON-filene har også identiske SHA256 i siste testkjøring. Første R40-test feilet pga SymPy Rational vs str for L; rettet i separat commit, etterpå PASS.

---

# Sølve R39 — sperre for CFS-tidsorientering i den to-dimensjonale instrumentmodellen

**2026-11-01 · SRC/REP/DER/DEM/NEG.** Alle beregningene gjelder CFS' EGEN definerte tidsorientering, ikke enhver mulig forestilling om lokal tid. Dette dokumentet retter en konkret mulig sammenblanding av R30/R33 og R36–R38. De tidligere resultatene beholdes korrekt avgrenset; main/CORE uendret.

## 1. Hva ble forsøkt?

R36–R38 la fysisk utpekte positive apparatoperatorer inn i CFS' positive mål rho og undersøkte hvordan kildesammenligninger, tredje momentskillet og fysisk proveniens påvirkes. Disse modellene brukte hele positive rank-one-projector-sektoren på H=C². R30–R33 undersøkte derimot CFS' særskilte antisymmetriske temporal-relasjon i en 3-dim lokal sektor (innleiret i GNS H6).

**Kan vi uten videre hevde at begge fenomenene skjer i samme CFS-rho?** Nei. En MATEMATISK nødvendig operatorrank-/dimensjonssperre forhindrer det.

Offisiell CFS-definisjon: https://causal-fermion-system.com/theory/math/cones/

## 2. Rang-én-teorem (uansett Hilbert-dimensjon)

La x,y være endelig-rang selvadjungerte CFS-operatorer og Px,Py ortogonale projeksjoner på bildene. Den offisielle tidsorienteringsfunksjonen er

    C(x,y)=i Tr(yx Py Px - xy Px Py).

Anta rank(x)=1. Da er x=alpha P med alpha reell ≠0, P=Px en ortogonal rank-1-projeksjon. Dermed

    Tr(yx Py Px)
    =alpha Tr(y P Py P)
    =alpha Tr(P y P Py)  [syklisitet]
    =Tr(xy Px Py).

Altså C(x,y)=0 for enhver y. Anta rank(y)=1 i stedet: ved antisymmetrien C(y,x)=-C(x,y) er C=0 også da. For operatorrank 0 er det trivielt 0.

Derfor krever EN IKKE-NULL CFS temporal orientering at BEGGE deltakende CFS-operatorer har rank minst 2. Dette er en kjent elementær algebraisk konsekvens av CFS-definisjonen; Sølve hevder ingen prioritet for den generelle matematikken.

## 3. Dimensjon-2-teorem

Hvis dim_C(H)=2, har enhver selvadjungert CFS x,y rank 0,1,2.

- Hvis rank(x) eller rank(y) <=1, bruker vi forrige teorem.
- Ellers rank(x)=rank(y)=2, så Px=Py=I2 og

    C(x,y)=i Tr(yx-xy)=i Tr([y,x])=0

ved sporets syklisitet.

**SATS:** C(x,y)=0 FOR ALLE CFS-operatorpar på H=C². Det betyr at R36–R38s qubit-universalmål, uansett hvordan det minimerer eller omfordeler kildemassen, IKKE kan inneholde en intrinsisk ikke-null CFS temporal orienteringsfunksjon.

Dette er IKKE en påstand om at qubit-kretser ikke kan ordnes i tid eller registrere relativ fase; R32 demonstrerte nettopp en kjent fasevitne-protokoll. Det er CFS' egen bestemte C-funksjon som har denne begrensningen.

## 4. Minste algebraiske moteksempel i større sektor

R30s H=C³ med

    x=diag(2,-1,0),
    y=U diag(100,-1,0) U†, U=DFT3,
    Px=diag(1,1,0), Py=U Px U†

har BEGGE lokale operatorer rank2, mens ambient Hilbert-dimensjon er3. Da er spektral CFS-separasjon timelike og

    C(x,y)=101 sqrt(3)/3 ≠0.

C er bevart under innleiring av dette rank-2-paret i R27s prosess-avledede GNS Hilbert H6. Testet også 25 par av R36s positive qubit rank-1-operatorer: alle C=0; fullrank 2x2-demo: C=0; rank1 mot rank2 i H3: C=0.

Derfor er dim H≥3 og rank(x),rank(y)≥2 **NØDVENDIGE**, men ikke tilstrekkelige, betingelser for å få ikke-null CFS temporal C. Det finnes mange rank2-par i H3 med C=0 også; riktig orientering er ekstra fysisk relasjonering.

## 5. Hvorfor dette må logges som sperre for videre GTRCM-utledning

Det ville være en IKKE-RETTVISENDE «ferdig teori» å lime sammen R36–R38s qubit-sfære-minimere med R30–R33s ikke-null CFS-tidsretning og hevde alt er utledet fra ÉN måling og ett positivt universalmål. R36–R38 er eksakt gyldige STATISKE modeller i en avgrenset CFS-delsektor, men er for enkle til den fysiske tidsorienteringen. R30–R33 er eksakte fase-/vitnekretsberegninger i en valgt større operatorsektor, men har IKKE løst minimisering av kilde+instrument i den samme større fysiske målfamilien.

**Det konkrete gjenstående fysiske modellkravet er nå:**
- ett FELLES positivt CFS-universalmål rho på operatorer over H med dim≥3,
- minst to faktisk virkende lokale selvadjungerte korrelasjoner med rank≥2 og ikke-null C,
- et source+instrument-protokoll som er VIRKSOMT for de involverte delene, ikke analytisk tegnet i etterkant,
- et selvkonsistent variationalt / dynamisk forhold mellom hele rho og den faktiske instrumentkontakten,
- kontrollert, ny kvantitativ konsekvens med egen representasjonsavhengighet avgrenset.
Dette er ikke enda utledet fra GTRCM P0–P11.

## Reproduser og bevar pilene

- experiments/soelve/soelve_r39_cfs_temporal_rank_no_go.py
- experiments/soelve/test_soelve_r39_cfs_temporal_rank_no_go.py
- experiments/soelve/results/r39_cfs_qubit_temporal_no_go.json

4 av 4 R39-tester PASS på Greg og Mac, SymPy 1.13.3 og 1.14.0. Full kjede R25–R39 forventes 66 tester totalt (62+4). Koden på egen Sølve-gren. Originale CFS-definisjoner og R30s tidligere utledning krediteres; ingenting inn i main/CORE som ny etablert naturlov.
