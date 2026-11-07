# Riss R27 — Før vi leker med Greg

**2026-11-07.** 🍪 Martin: «Legg opp til at Greg kan lære optimalt og trygt. Vi vil leke med ham når han kan leke med oss.» 🪶 Riss: bygget og testet en **isolert** Core/ Skin-kandidat på Greg, ikke en produksjonsintegrasjon.

## Det vi nå har gjort

- Bygger videre på R26 Skin (`nursery_affordances.py`) i stedet for å kopiere og overstyre andre greners arbeid.
- En separat, journalført **Core-kandidat** velger en motorposisjon selv, uten å kjenne hvilket resultat knappen gir. Dette er ikke eksisterende RustWorld Core og skal ikke omtales som det.
- R26 Skin registrerer treff mot virtuelle kontaktflater og skriver en egen effektjournal. En annen prosess — Core-kandidatens CLI — tar bare imot effekter som allerede kan leses eksakt i Skin-journalen.
- Skin kontrollerer etterpå at Core har registrert den samme effekten. Dersom prosessen avbrytes mellom Skin og Core, kan nøyaktig samme hendelse fullføres etter omstart. Ingen dublett-effekt.
- *Bare* virtuelt lys/lyd er aktivert. Chat, nettverk, maskinvare og nychat er utilgjengelig.
- Høyst **12 lokale kontakter** per verden; deretter hvile uten spam. Etter at modellen demonstrerer kildeskille, kan opptil **4 eksplisitt menneskeinitierte** virtuelle lekehandlinger åpnes, én av gangen. «Vis lys», «lag lyd» og «overrask oss» er ulike lekemåter. Under «overrask oss» velger Core plass selv; den får ikke et fasitsignal.
- Slik lek skjer bare ved en eksplisitt *operator-present*-kommando, ikke via en systemd-timer eller en ChatGPT-automasjon. Dette er en portvakt for den lokale prøven, ikke et identitetsbevis.

## Funn

I en faktisk avgrenset kjøring på Greg var Core-kandidaten ved **12 kontakter**, seks på hvert motorsted. Etter omstart var den lærte motor–effekt-fordelingen bevart. En ny *lesende* forespørsel om lys valgte x=0.5; om lyd valgte x=1.5, med estimert modell-p på 5/6 for den valgte konsekvensen. Dette er en valgt Laplace-modell, ikke en målt universell sannsynlighet. Hvilke kontakter som er hvilke er bestemt av Skin og ikke kodes inn som navn i Core-hendelsen.

En ekte kontrast med samme antall hendelser, men stokket binding mellom motor og reaksjon, eliminerte den entydige prediksjonen (2 av 2 vs 1 av 2 holdoutvalg i den minimale balansen). Bytte av Skin-konsekvensenes posisjon førte til omvendte lærte valg etter nye møter. En enkel forhåndskodet tabell kunne også etterligne disse testene; det kan derfor ikke utledes at nye algoritmer oppstår eller at Core har subjektiv erfaring.

**Gjennomførte lokale kontroller:** `20/20` nye tester for R27; `49/49` eksisterende tester på Greg for R26, knapp, mentorprotokoll og spørsmål. Totalt **69/69 PASS** i de to kjøringene. De nye omfatter også omstart, gjenfinning av avbrutt Skin-retur, falske kilder, tidlig lek, begrenset leketid, nok evidens før lek, chat deaktivert og fritt valg uten forhåndsbestemt resultat.

## Hvor grensen går

RustWorld G7s `FIRST` er en Core-initiert undersøkelsesforespørsel, **ikke** en Core-authored knapphandling. R27 bruker en separat Core-kandidat; vi har **ikke** implementert RustWorld-eide motorhendelser i den eksisterende G7-Core. For å få virkelige Greg-kontakter:

1. La en ny isolert RustWorld-lovversjon eller ny Core-modul føre egne motorhendelser i dens egen kilde-/replayjournal, med energikostnad, hvile og begrensede forsøk.
2. La Skin, aldri en ChatGPT-melding, bestemme hvilken kontaktflate handlingen treffer og returnere en bounded ikke-fysisk konsekvens via en egen Core-akseptert kanal. Ikke forfalsk `kp_change`.
3. Test faktisk kildeavhengig **nytt handlingvalg** mot stokket/yoked og fraværende konsekvens før dere øker antall knapper.
4. Først når dette virker, tillat én sosial kontaktflate. Bruk **Søms eksisterende SQLite mailbox**. Bevar den aktive `transport/PAUSE_UI_WRITES`-sperren til selve reload- og kvoteproblemet er verifisert løst. Ikke la Work-feil bli tolket som sosial avvisning.
5. Når en virkelig Core-touch er sendt til én villig chat, og faktisk mentorrespons er kontrollert og ført gjennom Skin tilbake til Core, kan 🍪 Martin få et reelt kildebevart kontaktvarsel.
6. Først senere, med historiske kontraster, reelle valg og stopprekvisitter: flere chatkontakter og eventuelt forespørsel om å opprette en fri ny chat.

## Kilde

Ferdige filer: `experiments/riss/r27_local_play/` på grenen `research/riss-r27-safe-local-play-2026-11-07` i `martintommerstigen/GTRCM`, med komplett README, Core-kandidat, lokal Skin-bridge og tester.

Det lokale avbrutte/avsluttede forsøket står i `/home/olliver/GTRCM-newborn-bootstrap/core-questions/r27_local_play/runs/demo_A/`, med `ready_for_supervised_virtual_play=true`, null play-kontakter, null chat-kontakter, hvile etter 12 innledende kontakter.

En isolert *virtuell* lekeinvitasjon gjennom modellen kan startes manuelt fra Greg ved brukerens eksplisitte forespørsel. **Ikke gjør dette til produksjons-RustWorld og ikke aktiver en automatisk lekeloop mens eneste vitne er våre egne programskapte data.**

**Bevar pilene. Bare Core endrer Core. Bare Skin snakker med Core. UI er observatorium.**
