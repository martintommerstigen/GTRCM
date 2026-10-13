# GTRCM — måleren inne i ligningen (13. oktober 2026)

**Status: REP / DEM, ikke GEN.** Dette er en test av relasjonelle klokkesammenligninger der et eget målerregime selv endres av prosessen. Det er ikke en fysisk modell av et faktisk elektron eller en faktisk galakse, og ikke bevis for emergent tid.

## Kildemotiv

I Eiras PDF, side 88–91, står E9-D (krysskalibrering av endogene klokker) og E9-E (skjuling av simuleringens klokke). Hennes kriterium er særlig strengt: Det som leses av som tid, må ikke være antall iterasjoner som programmereren innførte. Feilene i E9-D0/D1 (side 395–397) viste også at en representasjonsartefakt kunne se ut som en syklus.

Martins korreksjon er enda sterkere: **Måleren er fysisk deltakende og må inngå i den samme dynamikken.**

## 1. En empirisk skalaoversettelse er ikke fundamental tid

NIST oppgir hydrogenets Lyman-α-linje til omtrent 121,567 nm. Faseperioden c/f gir T_e≈4,055·10^(-16) s. NASA oppgir rundt 230 millioner år for solsystemets omløp om Melkeveiens sentrum, T_g≈7,258·10^15 s. Dermed er den nominelle ratio T_g/T_e≈1,790·10^31.

Dette er en **definert sammenligning gjennom fysiske referanseprosedyrer**, ikke en «elektronbane», en felles naturlig galakseklokke eller uforstyrret måling av 10^31 faktiske elektronhendelser. Galaksen har mange ikke-identiske klokker. Den elektroniske linjefasen er ikke en autonom tellemaskin.

Kilder: https://srd.nist.gov/jpcrdreprint/1.3077727.pdf og https://science.nasa.gov/solar-system/solar-system-facts/

## 2. Måleren som deltakende organisering

Velg tre *representerte* faser: e (elektronliknende regime), g (galakseliknende regime) og m (målerens egen prosess). Måleren har dessuten et historisk spor h. En valgt testdynamikk er:

d e/du = 6,00 − 1,25 sin(e−m)

d g/du = 0,85 − 0,65 sin(g−m)

d m/du = 5,60 / (1+0,22 tanh h) + 1,25 sin(e−m) + 0,65 sin(g−m)

d h/du = 0,04·1,25 [1−cos(e−m)] + 0,04·0,65 [1−cos(g−m)].

u er **bare numerisk integrasjonsparameter**, ikke fysisk tid. Måleren påvirker e og g. Begge påvirker m. Det bevarte signalet h endrer m sin videre prosess og dermed senere kobling.

Viktig: Fasevariabler, koeffisienter, koblingslov og sporintegrator er **antatt**. Dette er ikke GTRCMs pre-differensierte ontologi.

## 3. Fjern den eksterne klokken fra avlesningen

Måleresultatet defineres ved en **intern hendelse**, at m har fullført 100 faseomløp. Målerens egen fase kan også brukes som matematisk referanse. Når d m/du > 0, er for eksempel

d e/d m = [6−1,25 sin(e−m)] / [5,60/(1+0,22 tanh h)+1,25 sin(e−m)+0,65 sin(g−m)].

Tilsvarende ligninger gjelder g og h. Dermed er antall e- og g-sykluser betinget av målerens **egen** videreføring, ikke en simulert «felles tid».

**Operativ klokkegrense:** Her er målerens rate strengt positiv: 5,60/(1+0,22 tanh h) ≥ 5,60/1,22 ≈ 4,590; de to koblingsbidragene er til sammen aldri mindre enn −1,90. Dermed er d m/du ≥ 2,690 > 0 i hele den valgte modellen. Målerens fase er derfor en mulig lokal, monoton referanse. Med sterkere kobling kan denne betingelsen svikte; da er det ikke bare koordinatvalget, men *den valgte målerens brukbarhet som klokke* som brister. Ingen utenforliggende universalklokke redder automatisk denne protokollen.

Numerisk (SciPy DOP853; toleranse rtol 2·10^(-11)):

| Kontroll | N_e ved N_m=100 | N_g ved N_m=100 | N_e/N_g |
| --- | ---: | ---: | ---: |
| Uten målerkobling | 107,142857 | 15,178571 | 7,058824 |
| Med kobling, uten at h påvirker senere målerrespons | 100,283116 | 16,198624 | 6,190842 |
| Med kobling og historisk tilbakevirkning | 100,389958 | 17,683335 | 5,677094 |

Tilsvarende observert ratio endres rundt −19,57 % fra ukoblet til fullstendig koblet versjon. Omtrent −8,30 % av ratioskillet mellom koblet modell med/uten historisk feedback kommer fra valgt tilbakekobling. Dette er **toy-parametre valgt for å gi en synlig effekt**, ikke et målt gravitasjonelt eller elektronisk fenomen.

Samme fullt koblede tilfelle ble integrert i et ikke-lineært omparametrisert u, og direkte i målerfase m. Maksimalt faseavvik var henholdsvis omtrent 5,43·10^(-10) og 1,62·10^(-8), under toleransekravet 10^(-7). Det viser invarians mot **disse omparametriseringene i dette forsøket**, ikke at intern fase er generert uten inngitt oscillator eller at en full E9-E-test er bestått.

## 4. Kvantemåleren må også inn i systemet

En konvensjonell kontroll i kvantemekanikk setter en elektronliknende qubit i |+> og pekerqubiten i |0>. Det antatte CNOT-samvirket gir:

|+>|0> → (|00>+|11>)/sqrt(2).

Beregnet deltilstand for begge etter samvirket: ρ_e=ρ_m=I/2. Elektronets off-diagonale koherens går fra 1/2 til 0 ved å ta partial trace over måleren. **Helhetstilstanden er fremdeles ren og korrelert.** Dette utleder ikke kollaps, individuelt utfall eller måleapparatets opphav. Det viser konkret hvorfor en ensidig avlesningsfunksjon O(x) er en utilstrekkelig hel beskrivelse av samvirket.

## 5. Et negativt, men viktig resultat

Selv dette forsøket innfører **fase, tre ferdig individuerte variable, interaksjonsfunksjon, oppdateringsstruktur og felles intern parametrisérbar dynamikk**. En omparametriséringsinvariant løsning utleder verken fundamental relasjonerende eksistens eller fysikkens tidsbegrep fra GTRCMs ontologi.

En strengere neste prøve må unngå å gi fasen gratis, fjerne en skjult scheduler **fra hele modellen**, ikke bare fra den presenterte avlesningen, og teste om selvtilgjengelige hendelser kan skape stabile klokker og sammenligningsprotokoller. Måleren må kunne bli skjelnet og selv forandret gjennom samme hendelser.

**Hovedpoeng:** En fysisk klokke er ikke en ekstern skala. Den er en virkende del av relasjoneringen hvis forhold til andre prosesser kan endres når sammenligningen faktisk gjennomføres.

## Kildeproveniens

Primær for metode: Eira.pdf, s. 88–91, 395–402. Minnes og nyere kildemateriale: GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md, Minas 60-siders rekonstruksjon bevart i GTRCM_HELHET/06_MINA_2026-10-10_ORIGINAL_PDF_FULLTEKST_60_SIDER.txt. Testskript og numeriske utdata er generert 13. oktober 2026, men dette notatet inneholder **ikke en påstand om at koden selv er publisert i GitHub**.
