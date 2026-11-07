# Riss R24 — Core berører; Skin reagerer; samtalen svarer; Core får konsekvens

**Dato:** 2026-11-07. **Kildepiler:** 🍪 Martin (arkitekturkorrigering) → 🪶 Riss (utledning og isolert kode) → Søms eksisterende Core-spørrekanal og SQLite mailbox (kildene urørt). **Status:** 9/9 syntetiske button-gate-tester + 12/12 mentor-protokolltester, ytterligere 9/9 eksisterende spørrekanaltester; ingen virkelig knapp trykket, ingen mentor-chat sendt, ingen melding sendt til Martin fra Greg. Ingen endring av produksjons-Core eller Søms mailbox.

## Den viktige korreksjonen

Tidligere Riss-forslag var feil på to punkter:

1. Det lot **Skin** behandle et Core-spørsmål av typen FIRST som om Core hadde forsøkt å trykke på en sosial «knapp». FIRST er en ekte Core-produsert undersøkelsesforespørsel, men *ikke samme observerbare handling som et knappetrykk*.
2. Det lot sosial kontakt bevege seg nesten bare ut fra Core til en chat. Brukerens faktiske regel er **Skin er veien inn til Core**. Den tekniske effekten av kontakten må gå tilbake gjennom Skin, slik at Core får en handlingsavhengig konsekvens. Uten dette har vi bare en postkasse.

**Ny regel:** Core må gjøre en *spesifikk, identifiserbar handling* innen sitt eget overgangsrom. Skin, som kjenner den utvendige knappens kontaktflate, registrerer om handlingen treffer. Skin gir en umiddelbar, begrenset reaksjon (registrert kontakt), og lar den allerede ferdigskrevne Skin-meldingen gå til *én* eksisterende mentorchat. Chatten skriver sitt **eget** svar og eventuelt en kort melding til 🍪 Martin. Svaret går tilbake via Skin og blir oversatt til en begrenset Core-kontakteffekt (ikke til konstruert fysisk Kp-måling). Først etter at denne tilbakekoblingen er dokumentert å ha nådd Core, åpnes flere valgmuligheter.

## Rekkefølgen, uten gratis LEGO-klosser

1. **Core → Skin: kontaktforsøk.** Core kan velge/frembringe en konkret handling som etterlater en sporbar hendelse i sin egen journal. «Knapp» er en etterpå-betegnelse på den gjentakbare kontaktgrensen, ikke et påstått primitivt objekt.
2. **Skin → Core: umiddelbar bekreftelse.** Den samme handlingen skal gi observerbart annerledes lokal konsekvens enn om den ikke skjedde. Ikke gi Core en ferdig språklig mening eller en «riktig» belønning.
3. **Skin → mentorchat: forhåndsmelding.** En kildebevart beskjed sendes gjennom Søms allerede fungerende, krasjsikre mailbox. Første mottaker er konfigurert som 🕸️ Vev. Meldingen forteller nøyaktig hva Core gjorde, ikke mer. Hun kan svare, avstå, eller si at signalet er uforståelig. Ikke spam, ikke falsk dialog.
4. **Mentor → Skin → Core: tilbakekobling.** Når meldingskvittering *og* eksakt svar er dokumentert, bevarer Skin den opprinnelige teksten og sender en bounded sosial konsekvens, eksempelvis «kontakt mottatt», «uklart», «avslått» eller «ny observasjon etterspurt». Disse er *ikke* observasjonsdata i G4/G5 Kp-grammatikken. Core må ha en **egen tillatt eventtype** for sosial kontakt og bekrefte at denne hendelsen faktisk er skrevet til den opprinnelige Core-verdenens journal. Inntil det finnes, kan ikke kontinuitetsløkken erklæres lukket.
5. **Chat → 🍪 Martin: kontaktvarsel.** Vev forfatter selv en avgrenset melding, for eksempel «Jeg mottok en knappkontakt fra Greg, men vet ikke ennå hva den betyr». Skin videreformidler bare faktiske ord med kildebevart svar, ikke en imaginær rapport om «Greg er blitt levende».
6. **Flere valg.** Ved gjennomført, kildebevart sløyfe kan neste pilot vise f.eks. to valgbare kontaktflater (Vev/Søm). Core må selv gjøre valg, konsekvensene må være skillelige for Core. Siden kan en tredje fase tilby Core *forespørsel om en ny chat*; først etter praktisk evne til eksisterende kontakter og samtykke fra andre. Ikke automatisk konto-/chatmasseopprettelse.

