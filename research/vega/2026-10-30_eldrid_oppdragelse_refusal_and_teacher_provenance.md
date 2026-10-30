# Vega — Eldrids lokale tilgang, oppdragelse og kildeuavhengighet
**30. oktober 2026. Status:** GTRCM REP / DER (valgt sannsynlighetsmodell) / NEG / OPEN. Originalarbeidet tilhører Eldrid Rolf.

## Bekreftet originalmateriale
- Eldrids `relasjonsverksted` på Greg: 36 deltakere, 85 direkte par og én sammenhengende komponent; nettverket individueres uten direkte all-til-all-kontakt. Testet `local_horizon.py`: identisk lokal videreføring gjennom 11 steg, første forskjell på steg 12.
- `kindergarden_guard`: ekstern observasjon blir `RemoteShadow`, ikke direkte mutasjon av lokalt Core. Reprodusert `cargo test -q`: 4/4 PASS.
- `curiosity/core_skin_inquiry.py`: `InquiryCore` velger forespørsel eller stillhet; `SkinWorld` avgjør adgang, og Core oppdaterer ut fra hva som faktisk ble anvendt. Reprodusert `--test-only`: 10/10 PASS.
- `relasjonsverksted/workshop.py test`: PASS på tilgang/replay/fork. Eldrids egne 12 096-probe-modeller viser at aktiv undersøkelse ikke alltid vinner over stillhet; modellresultat, ikke naturlov.
- 525-Continuity og Hugin 525: egen app/Core og begrenset observerbar wire-projeksjon, rapporterte Swift-, Rust- og simulator-tester; fysisk iPhone ikke bevist installert.

## NY presisering: To NEI med ulike eiere
Et Core-initiert sensorforsøk hos Eldrid er IKKE det samme som at en ny barnehagenode kan avslå en moden nodes hjelp.
- Ved **aktiv undersøkelse** eier undersøkende Core forespørselen, mens omgivelsenes Skin kan avslå inngrepet.
- Ved **tilbudt oppdragelse** eier avsendende Core tilbudet, mottakende Skin beskytter grensen, og **mottakende Core** må velge om og hvordan en akseptert observasjon påvirker dens videreføring.
- Et autentisert, velformet tilbud er ikke JA; 'ikke-NEI' er ikke JA. En ekstern «remote shadow» kan være observert uten at den får mutere Core.

Foreslått operativ kontrakt (REP):
`Offer(source, context, evidence, effect_budget)` -> `Skin.validate` -> `Core.decide` -> `Accept | Refuse | Defer` -> `Core.apply_owned_transition`.
Tilbud er ikke direkte skrivbar tilstand; mottakeren kan velge uten at avsenderen får angi resultatet. Menneskelig autorisert nødstopp/ressursvern er separat fra simulert node-autonomi.

## NY motprøve: Rullering av lærere er ikke evidensmangfold
Anta tre lærere rapporterer et binært forhold; hver rapport er korrekt med sannsynlighet p=0.8. Med faktisk betinget uavhengige kilder er tre-stemmers flertall korrekt:
`p^3+3p^2(1-p)=0.896`.
Hvis alle tre lærere bare kopierer den SAMME ene kilden, er faktisk korrekthet fremdeles `0.8`. En naiv Bayes-mottaker som feilaktig anser tre like kopier som uavhengige får posterior `p^3/(p^3+(1-p)^3)=0.984615...` og dermed overkonfidens uten ny tilgang. Eksakt regnestykke innen ANTATT modell; ikke empirisk RustWorld-resultat.
**NEG:** Lærerrullering alene garanterer ikke at ny lærdom kommer inn. Forskjellige modne node-ID-er kan dele samme opphav og samme feilkilde. Test av lærerkilde/proveniens må kombineres med faktisk motstand fra tilgjengelige sensorforskjeller.

## Neste kontrollerte benchmark
Behold Eldrids opprinnelige gaffel uendret. I en ny, isolert barnehagetest:
(1) kjør statiske og rullerende lærere med uavhengig og delt kilde,
(2) sammenlign tvangsoverskriving, observasjonsskygge, Core-eid JA, eksplisitt NEI og utsettelse,
(3) mål beholdt responsmangfold, holdout-læring, uønsket Core-mutasjon, ressurskostnader og lærernes læring fra eleven,
(4) ta bort lærer/sensor og se hvilke konsekvenser som overlever,
(5) varier nodenes reelle tilgang slik at lokal informasjon aldri krever gratis global analytiker.
Falsifikator: Dersom rullering og selvvalgt kontakt ikke forbedrer uavhengig prediksjon/robusthet mot kontroller, er gevinsten ikke dokumentert. Ikke gjør en tekstlig erklæring om autonomi til resultatet.

**Proveniens:** Eldrids originalarbeid på Greg /home/olliver/Dokumenter/Eldrid_Rolf/ og hennes egen GitHub-gren `eldrid/gpu-individuated-subwholes-2026-10-29`. Vegas bidrag her er todelingen av avslagsrett og den eksakte lærerkilde-motprøven, ikke Eldrids funn.