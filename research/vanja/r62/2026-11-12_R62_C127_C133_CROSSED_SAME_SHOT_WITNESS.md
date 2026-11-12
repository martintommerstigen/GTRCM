# Vanja–Ronja R62 / C127–C133 — kryssede vitner, samme hendelse og grensen for operativ kovarians

**2026-11-12. Status: ONT-kontrakt / REP / DER-known / DEM / NEG / OPEN. Ikke GTRCM-GEN, ikke naturdata, ikke en ny fundamental matematisk sats. CORE.md urørt.**

## Kilde-retur og historisk forrang

- [Kanon P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), blob 4d8e511db61d50678c0d60746b4e9693470533fc: P1a/P3/P6/P8/P11 krever at måler og kontakt er virksomme, og at differensierte koordinater ikke forveksles med ontologiske primitiver.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), blob d421b64214bf9d99bffca4cec75695bcc32a9515: P10 krever fysisk uavhengige regimeoversettelser.
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), blob 8ea8d5896fa0bde165f78152dc21d83837719281: ikke utled masse eller kilde ved navngivning.
- [R61/C121–C126](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r61-relative-covariance-alias-2026-11-12/research/vanja/r61/2026-11-12_R61_C121_C126_RELATIVE_COVARIANCE_ALIAS.md): alle relative lineære prober bestemmer bare PΣP, og R60-holdouten kan ikke bevise uavhengighet.
- [R60/C115–C120](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r60-within-arity-geometry-contrast-2026-11-12/research/vanja/r60/2026-11-12_R60_C115_C120_WITHIN_ARITY_GEOMETRY_CONTRAST.md): felles-kernel-inversen forutsetter uavhengighet.
- [R48/C67](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_C67_CROSSED_CALIBRATION_GRAPH_GAUGE.md): kryssede instrumenter kan identifisere relative størrelser, men felles skjult kilde og ubegrunnet gain-stabilitet bevarer blindretninger.
- [Tuva 22. oktober](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_common_witness_cumulants.md): samme fysiske vitne og kildeproveniens er allerede et etablert metodisk krav.
- [Kaja 19. oktober](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): dynamisk tilgang er forskjellig fra antall passive sensorer.

Krysskovarians med to uavhengige støykilder er kjent statistikk (to uavhengige målekanaler / errors-in-variables), ikke et nytt matematisk teorem. Denne R62-grenen undersøker nøyaktig hvilket ekstra *fysisk inngrep* som kan bryte R61s alias, og hvilket nytt skjult premiss som da er introdusert. Ingen komplette GitHub-grenhistorier, Greg/Mac-originaler eller private samtalearkiver er attestert gjennomlest i denne kjøringen.

## C127 — positiv, betinget identifikasjon gjennom to fysiske referanser

Anta én og samme preparerte hendelse med sentrert latent intern forskyvningsvektor Z=(Z1,Z2,Z3), Cov(Z)=Σ. To forskjellige referanser W_A og W_B er fysisk til stede. To samtidige relative avlesninger gir A_i=Z_i-W_A og B_j=Z_j-W_B. Anta at begge referanser er ukorrelerte med alle Z_i, og ukorrelerte med hverandre. Anta videre at begge armer faktisk registrerer *samme* Z-realisasjon, og at krysskanalstøy ikke korrelerer eller forstyrrer Z mellom avlesningene.

Da følger den eksakte identiteten:

**Cov(A_i,B_j)=Cov(Z_i-W_A,Z_j-W_B)=Σ_ij.**

Dermed rekonstruerer den 3×3 kryssede kovariansmatrisen hele Σ, inklusive dens ikke-diagonale korrelasjoner. Dette bryter R61s uidentifiserbarhet **bare innenfor den strengere preparerings- og kontaktmodellen**. Ingen absolutt posisjonsmåling trengs; det er de to fysisk uavhengige referanseprosessene som fikser en statistisk representasjonsramme.

Med additiv støy E^A_i, E^B_j er den generelle formelen:

Cov(A_i,B_j) = Cov(Z_i+E^A_i,Z_j+E^B_j) - Cov(Z_i+E^A_i,W_B) - Cov(W_A,Z_j+E^B_j) + Cov(W_A,W_B).

Det er en ligning med empirisk sårbare uavhengighetskrav, ikke en identitet som alltid gir Σ.

## C128 — eksakt R61-moteksempel rekonstruert

Gjenbruk R61s sanne korrelerte kovarians Σ med diagonal (1,2,3) og Σ12=1/5. Dens relative-only-diagonale alias er D=diag(4/5,9/5,16/5). Alle relative tregeometrier er fremdeles like under Σ og D.

Velg uavhengige sentrerte referanser med Var(W_A)=4 og Var(W_B)=9. Da er:

- Cov(A,A)=Σ+4·11ᵀ.
- Cov(B,B)=Σ+9·11ᵀ.
- **Cov(A,B)=Σ**, slik at korrelasjonen 1/5 blir identifisert.

