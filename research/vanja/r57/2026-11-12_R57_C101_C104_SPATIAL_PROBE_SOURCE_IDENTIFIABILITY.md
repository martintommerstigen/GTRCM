# Vanja–Ronja R57 / C101–C104 — universell akselerasjon identifiserer ikke lokal kildekobling

**2026-11-12. Status: ONT-kontroll / REP / DER-known / DEM / NEG / OPEN.** Ikke GTRCM-GEN, ikke GR, ikke naturmåling, ikke en ny naturkonstant. **Bevar pilene.**

## Historikk før nytt forsøk

1. [Kanon P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) er premisser, ikke etablert mikrolov. P1a/P6/P11 krever operativ konsekvens også for målekontakt; P8 forbyr å innføre rom, tid og masse som fundament.
2. [NEGATIVE_RESULTS, 5. oktober](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) viste at integrert aktivitet ikke generelt er translasjonstreghet. [OPEN_PROBLEMS P2/P3/P6](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md) krever uavhengige målinger.
3. [Inger Lise, 27. oktober](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_autonomous_mobile_source_gravity_gap.md), gjenkontrollert i [R45/C62](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r45-hidden-sector-and-gravity-gates-2026-11-11/research/vanja/r45/2026-11-11_C61_C63_HIDDEN_SECTOR_GRAVITY_CALIBRATION_GATES.md), hadde allerede autonom kilde og uavhengig dynamisk treghet uten universell likhet.
4. [R56/C98–C100](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r56-lorentz-kink-inertia-source-2026-11-12/research/vanja/r56/2026-11-12_R56_C98_C99_KINK_INERTIA_SOURCE_GATE.md) utledet i valgt Lorentz-kovariant 1+1 kink E0=4v²k/3, M=E0 (c=1) og at Q=2v²/k ikke er universelt proporsjonal med treghet. **R57 går videre fra integralsammenligning til beregnet kraft fra eksterne kontakter.**

Et avgrenset PR-/kildesøk etter «form factor», «finite wavelength», «tidal» og «kink» fant ingen dokumentert identisk tidligere PR i det søkte utvalget. Det beviser ikke historisk nyhet eller full historikkdekning. Fourier-/kollektivkoordinatmatematikken er kjent.

## Importerte fysiske premisser

Vi importerer en romkoordinat x, en klokke t, 1+1 Lorentz-kovariant skalarfeltteori med c=1, felt phi, potensial lambda*(phi²-v²)²/4, topologisk sektor, og en eksternt preparert svak statisk prøve Phi(x). Ingen av disse er utledet fra P0. Prøven er en fysisk modellert kontakt, ikke en ontologisk ekstern observatør. Dens egen dynamikk og kildepreparering er ikke generert. Ved svak kobling brukes uforstyrret kinkprofil til første orden; deformasjon og tilbakevirkning er høyere ordens korreksjoner.

    phi_0(x-X) = v tanh(k(x-X))
    e(z) = v² k² sech⁴(kz)           (statisk energitetthet)
    q(z) = v² sech²(kz)              (vakuumsubtrahert underskudd)
    E0 = ∫e dz = 4v²k/3
    Q  = ∫q dz = 2v²/k
    M  = E0                          (fra R56, c=1, gitt Lorentzregimet)

To alternative, ikke samtidig pålagte, instrumentkontakter:

    U_E(X) = g_E ∫e(x-X) Phi(x) dx
    U_Q(X) = g_Q ∫q(x-X) Phi(x) dx

g_E og g_Q er uavhengige valgte koblinger. Å sette dem likt er ikke utledning. U_E er en valgt statisk energipotensialkontakt, **ikke** full kovariant Einstein-gravitasjon.

## C101 — kildeprofil gir fysisk prøverespons (DER-known)

For Phi(x)=epsilon*cos(px), symmetrisk kink og X som translasjonskoordinat:

    U_E(X) = g_E epsilon E0 F_E(p/k) cos(pX)
    U_Q(X) = g_Q epsilon Q  F_Q(p/k) cos(pX)

Normaliserte Fourier-formfaktorer (fra sech²- og sech⁴-integralene):

    F_Q(s) = pi*s/[2 sinh(pi*s/2)]
    F_E(s) = pi*s*(s²+4)/[8 sinh(pi*s/2)]
    F_E(s)/F_Q(s) = 1+s²/4
    F_E(0)=F_Q(0)=1.

