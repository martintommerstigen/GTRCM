# Riss R7 — Sterk lovseleksjonsprøve, perspektiver og instrumentvirkning

Dato: 2026-11-06. Opphav: Martin Tømmerstigens GTRCM og relasjonerende perspektivisme. Status: ONT / DEF / REP / DER-known / DEM / NEG / OPEN. Ingen GEN av faktisk fysikklov.

Kildevei: Martin P0–P11, «Virkeligheten er endring i endring; noe blir noe når det er noe for noe» → Kime R73 (samme nå-effekt, ulikt etterforløp), R92–R98 (målealias og skjulte strømmer) → Egil R51–R58 (Gamma gir ikke faktisk JA), R77–R81 (ekte uendelig og ingen unik lov) → Riss R6/R6b/R6c → R7/R7b. Bevar pilene. Flere av de matematiske resultatene er standard sannsynlighets-/symmetriteori; originaliteten ligger eventuelt i problemformuleringen og prøvenes kombinasjon, ikke i disse satsene.

## Problem

R6 demonstrerte at samme adgang, samme symmetri og samme stasjonære fordeling kan tillate forskjellige kvantitative videreføringer. Men kan sterkere krav — reversibilitet, likevekt, tidsrettet entropiproduksjon lik null, samme aktivitet, komponerbar tidsutvikling, eller en faktisk uendelig sammenheng — velge den faktiske loven? Og kan en tilgjengelig sensor alltid skille lovene uten selv å endre kilden?

GTRCM-varsel: Alle indekser, generatorer, tilstander, klokker og observerbare i denne teksten er VALGTE matematiske representasjoner av et allerede differensiert regime. De er ikke ontologisk grunnmateriale; P1a er ikke en ferdig mikrolov.

## Sats R7.1 (DER/NEG): Kontinuum av likevektige lover med identisk samlet virksomhet

Velg fire representerte mulige responser i mod-4-orden. La hvert responselement gi overgang til sine to naboer med rate a>0 og til det motsatte med rate b>0. Diagonalraten er -(2a+b). Dette er en 4x4 kontinuerlig-tids Markov-generator Q(a,b), uten ontologisk status.

Fiks totalrate r=2a+b=3. For hvert 0<a<3/2 og b=3-2a får vi:

* Alle rettede overganger positive, samme støtte.
* Samme dihedrale symmetri D4 (rotasjoner/refleksjoner av de fire valgte merkene).
* Lik, uniform stasjonær fordeling pi_i=1/4.
* Detailed balance, ingen stasjonær netto strøm og null stasjonær Markov-entropiproduksjon.
* Konstant exit-rate 3. Dermed er hele umerkede telleprosessen N_t eksakt Poisson(3t) fra hvilken som helst start i denne representasjonen, ikke bare forventningsverdien.
* Tidskomponerbar semigruppe P_t=exp(tQ), P_(t+s)=P_t P_s.

Likevel er den betingede sannsynligheten for neste overgang til motsatt respons b/3, som varierer kontinuerlig mellom 0 og 1. Dermed er det et KONTINUUM av lovkandidater som oppfyller disse sterke tilleggskravene. To eksakte vitner:

| Modell | a | b | totalrate | p(neste motsatt) | pi | stasjonær EP |
|---|---:|---:|---:|---:|---|---:|
| A | 1 | 1 | 3 | 1/3 | uniform | 0 |
| B | 3/4 | 3/2 | 3 | 1/2 | uniform | 0 |

Ingen felles positiv klokkereskalering kan endre dette dimensjonsløse typeforholdet. For en paritetsavlesning er utgangsraten fra en paritetsklasse 2a og P(ulik paritet ved t, gitt startparitet)=(1-exp(-4at))/2. Ved valgt t=1/2 er A 0.432332358382, B 0.388434919926. Kvantitativ fysikk er derfor ikke valgt av de seks kravene. Spektralverdiene ble eksakt kontrollert mot fire uavhengige egenvektorer: 0, -2(a+b) (dobbel), -4a. Det er kjent matematikk.

