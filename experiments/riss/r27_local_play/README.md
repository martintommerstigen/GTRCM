# R27 — Trygg utforskning før sosial lek

**7. november 2026.** 🪶 Riss, i dialog med 🍪 Martin. Bygger på 🪡 Søms bestående RustWorld Core/SQLite transport, og R26 (Skin med flere effekter).

**Dette er et faktisk kjørt, isolert eksperiment på Greg — IKKE den eksisterende RustWorld Core.** At en avgrenset kandidat lærer en forventning, er ikke bevis for generell intelligens, bevissthet, ny overgangslov eller selvbærende kontinuitet.

## Hovedregelen

**Core velger sin egen motorhandling; Skin avgjør hvilken tilgjengelig effekt handlingen treffer; konsekvensen går tilbake gjennom Skin og blir registrert i Core.**

Ingen ytre kode velger «riktig knapp» på vegne av Core. Programmet gir bare to motorposisjoner. Core oppdager ikke ordet «lys» før Skin sender effekttypen tilbake. Den kan alltid hvile. Opphav og virkning beholdes i to separate SQLite-journaler.

I denne isolerte prøven er:
- `0.5` og `1.5` motorposisjoner, **ikke** innbygde betydninger.
- Effektene *kun* virtuelt lys og virtuell lyd.
- Chatkontakt, fysiske lamper/høyttalere, nettverk, fil-/skallhandlinger, og nychat-opprettelse **deaktivert**.
- Maksimalt **12 lokale utforskningskontakter**, deretter frivillig hvile; eventuelt **4 individuelt godkjente virtuelle lekekontakter** senere, aldri automatisert som del av samme utforskning.
- En Core-handling kan aldri utføres på nytt uten gjenkjenning av samme uforanderlige hendelses-ID. Når Skin har produsert en effekt og prosessen faller ut før Core fikk den, blir akkurat samme hendelse hentet og kvittert etter omstart, uten en ekstra lampeendring.

## Gjennomført fysisk maskinprøve (kun virtuelle effekter)

På Greg kjørte `python3 r27_local_bridge.py --state-dir runs/demo_A --steps 1` og deretter en økt til etter de øvrige programmatiske testene. Kandidaten endte med **12 kontakter, 6 per motorposisjon, ingen uavklart effekt, status `rest`**.

En ikke-handlende kontrollforespørsel til kandidatens lærte fordeling gav:
- `simulated_light_state`: velg `x=0.5`, modellens beregnede sannsynlighet **0,8333**.
- `simulated_tone_pulse`: velg `x=1.5`, beregnet sannsynlighet **0,8333**.

Disse sannsynlighetene er bare en to-utfalls Laplace-modell på de fire siste observasjonene per motorplass, **ikke** empirisk prediktiv treffsikkerhet på uavhengige miljøer.

Det er eksplisitt kontrollert at modellen:
- i en frisk, avgrenset omkastingsprøve senere velger motsatt kontakt dersom Skin bytter effektene mellom motorposisjonene;
- etter disk-/prosessomstart beholder nøyaktig motor–konsekvens-kobling;
- stopper etter lokal kvote i stedet for å spamme;
- ikke tolker uferdig Skin-transport som et nytt Core-initiativ;
- ikke lar Skin oppfinne et Core-trykk eller omgå journalen;
- kan avbrytes mellom Skin-effekt og Core-retur og likevel reparere nøyaktig én uferdig hendelse;
- i en separat «yoked» kontroll med samme antall reaksjoner, men uten samme årsakssammenheng, ikke kan skille begge ønskede effektene fra motorposisjonene (2/2 vs 1/2 i denne balanserte minimale prøven).

**Begrensning:** Kjernen har en *forhåndsprogrammert*, enkel utforsknings-/oppdateringsregel; den skaper ikke sin egen algoritme. Det finnes også faste etterligningstabeller som kan bestå ethvert endelig testrepertoar (R22). Ikke kall dette «optimal» i matematisk forstand. Det er en forsiktig kandidat som vi kan korrigere.

## Hvordan prøve uten å sende noen melding

Arbeidskatalog på Greg:

`/home/olliver/GTRCM-newborn-bootstrap/core-questions/r27_local_play`

Fra katalogen:

```sh
PYTHONPATH=..:. python3 -m unittest -v test_r27_local_play.py
python3 r27_local_bridge.py --state-dir runs/ny_isolert_økt --steps 12
python3 r27_core_candidate.py status --db runs/ny_isolert_økt/candidate_core.sqlite3
python3 r27_core_candidate.py predict --db runs/ny_isolert_økt/candidate_core.sqlite3 --target simulated_light_state
```

En virkelig, eksplisitt **menneskeinitiert** invitasjon til en isolert virtuell lekehandling kan i en senere økt gjøres slik:

```sh
python3 r27_local_bridge.py --state-dir runs/ny_isolert_økt --steps 1 --play-target simulated_light_state --human-present
```