Fra M*Xddot=-dU/dX:

    a_E/(epsilon sin(pX)) = g_E p F_E(p/k)
    a_Q/(epsilon sin(pX)) = g_Q p (Q/E0) F_Q(p/k).

Dette er faktisk beregnet ledende kraftrespons for to valgte kontakter, ikke bare navn på to integraler. Når sin(pX)=0 er akselerasjonen null; uttrykkene angir amplituden.

## C102 — universell langbølgeakselerasjon er betinget

For Phi(x)=a*x (konstant gradient) gjelder eksakt for symmetriske, sentrerte profiler:

    a_E = -g_E a
    a_Q = -g_Q a (Q/E0),       Q/E0=3/(2k²).

Første resultat er profil-uavhengig **fordi** energikobling og Lorentzregime ble valgt. I R56s fast-energi-familie v²=1/k, lambda=2k³ har k=1 og k=2 begge E0=M=4/3, men Q=2 og Q=1/2. Ved samme g_Q er langbølgeakselerasjonene fire ganger forskjellige. **NEG:** stabilitet, Lorentz-treghet og en lokal fysisk kildekontakt er ikke nok til universell akselerasjon.

## C103 — lik uniform akselerasjon identifiserer ikke lokal kildeprofil

En tredje, **bevisst normert** kontakt er

    U_N(X) = g E0 ∫[q(x-X)/Q] Phi(x) dx.

U_N og U_E med g_E=g har samme totale kontaktladning g E0 og gir derfor identisk akselerasjon i enhver lineær Phi(x). Men i sinusprøven har U_N formfaktor F_Q og U_E formfaktor F_E. Ved p/k=1 er forholdet F_E/F_Q=5/4; ved p/k=1/2 er det 17/16.

Dette er et **identifiserbarhetsmoteksempel**: perfekt samsvar i uniform gradient identifiserer ikke lokal kildekobling. Normeringen er konstruert til å gi universell akselerasjon, ikke en fysisk forklaring på at naturen skulle velge den.

## C104 — endelig prøveskala skiller utstrakte profiler, ikke punktlegeme-WEP

For p=1, g_E=g_Q=1 og R56s familie:

| k | E0=M | Q | F_E | F_Q | a_Q/(epsilon sin(pX)) |
|---|---:|---:|---:|---:|---:|
| 1 | 1.333333333333 | 2 | 0.853211812914 | 0.682569450331 | 1.023854175496 |
| 2 | 1.333333333333 | 0.5 | 0.960646304076 | 0.904137697954 | 0.339051636733 |

Selv med universell U_E varierer responsen til et *utstrakt* objekt med profil og romlig bølgelengde. Det er endelig-størrelse-/gradientrespons, **ikke** et påvist brudd på svak ekvivalens for punktlegemer eller en 3+1 gravitasjonsberegning. Bare p/k er dimensjonsløst.

## Reproduksjon og negative kontroller

Kjør `python3 experiments/vanja/r57/probe_form_factors.py` (Python-standardbibliotek). **10/10 lokalt PASS 12. november**: uavhengig Simpson-integrasjon av begge Fouriertransformene, normalisering, lik restenergi, langbølgeuniversell energikontakt, 4x Q-motmodell, normert Q-motmodell, endelig-bølgelengde-kontroll og ugyldige input. GitHub CI må bekreftes på siste commit separat; ikke anta PASS.

## Fysikkgrensen og neste falsifikator

P0–P11 genererer verken g_E, g_Q, k, Phi eller hvilken lokal kontakt naturen realiserer. **G3 er åpent.** R57 skjerper R56: lik akselerasjon ved én gradient er utilstrekkelig; prøv den *skalaavhengige* kontakten, og utled dens lov fra uavhengig dynamikk. En virkelig 3+1 gravitasjonstest må inkludere kilde- og apparatdynamikk, kovariant stress-energi, tilbakevirkning, geometri og uavhengige data. Neste krav er en **ikke-definert** koblingslov som bestemmer S/M og en målbar skalarespons før naturdata åpnes.

**CORE.md urørt. Ingen full historikkdekning, Greg/Mac-tilgang eller naturholdout påstås.**