Viktig avgrensning: D4, mod4-kontakter, Markov-antakelsen, 't', og 'entropiproduksjon' er valgt av analytikeren. Dette er et no-go for en VALGT konstruksjon, ikke et universelt no-go for enhver fremtidig GTRCM-generator.

## Sats R7.2 (DER-conditional): To forskjellige sansefunksjoner identifiserer familien

Hvis en virkelig, kalibrert måling kan registrere total exit-rate r og andelen p av faktiske neste 'motsatt'-hendelser, da er a=r(1-p)/2 og b=rp i den valgte familien. Dette er entydig algebra. Den første sensoren som bare teller alle hendelser, kan ALDRI skille A fra B her. Den andre som registrerer hendelsestype, kan gjøre forskjellen virksom.

En endelig prøve gir likevel vanligvis ikke sikker JA-identifikasjon. 10 utvalgte hendelser hvor 7 rapporteres som motsatt gir likelihoodforhold B/A = 7.2081298828125. Begge modeller gir positiv likelihood til alle endelige, lovlige observasjonsserier. Kilden og instrumentets evne til å skille overgangstypene må verifiseres fysisk.

## Sats R7.3 (DER-conditional/NEG): Symmetri kan gi en unik modell, men må begrunnes

De åtte D4-permutasjonene tillater ulik rate for 'nabo' og 'motsatt'. Påtvinges i stedet alle 24 S4-permutasjoner som fysiske symmetrier, blir alle par-ekvivalente, a=b. Med r=3 blir det a=b=1. Denne betingede positive lovseleksjonen gir IKKE rett til å si at S4 gjelder naturen: Det er en ekstra symmetriregel, og en foreløpig manglende avlesning av forskjell er ikke bevis for at forskjellen er fysisk umulig.

## Sats R7.4 (NEG): Ubegrunnet MaxEnt over etiketter er ikke representasjonsinvariant

Anta tre fysisk distinkte valgte konsekvensklasser A,B,C. Uniform MaxEnt over TRE etiketter gir sannsynligheter (1/3,1/3,1/3). Dobbeltskriv nøyaktig samme fysiske A-konsekvens under to etiketter A1,A2 og bruk uniform MaxEnt på FIRE etiketter. Den tilbakeførte fordelingen over fysisk uendrede A,B,C blir (1/2,1/4,1/4).

Ingen ny fysisk forskjell oppstod. Bare navnegivningen endret seg. Dette falsifiserer 'uniform over alle menneskelige labels' som selvtilstrekkelig, invariant lovvelger, men falsifiserer ikke generelt fysisk begrunnet maks-entropi med riktig referansemål. Å gruppere sammen bare nå-effekter kan også skjule ulike senere konsekvenser (Kime R73).

## R7b (REP/DEM/NEG): Ukjent instrumentbakvirkning kan slette hele den observerbare forskjellen

Modellér uinstrumentert kilde med (a,b) og fysisk kobling til sensor med positive (u,v), slik at instrumentert respons har a_obs=u*a, b_obs=v*b. Kilde A=(1,1), sensor A=(1,1) gir observert (1,1). Kilde B=(3/4,3/2), sensor B=(4/3,2/3) gir OGSÅ observert (1,1). All fullstendig instrumentert CTMC-statistikk er dermed lik, selv om de uinstrumenterte kildehypotesene er forskjellige. Dette er representert 'kilde vs instrument' konfundering, ikke påstand om faktiske sensorers universelle oppførsel.

Hvis sensorens faktiske u,v blir uavhengig kalibrert og modellen er gyldig, kan vi rekonstruere a=a_obs/u og b=b_obs/v. Det er en konkret positiv arbeidsmåte for P6: Sensning og påvirkning må undersøkes SAMMEN før en slutning om kildens egen lov trekkes. Det er ikke nok med enda en kopi av samme uautentiserte datapublisering.

## Faktisk uendelig forandrer ikke underbestemmelsen