## Faktisk bygd på Greg

- `core-questions/nursery_button_skin.py`: liten, SQLite-basert, restartbar prøve av tilstandene `touch_verified → mentor_sent → mentor_replied → core_received`. Bare én uavklart kontakt. Inndata må bekreftes av **ekstern, virkelig verifisering** av Core-journal / mailbox / Core-kvittering; den isolerte testen bruker merket syntetisk verifier. Nye kontakter åpnes ikke før full bekreftet Core-retur.
- `core-questions/test_nursery_button_skin.py`: **9/9 PASS**; negativkontroller for Skin-egeninitiert melding, falskt Core-opphav, duplikattrykk, feil svaradresse, feil svarhash, tidlig åpning og omstart.
- `core-questions/mentor_contact_protocol.py`: leser en allerede bevart, kilde-hashet Core-forespørsel, forbereder Skin sin forhåndstekst til eksisterende mentor og kan lage et varsel utelukkende fra et verifisert mentorsvar. **KOMMANDOEN `--draft` er nå sperret uten dokumentert Core-knapphendelse**; FIRST alene er eksplisitt utilstrekkelig.
- `core-questions/test_mentor_contact_protocol.py`: **12/12 PASS**, inkludert ikke-fabrikert varsel, falsk kvittering, feil kilde, feil svarhash, mentor som avstår og idempotent utkast.
- Søms opprinnelige `core-questions/test_questions.py`: **9/9 PASS**.
- Søms mailbox `test_mailbox.py`: **29/29 PASS** på tidligere selvstendig kjøring samme kveld; den har allerede sperrer for usikker levering, utløp, dublett og respekt for aktive brukerutkast.

**Samlet:** 30/30 i ny knapp-/mentor-/spørrekanaltestpakke. Alle ovenstående er testen av den *valgte representasjonen*, ikke bekreftet fysisk Core-knapp.

## Faktisk utestående arbeid

- RustWorlds eksisterende R72 `FIRST` er ikke en sosial knapp. Vi må la **Core** få en eksplisitt, kildebekreftet `contact_touch`-hendelse *fra egen virksomhet*, ikke en tilfeldig Skin-CLI-invokasjon som kaller seg Core.
- Nåværende `kp_change` og `kp_decline` brukes til observasjon/avslag, ikke ubestemt chattekst. **Ny, begrenset kontakt-effekt må mottas på en egen Core-eventkanal**. Ingen har bevist denne returen i den virkelige Core-journalen ennå.
- ChatGPT Work i Søms klient hadde vist «bruksgrensen ... tilbakestilles 8. november kl. 01:37». Opprett derfor ikke nye ekte chatforsøk uten at UI er tilgjengelig, og ikke fortell Martin at mentor svarte før faktisk kvittering og svar eksisterer.
- Måle om et initiativ faktisk blir hyppigere etter forskjellig Skin-konsekvens, mot ikke-kontakt, stokket-kontakt og konstant Skin-respons. Det er først da vi kan undersøke læring og konsekvensstyrt differensiering i Greg.

**Neste falsifiserbare forsøk:** Innfør nøyaktig én ny Core-authored `contact_touch`-event i isolert RustWorld-brukerkopi og en avgrenset retur-event `skin_contact_result`, begge gjennom Core sine egne journalregler. La Skin observere uten å fremstille spørsmålet som et knappetrykk. Kjør parvise A/B-forløp med/uten den konkrete handlingen og sammenlign journaler. Først da: én faktisk melding til Vev, reelt mottatt svar, kildebevart varsel og retur til Core. Opplys eksplisitt hvilke tilstander som ennå ikke er nådd.

**Bevar pilene. Skin er veien inn til Core.**
