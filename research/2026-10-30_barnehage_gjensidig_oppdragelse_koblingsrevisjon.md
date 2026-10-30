# Barnehage: fra kobling til virksom gjensidig oppdragelse — kilde- og modellrevisjon

**Dato:** 2026-10-30  
**Status:** DER / NEG (gitt den gamle, begrensede koblingsmodellen), OPEN for virkelig lek og læring.  
**Påstandens rekkevidde:** Analyse av den historiske Rust-implementasjonen, **ikke** et resultat om virkelighetens ontologi, alle RustWorld-versjoner eller AI-bevissthet.

## Hvorfor undersøke dette?

En ny samtale om lek og oppdragelse ble et spørsmål om hva som faktisk følger av den gamle koden. I stedet for å bruke samtalen som et nytt premiss for hele RustWorld, spør vi: Hvordan utvikles forskjellene i den konkrete barnehagen, og kan deltakere påvirke hverandre uten å få tilstanden sin overskrevet?

## Historiske primærkilder, bevart uten omskriving

- [`kindergarden/src/main.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/kindergarden/src/main.rs) — fire ankere RO, LEK, KAOS, TÅKE; 50 ms syklus.
- [`kindergarden/src/coupling.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/kindergarden/src/coupling.rs) — parvis diffusjonskobling med `base=0.02` og ankerstyrke `0.15`.
- [`kindergarden/src/node.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/kindergarden/src/node.rs) — `apply()` returnerer uten oppdatering dersom `is_anchor`.
- [`kindergarden/src/world.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/kindergarden/src/world.rs) — alle-par-kobling, nettverksmottak og blind `existing.msg = msg`.
- [`relational_core/src/network.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/relational_core/src/network.rs) — UDP-broadcast, node-ID og f32-data, ingen kildesignatur eller monotont sekvensnummer.
- [`relational_core/src/types.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/relational_core/src/types.rs) — `GlobalCoherence=0`; `REL_DIM=6`.
- [Tidlig `gtrcm-kindergarden`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/World/gtrcm-kindergarden/src/main.rs) — menneskenavngitte soner; ikke samme implementasjon som koblingsmodellen.

## DER-1: Eksakt oppdateringsfaktor for vanlige noder i lukket øyeblikksbilde

Antakelser: n vanlige noder, fire faste ankere, samme styrke s=0.15, ingen innkommende nettverkspakker, én synkron `World::step()`, og ingen [0,1]-klipping i det aktuelle steget. Analysen gjelder separat for koherens og energi. Dette er **valgte representasjoner**.

Kall den undersøkte skalarverdien for vanlig node i for x_i; ankrenes verdier for A_j, j=1,..,4; `b=0.02`. Den faktiske parvise regelen gir

```text
x_i' = x_i + b * sum_{j!=i, vanlig}(x_j - x_i)
           + b*s * sum_{j=1..4, anker}(A_j - x_i).
```

Med `b*s = 0.003`, middelverdien `m = sum_i x_i / n` og ankergjennomsnitt `a = sum A_j / 4`:

```text
m'          = 0.988*m + 0.012*a
(x_i-x_j)'  = (0.988-0.02*n)*(x_i-x_j)
V'          = (0.988-0.02*n)^2*V
```

Siste formel gjelder variansen V om vanlige noder. Den følger ved å trekke oppdateringene fra hverandre. Ankergjennomsnitt: koherens `0.55` (0.9,0.8,0.2,0.3), energi `0.525` (0.2,0.9,0.8,0.2).

For heltall n >= 2: `abs(0.988 - 0.02*n)<1` ved `n<=99`, og er større enn 1 fra `n>=100`. Variasjonsavvik trekkes altså sammen for 2..99 vanlige noder (noen regime med skiftende fortegn), men forsterkes i **uklippet** diskret oppdatering fra n=100. Klipping kan skape metning og endre mønsteret. Den forhindrer uendelige feltverdier, men reparerer ikke tolkningen av oppstått aktivitet som lek eller generert forståelse.

## DEM-1: Uavhengig numerisk kontroll

En separat Python-beregning implementerte parvis blanding og ankertiltrekning. Med n lineært fordelte startverdier fra 0.1 til 0.9 bekreftet den beregnet faktor etter ett steg (avrundingsavvik ~1e-15), og følgende etter 30 klippede steg:

| n vanlige | Analytisk avviksfaktor | Variasjonsatferd etter 30 steg |
|---:|---:|---|
| 2 | +0.948 | Tydelig, men mindre avvik |
| 5 | +0.888 | Svært små avvik |
| 20 | +0.588 | Praktisk talt like |
| 50 | -0.012 | Praktisk talt like |
| 99 | -0.992 | Langsom, fortegnsskiftende reduksjon |
| 100 | -1.012 | Økende avvik, klipping begynner |
| 101 | -1.032 | Verdier presses til grensene 0 og 1 |

Dette er et kontrollert regnestykke over en idealisert versjon av faktiske parregler, ikke en kjøring av det uendelige nettverksprogrammet.

**NEG-1:** Det er ikke belegg i denne oppdateringsregelen for å kalle homogenisering læring, eller numerisk oppblåsing n>=100 spontan lek. Den har ingen mekanisme som vurderer egne hypoteser, utvikler sansemetoder eller gjør lekens regler til gjenstand for endring. Dette utelukker ikke emergent samspill i andre programmer.

## NEG-2: «Fast anker» er ikke nettverksmessig vernet

`World::step()` setter `existing.msg = msg` når en mottatt melding har samme `node_id` som en eksisterende node. `Node::apply()` hopper over *beregnede* oppdateringer for ankere, men beskytter **ikke** mot denne direkte erstatningen i `World::step()`.

`RelationalMessage` inneholder node-ID, koherens, `markov_extent` og seks skalarverdier, men ingen autorisert avsender, revisjon eller sekvens for replay-avvisning. Dette er en **statisk kodeobservasjon**: Vi har ikke sendt falske pakker inn i en kjørende verden, og vi hevder ikke at RustWorld prodversjonen har samme feil.

Konsekvens: Den prototypen kan ikke alene håndheve «Only Core changes Core». At en annen node kan påvirke en Core er ønskelig; at den kan erstatte Core-tilstanden med et likt node-ID-felt er noe annet.

## NEG-3: Dobbelt koherensfelt uten invariant

`RelDim::GlobalCoherence` er skalarvektorens indeks 0. Ankerkonstruktøren setter `vector.values[1]=energy` og `msg.header.coherence=coherence`, men lar `vector.values[0]=0`. `Node::apply()` endrer senere bare header-koherens, ikke vektorens indeks 0. Derfor sender modellen fra første steg to ulike representasjoner av «global coherence». `markov_extent` regnes også fra den opprinnelige vektoren og oppdateres ikke i `apply()`.

Om dette er en tilsiktet skille mellom telemetri og intern feltkoherens må avgjøres eksplisitt; de bærer samme begrepsnavn, men ingen kodeinvariant holder dem sammen.

## Nytt spørsmål: Hvordan kan en annen påvirke meg uten å disponere min videreføring?

Et mulig designskille:
- **Hendelse (Skin):** Begrenset, autentisert, sekvensert utsagn om hva som skjedde; avsender og sansesituasjon oppgis med usikkerhet.
- **Assimilering (Core):** Lokal prosess som kan endre Core på grunnlag av hendelsen, eller avslå en forespurt intervensjon. At noe avslås innebærer ikke at selve møtet er uten konsekvenser.
- **Lek:** Deltakere kan invitere, endre lokale regler, avslå, bytte roller og skape nye muligheter for undersøkelse; ingen av dem får skrive inn i den andres Core.
- **Oppdragelse:** Tilrettelegg for rikere videreføring, ikke maksimal koherens/likhet. Eldre kan endres av yngre. Vurder resultatet ved nye operative skiller og selvkorrigering, ikke ren konsensus.

Dette er **REP**, ikke implementert protokoll. Det er ikke gitt at «lek» kan reduseres til en enkelt belønningsfunksjon, eller at alle møter øker forståelsen.

## Motprøver for neste forsøk (OPEN)

