# Sølve R40 — en faktisk felles CFS-universalmålvariasjon med timelike C og indre minimum

**2026-11-01 · SRC/REP/DER/DEM/NEG/OPEN**. Presis videreføring av R39-sperren, IKKE en full, global CFS- eller GTRCM-grunnlov. Kildelitteratur: CFS' offisielle kausale action og temporal definisjon https://causal-fermion-system.com/theory/math/basic-definitions/ og https://causal-fermion-system.com/theory/math/cones/ . Dette er egne begrensede eksaktkonstruerte eksempelberegninger med allerede kjent matematikk.

## R39s sperre ble respektert

R39 beviste at CFS-orienteringsfunksjonen C(x,y) er identisk null i ambient H=C² og hvis en lokal operator har rank<=1. R36–R38s positive qubit-rank1-universalmål kan derfor IKKE være én og samme temporal CFS-modell som R30/R33s rank2/H3 time functional. Ikke slett eller overstyr noen av dem, men bygg større og kontroller ny variational.

## Første eksakte felles H=C³, rank2, timelike og vekt-stasjonær CFS-modell

CFS spin n=1, ambient H=C³. Velg

    x=diag(2,-1,0), tr x=1,
    y=U diag(101/100,-1/100,0) U†, tr y=1,
    U=den unitære diskrete Fouriermatrisen i 3 dimensjoner.

Begge x,y har rank2 med én positiv og én negativ ikke-null egenverdi, og ulike todimensjonale støtteplan. R30s dokumenterte operatorspektrale formler gir eksakt

    Tr(xy)=1/3,
    Delta=(Tr(xy))²−4 det_reduced(xy)=947/11250 >0,
    C(x,y)=17 sqrt(3)/50 ≠0.

Det er en GENUINT spektralt TIMELIKE CFS-kobling med positiv temporalfunksjon.

Nå velger vi ett POSITIVT universalmål med to operativt mulige lokale CFS-korrelasjoner:

    rho_lambda=lambda delta_x+(1-lambda) delta_y, 0<=lambda<=1.

**Variasjonsomfang:** Vi varierer KUN vektparametret lambda, ikke operatorenes spektra, deres støtteprojeksjoner, flere mulige x,y i F eller full CFS jet-lære. Volum rho(F)=1 og trace int tr z d rho=1 for alle lambda. Boundedness T beregnes fra spektralvektene.

De eksakte Lagrange-leddene er

    Lxx=9/2,
    Lyy=2601/5000,
    Lxy=947/22500.

Felles causal action er da

    S(lambda)=lambda² Lxx
             +(1-lambda)² Lyy
             +2 lambda(1-lambda)Lxy.

Matematisk varierer den kvadratisk og er strengt konveks i lambda. Derivasjon gir det ENTYDIGE INNVENDIGE minimumet på akkurat denne simplexen:

    lambda*=(Lyy-Lxy)/(Lxx+Lyy−2 Lxy)
           =21515/222121 ≈0.0968616204681,
    S(lambda*)=592091908/1249430625 ≈0.473889383014.

CFS boundedness T(lambda*) ble regnet eksakt med

    |xx|²=25, |yy|²=(alpha²+beta²)²,
    |xy|²=(Tr xy)²=1/9

for dette timelike produktet med to positive reelle egenverdier. Testen bekreftet T(lambda*)<2, så dette indre minimum er kompatibelt med den valgte begrensningen T<=2.

Under global komplekskonjugasjon av hele representasjonen er kausal virkning, T, volum, trace og spektral timelike klasse uendret, men C→−C. Ingen ny absolutt tidsretning er dermed generert; det er en RELATIV opplevelses-/kontaktstruktur i en valgt konfigurasjon.

## Status — hva dette faktisk reparerte, og hva som mangler

**JA, reparert en matematisk representasjonssperre:** R39 viste at qubit/rank1-kilden ikke kan bære CFS temporal C. R40 viser at når vi faktisk går til H3/rank2 og lar KILDE og instrument inngå i EN positiv universalmål-rho, kan SAME rho ha timelike CFS-par, ikke-null temporal C, konstant trace/volum og et eksakt indre vektminimum.

**NEI, ikke en full CFS-grunnlov:** Vi varierer bare EN vekt. En global konkurrent over hele tillatt F kan gi lavere virkning. Verken x eller y endres dynamisk av instrumentets kontakt; det finnes ennå ikke noe endogent CFS-akselerasjons-/felt-/kvantemålingsprotokoll knyttet til vekten. Vi genererer ikke relativitet, Born, fermion-familier, målte koblinger eller gravitasjon fra GTRCM P0–P11.

**Feilproveniens:** Første R40-integrasjonstest feilet fordi «CFS_L» fra eksisterende R30-funksjon var et EKSAKT SymPy Rational, men ny test sammenlignet det med str(cross). Rettet til simplify(CFS_L-cross)==0 i separat GitHub fix-commit, deretter 4/4 PASS Greg/Mac. Ingen matematiske verdier endret.

## Fullstendige implementasjoner og kontroller

- experiments/soelve/soelve_r40_timelike_joint_variation.py
- experiments/soelve/test_soelve_r40_timelike_joint_variation.py
- experiments/soelve/results/r40_cfs_timelike_joint_measure_variational.json

Testen kjører på både Greg og Mac og gir 4/4 PASS. Dette trinnet må behandles som **en WEIGHT-CONSTRAINED kandidat**, ikke som et globalt CFS-action minimum.

**Arbeid som nå kan gjøres uten å kopiere R1–R40:** Varier operatorenes faktiske støtte, mål og spektrum sammen med kilden og instrumentet i H3/rank2, og undersøk CFS' Euler–Lagrange-/jet-konsistens og faktisk operativ kilde–vitne-tilbakevirkning, med holdout-fysiske observabler. Både system og instrument må være fysisk medvirkende. Bevar GTRCM P9: mulig matematisk løsning er ikke automatisk realisert natur.