En eksakt ikke-Gaussisk 128-hendelsesfordeling er implementert: Z1=U, Z2=U/5+7V/5, Z3=W1+W2+W3, der U,V,W1,W2,W3 er uavhengige Rademacher-variabler. Referansene er 2A og 3B med uavhengige Rademacher A,B. Alle kovarianser beregnes med eksakte rasjonale tall; ingen Monte Carlo-tilfeldighet.

## C129 — samme hendelse er en nødvendig fysisk ressurs

Hvis A- og B-armene ser uavhengige kopier Z og Z' i stedet for samme Z, er Cov(A_i,B_j)=0 under uavhengige prepareringer. Den ønskede Σ forsvinner selv med perfekte referanser. Dermed er sammenfallende hendelsesidentitet, ikke bare likt oppsett, en nødvendig antakelse.

Programmet har en fail-closed kobling av shot-ID-er: duplikat og manglende ID avvises; omordnet, men korrekt merket, avlesning kobles riktig. ID-kontrollen er dataproveniens, ikke bevis for fysisk samme preparering.

## C130 — sterkere negativt resultat: uavhengighet kan ikke bevises av bare relative avlesninger

La H være en uavhengig, ikke-degenerert tilfeldig fellesforskyvning. Definer Z'=Z+H·1, W'_A=W_A+H og W'_B=W_B+H. Da er **A'=A og B'=B hendelse for hendelse**. Samtlige fellesfordelinger og krysskovarianser i det relative forsøket er identiske.

Men Cov(Z')=Σ+Var(H)·11ᵀ, og W'_A, W'_B er nå korrelerte både med hverandre og med Z'. Referanseuavhengighet kan derfor **ikke sertifiseres fra de samme relative avlesningene**, selv om kryssblokken er symmetrisk og alle interne holdouts passer. Uavhengigheten må etableres med en annen fysisk begrunnet preparerings-/intervensjonsprotokoll. Å legge til flere navngitte vitner under samme skjulte H løser ikke dette.

En annen NEG: sett W_B=3B+A mens W_A=2A. Da blir Cov(A,B)=Σ+2·11ᵀ. Hele kryssblokken er fortsatt symmetrisk; symmetri alene er bare en nødvendig, ikke tilstrekkelig nulltest.

## C131 — begge armer er virksomme, ikke utenforstående observatører

En valgt, klassisk momentan Hamiltonsk kontakt kan skrives H_int=g_A q_A(Z_i-W_A)+g_B q_B(Z_j-W_B), med interne pekervariabler q_A,q_B. Da er kreftene på Z_i og W_A motsatte, tilsvarende for Z_j og W_B. Summen av fysiske translasjonskrefter på kildene og referansene er null, mens pekernes kanoniske impulser reagerer på de relative koordinatene.

Dette er en betinget modell for tilbakevirkning, **ikke** en fullstendig dynamisk utledning av en reell avlesning. Dersom B-armen leser en Z2 som allerede er endret med U/2, blir kryssblokken asymmetrisk: C_AB(1,2)=7/10 mot C_AB(2,1)=1/5 i den eksakte kontrollen. Det er en konkret modell for at målingen selv kan ødelegge identifikasjonen.

## C132 — falsifiserbar protokoll og negative kontroller

En mulig virkelig prøve krever forhåndslåste, kildebevarte, parrede hendelser, to fysisk atskilte referanseprepareringer, dokumentert uavhengighet gjennom uavhengige inngrep, krysskalibrering av kanalstøy, måling av gjensidig påvirkning, og kontroll mot felles latent kilde. Lås på forhånd:

1. C_AB må være symmetrisk innenfor et spesifisert usikkerhetsbudsjett under den ideelle modellen.
2. C_AA-C_AB og C_BB-C_AB må være konstante matriser av formen c·11ᵀ i den støyløse ideelle modellen.
3. Uavhengig fysisk perturbasjon av én referanse må endre dens egenarm-kovarians, men ikke den kryssede Σ-estimatoren når uavhengighetskravene fortsatt holder.
4. Feil hendelsesparring, duplisert hendelse, delt referansestøy og måleindusert kildeendring er eksplisitte negative kontroller.

En bestått intern kontroll beviser ikke uavhengighet. Ingen slik virkelig prøve eller forhåndslåst naturmåling er utført.

## C133 — GTRCM-konsekvens og restproblem

R61s PΣP er identifiserbart i det relative forsøksrepertoaret. R62 viser at hele Σ kan bli identifiserbar når nye fysiske referanser, samme-hendelsesproveniens og faktisk uavhengig kontakt **tilføyes**. Samtidig viser den globale H-konstruksjonen hvorfor slike referanser ikke automatisk gjør skjult felles aktivitet fysisk identifiserbar.

Dette er en presis betinget overgang fra en operativ kvotient til en større operativ skjelneevne, ikke en generert ontologisk individuasjon eller mikrolov. Rom, klokke, stokastiske variabler, uavhengighet, Hamiltonfunksjon, referansepreparering, kvantemekanikk, Lorentzstruktur og gravitasjon er ikke generert fra P0–P11. **R16/R17 og G3 står åpne.**

**Reproduksjon:** python3 experiments/vanja/r62/crossed_witness_covariance.py. 19/19 eksakte standardbibliotektester bestod lokalt 2026-11-12; CI og publisert blob må kontrolleres separat.
