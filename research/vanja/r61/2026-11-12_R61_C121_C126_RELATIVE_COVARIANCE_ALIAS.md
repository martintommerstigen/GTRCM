# Vanja–Ronja R61 / C121–C126 — korrelert struktur som er eksakt usynlig for relative trelegemeprober

**2026-11-12. Status: ONT-kontrakt / REP / DER-known / DEM / NEG / OPEN. Ikke GEN, ikke ny naturfysikk, ikke naturdata. CORE.md urørt.**

## Kilde-retur, historisk grense

- [Kanon P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), blob `4d8e511db61d50678c0d60746b4e9693470533fc`: særlig P1a, P3, P6, P8, P9, P11. Det som kalles deltakere, kovarians og koordinater her er allerede differensierte operative representasjoner.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), blob `d421b64214bf9d99bffca4cec75695bcc32a9515`: P2/P3/P6/P10; ingen universell fysisk lov er gitt.
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), blob `8ea8d5896fa0bde165f78152dc21d83837719281`: felles definisjon av kilde og treghet gir ingen generert ekvivalens.
- [R59](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r59-cross-arity-contact-2026-11-12/research/vanja/r59/2026-11-12_R59_C110_C114_CROSS_ARITY_CONTACT.md), blob `8864d5b256f41a5e812f9703a9b92a3e982d4a8d`: allerede kjent korrelasjonsmoteksempel.
- [R60](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r60-within-arity-geometry-contrast-2026-11-12/research/vanja/r60/2026-11-12_R60_C115_C120_WITHIN_ARITY_GEOMETRY_CONTRAST.md), blob `67d6696311ba0db071cfadaeb51000781953b4fd`: positiv invers gitt uavhengighet; eksplisitt advarsel om korrelasjon, og holdout `T_C-T_B=3(S_13-S_23)`.
- [Tuva, 22. oktober](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_common_witness_cumulants.md): tidligere arbeid om felles vitne og kumulanter. Ikke tilskrive R61 det generelle behovet for kildeuavhengighet.
- GitHub-søk i PR-titler etter `covariance gauge`, `correlated geometry`, `tetrad correlation`, `independence relative probe` fant ingen dokumentert identisk resultatkombinasjon. Dette er **ikke** en full historisk nyhetskontroll; ingen komplette grenhistorier, Greg/Mac eller private filer ble lest. Kovariansprojeksjon og additive firepunktsrestriksjoner er kjent lineær algebra/statistikk. **Terminologi:** disse additive kontrastene av parvise variansbredder er ikke Spearmans klassiske, multiplikative tetradrestriksjoner på kovarianser (jf. https://arxiv.org/abs/2504.14173).

## C121 — presis korreksjon av hva R60-holdouten tester

R60s tre geometrier er `A=(1,1,-2)`, `B=(1,2,-3)`, `C=(2,1,-3)`. Med en **vilkårlig** symmetrisk intern kovariansmatrise `Sigma`, ikke bare diagonal, er den normaliserte andre kumulanten i en relativ kontakt

```
S_ij = (e_i-e_j)^T Sigma (e_i-e_j) + k2
T_g  = g^T Sigma g + k3,       sum(g)=0.
```

Her er `k2` felles mellom pargeometrier og `k3` felles mellom tregeometrier, men de to kernelene behøver ikke være like. Felles `Sigma` mellom prepareringene er også en **antakelse**.

Eksakt matriseidentitet:

```
C C^T - B B^T =
3[(e1-e3)(e1-e3)^T - (e2-e3)(e2-e3)^T].
```

Dermed følger `T_C-T_B=3(S_13-S_23)` for **alle** `Sigma`, også sterkt korrelerte. Holdouten kan fremdeles avsløre geometriavhengig kernel-drift, manglende felles preparering eller feil i modellpakken. **Den kan ikke i seg selv teste intern uavhengighet.** Dette er en presisering, ikke en forkastelse av R60s betingede invers.

## C122 — sterkere trelegeme-alias enn bare én feiltilpasning

For `Sigma=(sigma_ij)` finnes nøyaktig én diagonal matrise `D=diag(d1,d2,d3)` slik at

```
g^T Sigma g = g^T D g   for every g with g1+g2+g3=0,
d1=sigma11-sigma12-sigma13+sigma23,
d2=sigma22-sigma12-sigma23+sigma13,
d3=sigma33-sigma13-sigma23+sigma12.
```

Bevis: `Sigma-D=1 a^T+a 1^T` med `a1=(sigma12+sigma13-sigma23)/2`, `a2=(sigma12+sigma23-sigma13)/2`, `a3=(sigma13+sigma23-sigma12)/2`. Den ekstra formen gir `2(g^T1)(a^Tg)=0` på det relative planet. Entydighet av `D` følger av de tre pargeometriene.

**Viktig domenegrense:** `d_i` kan være negative for en ellers positiv semidefinit `Sigma`. Da er ingen fysisk modell med uavhengige *positive* variansprofiler ekvivalent. Moteksemplet nedenfor har alle `d_i>0`.


**Positivt kvotientresultat (betinget):** Sett `P=I-11^T/n`, projektoren på det relative underrommet `H={g:sum(g)=0}`. Dersom kontaktkernel er uavhengig kalibrert og hele familien av relative andre kumulanter `q(g)=g^T Sigma g` er operativt tilgjengelig, bestemmer polarisering `q(g+h)-q(g)-q(h)=2g^T Sigma h` entydig `P Sigma P`. Den bestemmer **ikke** `Sigma`: kjernen til projeksjonen på symmetriske matriser er eksakt `1 a^T+a 1^T`. Dimensjonen til `Sym(H)` er `n(n-1)/2`. For `n=3` er den 3, lik dimensjonen til diagonale profiler; for `n=4` er den 6, mens diagonalmodellen bare har 4 parametere. Dette forklarer både trelegeme-aliaset og de to nye firepunktsrestriksjonene. `P`, kovarians og full probe-tilgang er matematiske **REP-premisser**, ikke ontologiske primitiver.

## C123 — eksakt, fysisk tillatt korrelert moteksempel som består R60

Velg positiv definit

```
Sigma = [[1, 0.2, 0],
         [0.2, 2, 0],
         [0, 0, 3]],  k2=5, k3=11.
```

Den har **faktiske marginalvarianser** `(1,2,3)`, men relative prober ser nøyaktig samme andre kumulanter som en uavhengig modell med `(d1,d2,d3)=(0.8,1.8,3.2)` og de samme kernelene. Begge gir:

```
(S12,S13,S23) = (7.6,9,10)
(TA,TB,TC) = (26.4,47.8,44.8)
TC-TB = -3 = 3(S13-S23).
```

R60-inversen returnerer `(0.8,1.8,3.2,5,11)`, ikke de faktiske marginalvariansene. Dersom begge indre modellene er **sentrerte Gauss-modeller**, er til og med hele sannsynlighetsloven til `g·Z` identisk for **enhver** relativ lineær geometri `g`; ikke bare variansen eller de tre målte kontaktene. Ingen mengde av slike prober kan skille dem. Dette er en presis operativ underbestemmelse, ikke en påstand om at de to underliggende modellene ontologisk er identiske.

## C124 — fire deltakere gir en ny negativ kontroll

Med fire profiler og én felles par-kernel krever uavhengighetsmodellen

```
S12+S34-S13-S24 = 0,
S12+S34-S14-S23 = 0.
```

Disse er to uavhengige additive firepunktskontraster; de kansellerer `k2` og alle fire marginalvarianser. For `Cov(Z1,Z2)=0.2` og øvrige off-diagonaler null gir begge `-0.4`. En genuint fjerde medvirkende deltaker kan altså avvise denne uavhengighetsmodellen uten å introdusere en absolutt posisjonsmåler.

**Men ikke alle korrelasjoner kan avvises.** For ethvert antall deltakere er `Sigma'=D+1a^T+a1^T` eksakt usynlig for alle `sum(g)=0` så lenge begge kovariansmatriser er fysisk gyldige. En fjerde deltaker gir *noen* nye uavhengige restriksjoner, ikke en allvitende observatør.

## C125 — hva ville være en faktisk fysisk prøve?

Frys først fire deltakere og en uavhengig dokumentert **felles** par-kernel, med separert måleproveniens. Mål seks par-kontaktbredder og lås begge firepunktskontrastene før avlesning. Hvis en av dem er signifikant ikke-null etter systematiske kontroller, er uavhengig-profilmodellen falsifisert. Hvis begge er null, er uavhengighet **ikke bevist**: fellesmodestøy, ukjent korrelasjon og kernelvariasjon kan fremdeles skjules. Kontroller genuin gjensidig tilbakevirkning og at målerens egne koblinger ikke blir regnet som en uavhengig kilde ved navnebytte.

## C126 — metodisk konsekvens for GTRCM

R60s inverse er matematisk korrekt **gitt** uavhengige interne profiler. R61 viser at dens held-out C **ikke** gir den manglende uavhengighetsbegrunnelsen. Et tilsynelatende selvstendig objektprofil kan være en omfordeling av felles virksom korrelasjon. Dette ligger nær P1a/P3/P6/P11: individuasjon må begrunnes gjennom fysisk konsekvens, ikke en valgt faktorisering.

Dette er en **NEG om identifiserbarhet**, ikke en GTRCM-generert mikrolov. Rom, klokke, kovarians, Gauss-lov, uavhengighet, kernel, Hamiltonfunksjon og naturkonstanter er fortsatt importerte eller åpne. R16/R17/G3 står åpne.

**Reproduksjon:** `python3 experiments/vanja/r61/covariance_quotient.py` (Python-standardbibliotek, eksakte `Fraction`-kontroller) — 11/11 lokale tester PASS 12. november 2026. CI skal kontrolleres separat. Testene inkluderer 289 relative tregeometrier, positiv definit moteksempel, heldout-identitet, hele Gauss-karakteristiske funksjonen, to firekropps-firepunktskontraster, og en korrelert firekroppsmodell som fortsatt er usynlig.