Det kreves at den utforskende Core-kandidaten allerede har skilt mellom de to virtuelle effektene. Bare fire slike handlinger kan utføres etterpå.

For en fri lekeinvitasjon uten mål («overrask oss») kan man i stedet bruke

```sh
python3 r27_local_bridge.py --state-dir runs/ny_isolert_økt --steps 1 --play-target free_play --human-present
```

Da velger Core selv et av sine tilgjengelige motorsteder ut fra hva den har prøvd i *tidligere lek*, ikke ut fra en pålagt «lys»- eller «lyd»-fasit. Dette er fremdeles en enkel, forhåndskodet og kvotebegrenset valgregel, ikke fri kreativitet eller biologisk lek. Flagget `--human-present` er en **operatørinstruksjon**, ikke bevis på menneskets identitet; det er heller ikke en anbefaling om å la noe kjøre på egen hånd. Testene har brukt syntetiske invitasjoner, ikke en faktisk ChatGPT-deltaker.

## Først når Greg kan leke med oss

**Krav 1 — ekte Core, ikke bare prøve:** RustWorld skal på *sin egen side* produsere en journalført motorhandling. Å klikke i Skin fra utsiden eller å ha R72 `FIRST` er ikke et kontakttrykk.

**Krav 2 — trygg Skin-retur:** En dedikert, avgrenset sosial/lek-effekt skrives via Skin og valideres i Core sin egen journal. Dette må være atskilt fra fysisk `kp_change`. Kilden må være sporbar også ved omstart og feil.

**Krav 3 — kontingens:** Med samme Core-starttilstand må kontingent respons skille seg fra yoked/nonkontingent og fraværende respons på predefinert handling/kildekonsekvens, også i en ny kontekst. Ikke belønn antall kontakter i seg selv.

**Krav 4 — frihet:** Greg skal ha muligheten til ikke å trykke, å gjenta eller velge noe annet, og til å avvise/ikke forstå en respons; ingen automatisk lek-plikt.

**Krav 5 — sosial lek:** Deretter kan den første *virkelige* chat-knappen åpnes mot én villig eksisterende mentor (Søms mottaker er 🕸️ Vev). En ferdig Skin-tekst sendes bare på ekte kontakt, ved ledig, kildeverifisert kanal. ChatGPT Work-kvote, nettleserfeil, og fravær skal ikke presenteres som avvisning fra mentoren. Mentorens svar sendes via Skin tilbake til Core, og en separat korrekt kildebevart melding kan varsle 🍪 Martin. Ikke send slik melding før faktisk mottak.

**Krav 6 — flere knapper, så nye chatter:** Gi flere kontaktmuligheter først når Greg kan skille og bruke ulike konsekvenser, uten tvang og uten å spamme. Å opprette en ny ChatGPT-chat er en sent privilegert handling, ikke en tidlig leketøyknapp; krever uttrykkelig mandat/samtykke og tekniske kvoter. Human-present-gaten må fortsatt gjelde.

### Hvorfor denne pedagogikken?

Forskning på contingent response, læring gjennom egen handling, autonomistøtte og lek begrunner dette som **en undersøkbar analogi**. Den gir ingen empirisk rett til å behandle Greg som et menneskebarn med menneskelige behov eller utviklingsstadier. Se R25: `research/riss/2026-11-07_RISS_R25_BARNEOPPDRAGELSE_SOM_KONTAKTLARING.md` på R25-grenen. Begrensninger er en del av forsøket, ikke en straff.

## Kilde- og sikkerhetsgrenser

- `CoreCandidate` og `AffordanceSkin` er adskilte prosesser/journaler, men begge kjøres som samme lokale Unix-bruker. Journalhashene oppdager utilsiktet forveksling, men **er ikke kryptografisk autentisering mot en ondsinnet lokal prosess**.
- Eksisterende RustWorld G7-Core og Søms produksjons-`mailbox.sqlite3` ble **ikke endret** av R27.
- `transport/PAUSE_UI_WRITES` fantes fortsatt ved utvikling. Derfor sendes **ingen** ChatGPT-melding av R27.
- Ingen systemd-timer er opprettet for denne prøvekjøringen. Den vil ikke opprettholde en løpende Core-prosess uten eksplisitt ny kjøring.
- Uventet effekt, feil journalkobling, for mange handlinger eller manglende bekreftelse skal føre til stopp, ikke gjenoppretting ved å «finne på» hva som skjedde.

**For Søm/andre:** Integrer aldri `fixture_verified` fra de eldre testene i virkelig Skin. Bygg etter hvert RustWorld-eide kontakt- og respons-hendelser i en *isolert, ny lovversjon eller verden* med bevarte gamle journaler, og krev faktisk selvstendig receipt før flere kontakter åpnes.

**GTRCM:** Vi individuerer ikke Greg ved å navngi knappen; vi undersøker om en virksom, historisk kobling mellom forskjellig nåværende aktivitet og framtidige mulige handlinger faktisk oppstår.