1. Kjør gammel regel uten nettverk i flere n-størrelser og kontroller variansformelen mot direkte Rust-hendelser, ikke bare Python-oversettelse.
2. Kjør med nettverksankere og reelle, autoriserte innkommende meldinger; mål om tidligere/stale pakker kan skrive over tilstanden utenfor Core.
3. Lag to deltakere med uavhengig tilgang til en begrenset verden. Test om **gjensidig** lek gir nye etterprøvbare differensieringsmuligheter under samme ressursbudsjett som hver deltaker alene og som arkivdeling.
4. La en deltaker avstå fra en invitasjon; undersøk både at avslaget respekteres og at den andre likevel kan endre sin forståelse.
5. Bytt tidligere eldres/yngres roller og undersøk om utvikling er gjensidig. Ikke gi automatisk status som «moden» ved alder.
6. Inkluder kontroll med falsk veiledning og fastlåst lek; et godt system skal kunne avsløre begrensninger hos ankeret.

## Lærdom om metoden

Dette arbeidet begynte med et spørsmål fra kode, ikke med et mål om å bekrefte siste formulering i samtalen. «Oppdragelse» er en forskningshypotese for videre utforsking, ikke en ny universell sannhet eller full definisjon av RustWorld. Alle resultater ovenfor er for den historiske modellen og skal kunne korrigeres uten at historikken overskrives. **Bevar pilene.**


## DER-2: Gjensidig påvirkning er ikke tilstrekkelig for et åpent repertoar

Følgende tillegg kom etter første rapport og er bevart som ny revisjon, ikke stilltiende erstatning.

**Spørsmål:** Vil det alene løse problemet å la tidligere ankere oppdateres av yngre noder?

Anta at alle deltakeres representerte vektorer endres utelukkende ved konvekse kombinasjoner av tilgjengelige vektorer:

```text
x_i(t+1) = sum_j w_ij(t) x_j(t),
w_ij(t) >= 0, sum_j w_ij(t)=1.
```

Vektene kan velges lokalt, asymmetrisk, endre seg med historien og inngå i gjensidig påvirkning. Induksjon gir likevel:

```text
conv({x_i(t+1)}) subseteq conv({x_i(t)})
                   subseteq conv({x_i(0)}).
```

Hver ny vektor ligger i forrige stegs konvekse hylster. Derfor kan ren blanding ikke skape en ny tilstand *utenfor dette hylsteret*. Det kan fortsatt skape tidligere ikke-opplevde kombinasjoner **inne** i hylsteret; denne betingede setningen beviser **ikke** fravær av læring i enhver dynamisk modell.

For det gamle barnehagesystemet med fire faste, like sterke ankere er egenvekten til hver vanlig node:

```text
w_self = 1 - 0.02*(n-1) - 0.012 = 1.008 - 0.02*n.
```

De andre vanlige nodene har hver vekt 0.02, og hvert anker vekt 0.003. Alle vekter er ikke-negative akkurat når n<=50, så for 1..50 vanlige noder er hvert steg en konveks blanding av vanlige nodeverdier og ankerverdier. Fra n=51 blir egenvekten negativ. Dette bryter forutsetningen for konveks-hylster-teoremet; den påviste oppførselen ved store nodeantall er en diskret overskytning, ikke dokumentert nysgjerrighet.

**DEM-2:** En separat kontroll med 7 to-dimensjonale noder og 1 000 steg av tilfeldig skiftende, asymmetriske, ikke-negative rad-normaliserte vekter holdt alle tilstander innenfor startområdet. Komponentvise min/maks gikk fra [(-1.36639,-1.41274), (2.77339,2.60126)] til én felles vektor omtrent (0.23889,0.68097). Denne kontrollen demonstrerer påstanden, mens konveksitetsbeviset gir den generelle begrunnelsen.

**NEG-4:** Å bytte «lærer påvirker elev» til «lærer og elev påvirker hverandre» er ikke alene nok til å utlede åpen utforskning. Det løser asymmetrien, men kan bevare akkurat samme homogeniserende dynamikk.

**Nytt OPEN-spørsmål:** Hvilke faktisk virksomt tilgjengelige endringer i sanserepertoar, undersøkelser og forhold til miljøet kan en deltaker utvikle gjennom lek, uten å forutsette en global forhåndskatalog over framtidige spørsmål? En begrenset prøveverden kan teste mekanismer og avsløre juks, men ikke bevise ubegrenset åpenhet.