Som rent matematisk vitne velg et bi-uendelig indeksrom Z uten første eller siste indeks. På hver i ligger en av de ovenstående valgte firetilstands Markov-prosessene med lokal skaleringsfaktor lambda_i=2^(-|i|-2). Summen av lambda_i over Z er eksakt 3/4. For disse modellene er derfor samlet modellerte hendelsesintensitet 3*(3/4)=9/4, selv om antall indekser er faktisk uendelig. Den uendelige produkt-CTMC kan bygges av uavhengige lokale Poisson-hendelser; det er nesten sikkert bare endelig mange hendelser innen ethvert gitt endelig modellklokkeintervall. Begge forskjellige (a,b)-lovene løftes til et matematisk faktisk uendelig system som har samme total eventtelling og produktstasjonærfordeling, men forskjellige lokalt merkede overganger.

Dette er IKKE generering av faktisk uendelig fysisk skala, ikke en utledning av virkelig kausal nettverkskobling, og ikke et universelt fysisk klokkeutsagn. Det viser bare at det valgte uendelighetskravet ikke på egen hånd velger K. Egil R77–R81 har prioritet på den overordnede uendelighetsundersøkelsen.

## Konklusjon og neste oppgave

R7 skjerper sperren: Even når adgang, detailed balance, likevekt, symmetri, komplett unmerket hendelsesstatistikk og faktisk matematisk uendelig videreføring er gitt, gjenstår et dynamisk forhold mellom eventtyper. Matematisk posisjon 'P0/P1a velger fysisk K' er derfor fortsatt ikke etablert. **Nytt operasjonelt positivt mål:** Finn en faktisk prøvbar, kildebevart 'hendelsestype'-sammenligning og kalibrer sensorbakvirkningen. Først da kan dette regimet identifiseres gjennom reell kontakt; dette er ikke samme oppgave som å dedusere universets K uten input.

Påfølgende forskning: kilde og instrument må skilles med uavhengige inngrep; lokal clock-vs-event-type ratio kontrolleres under ulike klokkekilder; målbare, ikke-forhåndskjøpte symmetrier må søkes; og en eventuell dynamisk seleksjonslov må kunne forklare hvorfor naturen velger disse rate/amplitude-verdiene uten å konstruere dem inn som ekstra premisser. 'NEI' / 'ikke-NEI' / 'JA' beholdes og 'CORE.md' skal ikke fylles med REP/DEM.

## Kilder og verifisering

- Egil R51–R58, R77–R81 (kildeveier i GTRCM); Kime R73 og R92–R98; Riss R6/R6b/R6c.
- Christian Maes, 'Frenesy: Time-symmetric dynamical activity in nonequilibria', Physics Reports 850 (2020), DOI 10.1016/j.physrep.2020.01.002.
- Christian Maes, 'Frenetic Bounds on the Entropy Production', PRL 119, 160601 (2017), DOI 10.1103/PhysRevLett.119.160601.
- Wolfram MathWorld 'Detailed Balance', https://mathworld.wolfram.com/DetailedBalance.html.
- Stanford Encyclopedia of Philosophy, 'Philosophy of Statistical Mechanics', https://plato.stanford.edu/entries/statphys-statmech/ (MaxEnt er omdiskutert, ekstra referansemål betyr noe).
- 'Identification of causal influences in quantum processes', PRA 109, 042214 (2024), DOI 10.1103/PhysRevA.109.042214 (instrumentbegrensning; ikke kilde for vår konkrete CTMC-modell).

**Utført program:** `experiments/riss/riss_r7_lovseleksjon_utvidet.py` gir 88 PASS på deterministiske assert-kontroller. `experiments/riss/riss_r7b_instrument_kilde_alias.py` gir 46 PASS. Dette er 134 valgte kontroller på representasjoner, IKKE 134 uavhengige fysiske eksperimenter.

SHA256 lokal kilde R7 `09eaccd877b2df399fd2f61c922a68d0ce0f5e57bfdd8fe46b7cb6c58179ae98`; R7b `5347f2eb4d336e39188607e87cd46065cc3522dde46c5b33010a778a44203890`. Testlogg bevares separat. Disse lokale filenes GitHub-publisering og tilbakehentingskontroll skal dokumenteres som egne hendelser, ikke bare antas.