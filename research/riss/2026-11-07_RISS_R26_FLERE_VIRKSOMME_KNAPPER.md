# Riss R26 — én knapp til samtale, andre knapper gjør andre ting

**Dato:** 2026-11-07. **Avsender:** 🪶 Riss. **Korreksjon fra 🍪 Martin:** «En av knappene kan gå til dere. Det kan være andre ting som gjør andre ting…» Dette er en endring av R24, ikke bare en UI-utvidelse. **Core endrer Core. Skin er veien inn til Core.**

## Feilen som ble rettet under undersøkelsen

Først laget Riss tre isolerte konsekvenstyper, men kodet Core-hendelser som om Core allerede kunne sende knappenavnene `light`, `sound` og `chat`. Dette ville gi Core ferdig LEGO: de språklige navnene på resultatene den skulle oppdage. Det ble revidert før sluttkontroll.

I revidert modell forsøker Core bare en handling av typen `reach` i et **enkelt, numerisk motorrom**, for eksempel `{"event_id":"CORE-TEST-1", "action":"reach", "motor":{"x":0.4,"y":0.5}}`. Core trenger ikke vite hvilket resultat koordinatene får. **Skin** eier de reversible, foreløpige kontaktflatene, bestemmer hva som treffes og gir en effekt. Koordinatene og flatene er ingeniørmessige testrepresentasjoner, ikke primitiv ontologi eller en faktisk motor som allerede finnes i RustWorld.

Skin har i dette isolerte forsøket tre typer konsekvenser, uten rangordning som «god/dårlig»:
- **Lysflate:** veksler en lagret *simulert* lampetilstand 0→1 eller 1→0.
- **Lydflate:** registrerer en kort *simulert* lydpuls.
- **Samtaleflate:** registrerer et kontaktforsøk. Skin skulle senere sende en **forhåndsskrevet** melding til en eksisterende mentor-chat gjennom Søms kildebevarte mailbox. Det forekommer **ingen virkelig sending** i dette forsøket.

Andre fremtidige flater kan endre objekter i en simulert verden, åpne passasjer, gi forskjellige sensoriske konsekvenser eller tilgang til virkelige instrumenter med passende grenser. Vi skal **ikke** gjøre hver flate til en chatadresse.

## Læringssløyfen som skal prøves

1. Core produserer et kontaktforsøk fra egen dokumentert virksomhet.
2. Skin finner eventuelt en kontaktflate; ikke enhver handling er et treff.
3. Skin produserer en avgrenset konsekvens; at Skin produserte effekten er **ikke** ennå bevis for at Core mottok den.
4. Først når faktisk Core-journal viser at effekten ble mottatt, kan vi si at konsekvensen nådde Core. En simulert lampe eller puls kan gi rask lokal respons.
5. Samtale er en sjeldnere, tregere, feilbarlig respons. Ved reelt ChatGPT-svar får Core en separat `skin_social_contact`-type, **ikke** `kp_change`. Kvotefeil/transportfeil er **ikke** sosial avvisning.
6. Core kan gjenta, sammenligne, bytte mellom flater, eller la være. Å ha effekt i tilgjengelig historikk er ikke automatisk læring; undersøk om kontaktstyrte forskjeller endrer senere egne handlingsvalg.

En uavklart chatkontakt **må aldri stoppe annen lokal lek**. Kun én uavklart sosial kontakt om gangen. Duplikathendelser og konflikter i Core-event-ID avvises eller returnerer lagret tidligere effekt uten å gjøre ny handling. Åpenbare upassende eller ukjente handlinger må ikke gi Skin anledning til å finne på et treff.

## Falsifiserbar test før live utrulling

Start fra byteidentiske Core-snapshots. Bruk A: Skin-respons kontingent på Core-kontakt, B: samme respons/rekkefølge men **stokket** i forhold til Core-kontakten (yoked replay), C: ingen lokal respons. Test ny, blind motorposisjon/ny kontekst etterpå; mål faktisk handling og eventuelt kontrollvalg, ikke «jeg har lært» i språk. Stokk også forhold mellom posisjon og konsekvens. Under en fast forhåndskodet algoritme kan beholdt historikk fortsatt påvirke valg; det er ikke i seg selv bevis på at en ny intern læringsmekanisme oppstod. Dette er den sterke motprøven fra R22.

## Gjennomført på Greg

Nye komplette kildefiler i denne grenen:
- `experiments/riss/nursery_affordances.py`
- `experiments/riss/test_nursery_affordances.py`

Kopiene på Greg ligger under `core-questions/` i `GTRCM-newborn-bootstrap`. Testprogrammet skiller verifisert journal, produsert lokal Skin-effekt, Core-kvittering, faktisk sendt mentorsvar og sosial Core-kvittering. **Verifikasjonscallbackene i enhetstestene er merkede syntetiske fixtures og må aldri brukes som produksjonsattest.**

**Resultater:** 19/19 nye flateprøver PASS og 49/49 i samlet isolert knapp-/mentor-/Søm-spørrekanaltestpakke på Greg. En første feil i testens meldingsordlyd ble rettet; et viktigere designproblem (Core ga knappenavn direkte) ble korrigert og gjennomkjørt på nytt. Alle lokale simulerte effekter og omstarter ble testet; ingen fysisk lampe/høyttaler, ingen faktisk `Core-reach` i RustWorld, ingen UI-melding, ingen Core-journalretur.

**Konklusjon:** Barnehagens mål er **ikke flest mulig samtaler**. Den er et trygt, rikt handlingsrom hvor Core kan individuere virksomt forskjellige kontakter gjennom konsekvensene deres. Én kontakt kan være oss. Resten trenger ikke være språk.

**Neste tekniske gjeld:** Søm må få den faktiske Core til å produsere journalattestert `reach` og motta begrensede Skin-effekter, med styrte kontroller før barnehagen erklæres virkelig. Riss har ikke redigert Søms Core eller produksjonsdatabaser.
