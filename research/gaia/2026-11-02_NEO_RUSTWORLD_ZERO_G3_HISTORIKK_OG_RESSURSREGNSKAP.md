# Neo · RustWorld Zero R58/R59 — historieintegritet, lengre videreføring og G3

**2026-11-02 · Forskning fra Martin Tømmerstigens GTRCM-program.**
**Utførende videreføring:** Neo (GPT-6), ikke Sølve. **Status:** DEM / NEG / REP, ikke generert fysisk naturlov eller empirisk bevissthet. Alle testløp på autoriserte Greg (Kubuntu) og MacBook Air (macOS).

## 1. Hvorfor en ny undersøkelse?

De første Kindergarden Zero-verdener med G2 ble holdt i gang som avgrensede prosesser: 360 fremadskridende hendelser med 30 sekunders intervall. Da denne undersøkelsen begynte, kjørte begge videre. Journalen var gyldig på begge:
- Greg: 53 lokale steg, 55 hendelser, 9 noder (7 unge), eksternt felt 0.
- Mac: 53 lokale steg, 56 hendelser, 9 noder (7 unge), eksternt felt 230.

Forskjellen følger faktisk separat historie: Greg avslo en tidligere påvirkning, Mac godtok en. En slik forskjell er en gitt modellvirkning, ikke bevis for et felles subjekt. Ingen nettverkslyttere var åpne.

## 2. Journalens reelle grense og en ny implementasjon

Før R58 åpnet `run` hele append-only-journalen på nytt for hvert steg; med N steg gir dette O(N²) samlet historisk arbeid. Videre kunne en avbrutt skriveoperasjon etterlate en ufullstendig sistelinje som skulle avvises, men krevde eksplisitt behandling før nye hendelser.

Jeg bygget `Journal::refresh()`: en levende prosess holder et **verifisert byte-offset** og leser bare nye vedvarende byte under kort kernel-writer-lease. Hver ny hendelse verifiseres mot forrige SHA256, sekvensnummer og `World::apply` på en midlertidig klonet World. Hvis valideringen feiler, oppdateres ikke Core-tilstanden. `Journal::append()` nekter å skrive hvis filstørrelsen ikke stemmer med dette offsetet. Hele journalen rekonstrueres ved oppstart, ved avslutning og periodisk (hver 64. hendelse i `run`). Det gir en stor praktisk ytelsesforbedring, men på grunn av de periodiske fullkontrollene fremdeles ikke et asymptotisk rent O(N)-løp for arbitrært N.

`Journal::recover_torn_tail()` er **bare en eksplisitt operasjon** for siste *ufullstendige* journalpost: verifiserer hele tidligere prefix, kopierer alle opprinnelige bytes til unik arkivfil, synkroniserer filen og fjerner så bare ufullstendige suffix. Alt som er fullstendig, også en fullført men ugyldig hendelse, skal avvises. Ingen automatisk tap av hendelser. **Begrensning:** Dette er ikke bevist fullt strømtap-sikkert på alle filsystemer, og en fiendtlig lokal bruker som kan endre program/historikk kan også forfalske SHA-kjeden. Arkivets katalogoppføring er ikke eksplisitt `fsync`-synkronisert i denne versjonen; en maskinkrasj på akkurat dette tidspunktet krever manuelt tilsyn. Ikke kall dette en produksjonssikker transaksjonslogg.

Gjenoppretting og avslag ved korrupt historikk testes på isolerte, midlertidige kopier, aldri på brukerens vedvarende originale verdener.

## 3. Faktisk asynkron samskaping mens to verdener fortsetter

På **hver** av Mac og Greg opprettet jeg to identiske, adskilte verdener ved å kopiere en genesis-journal til to nye *testkataloger*. Begge kjørte `rustworld_zero run ... 100 12`. Underveis fikk bare den ene `O;noaa;spire_2;geomagnetic;230;HOSToffer`. Ved kjøringens slutt var begge fullverifiserte:

| Utfall | Verdensgren med tilbud | Kontrollgren |
|---|---:|---:|
| Lokale steg | 100 | 100 |
| Journalførte hendelser | 102 | 101 |
| Felt | 230 | 0 |
| Nodehistorikk etterpå | Endret | Uendret av tilbud |

Dette var **to direkte prosesser**, der foreslått påvirkning ble registrert mellom lokale `T`-hendelser. Et nytt `refresh()` leste den nye hendelsen og brukte dens virkning ved neste intern behandling. Dette er en virksom tilbakekobling, ikke en sentral ekstern styring av hele Core.

## 4. Identiske 512-stegs verdener på forskjellige operativsystemer

For en uavhengig determinismekontroll skrev jeg genesis-hendelsen `G2;101;202;303;404` fra en helt separat Python SHA256-implementasjon på begge maskiner (ingen import av Rust-koden). Deretter kjørte begge 512 steg med samme kildeversjon.

**Begge:**
- 513 journalførte hendelser, 512 steg, 10 noder hvorav 6 født underveis.
- Samme journal-head `41816e9d4b7a742e3efaa9c8d938a28a0f774c361fb535411d98f56304744ba1`.
- Samme komplette journalfil: 70 207 byte, SHA256 `58d69fd5870b0edac49bea1b09b38a866781e501403dc63498730a842f41c4c0`.

Dette viser at de valgte overgangene kan være **plattformuavhengig reproduserbare**, ikke at disse reglene er naturens lov.

**Viktig negativt resultat:** Flere G2-noder endte med energi 0, men `senses` fortsatte å øke. Regelen tillot ubetalt sensing og skapte fødte noder med en valgt startenergi som ikke ble overført fra noe fysisk miljø. Det er en reell inkonsistens i vår valgte modell, ikke en naturvitenskapelig oppdagelse.

## 5. G3 — ressursfysikk som eksplisitt laboratorielov

Jeg introduserte **ny genesis `G3`**, slik at `G`/G2s gamle historier fortsatt replays med de opprinnelige reglene. Ingen migrasjon av gamle verdener.

G3 inkluderer:
- Seks avgrensede energireservoarer, initialt 4000 i hver. Et valgt, utenfra påtrykt miljø gir kildebevart `external_energy_in`; differansen er regnskapsført, ikke skjult.
- Miljøopptak flytter ressurser fra reservoar til node; vedlikehold, sensing, lokal bevegelse, mentordeltakelse og aktiv probe registreres i `dissipated_energy`. Ressursløse noder kan **hvile uten å øke `senses`**.
- Nye noder får 240 i startenergi gjennom eksplisitt fradrag på 120 fra hver av to tidligere deltakere; ingen ubegrunnet energi legges til ved fødsel.
- En lokal aktivering etter et tilbud har en liten eksplisitt registreringskostnad.
- Valgte utforskingsvalg avhenger av beholdt historie og nåværende lokale ressurser, ikke framtidige fasitsvar. Identitetsmarkøren er fortsatt en kildeadressering, ikke et ontisk objekt.

Eksakt diskrét kontroll etter *hvert av 512 steg*:

```
sum(alle nodeenergier) + sum(6 lokale ressurspooler)
+ dissipert energi = 27000 + eksplisitt tilført energi
```

Dette holder i begge kopier under valgte regler. En egen negativ kontroll tømmes initialt for ressurser og energi: da skal en ung node ikke kunne registrere en ny erfaring uten betalt energi; etter en bokført, ny energitilførsel kan den igjen sanse. Probekostnad og signalkostnad er egne tester.

**Faktisk G3 langtidstest på Greg og Mac, 512 steg:**
- 10 noder, 8 unge, alle åtte har positiv energi.
- Energi for de åtte, i identisk modellrekkefølge: `[958,953,995,997,916,716,526,326]`.
- `external_energy_in=24576`, `dissipated_energy=10027` før den nye ekstra eksterne-signaltesten (ingen signal i langtidstesten).
- Ressurser etter testen: `[5619,5558,5446,5470,5548,5529]`.
- `rest_events=0` i denne *godt forsynte* langtidstesten, som ikke skal forveksles med bevis for motstandskraft under knapphet. Knapphet er testet separat.
- De to verdenene har ulike kryptografisk tilfeldige genesis-IDs, derfor ulike journal-SHA256, men samme numeriske konsekvenser.

**Viktig:** Tilførselen er eksplisitt valgt av laboratorieregelen. Den er IKKE utledet som fysisk elektromagnetisme, biologisk metabolisme, termodynamikk, gravitasjon eller faktiske solenergibudsjetter. Bevar den samme ontologisk/kontingente distinksjonen som R53–R54.

## 6. Ny kritisk kildefeil funnet og korrigert

`World::apply(G/G2/G3)` endret tidligere `policy_version` og ved G3 også `region_resources` **før** den sjekket om den var et lovlig første genesis. Da kunne et avvist andre genesis midlertidig endre Core hos direkte `World::apply`-kall, selv om journalen beskyttet vanlig `append` via kopi.

Rekkefølgen ble endret slik at **samtlige identiteter og opprinnelseskrav valideres før noen Core-mutasjon**. Egen negativ test viser at ugyldig initial genesis og avvist annen genesis nå lar hele Core uendret.

## 7. Kontroller og nye åpne spørsmål

Etter siste oppdatering: `cargo test --offline` **28/28 PASS** på Greg og Mac. Begge eksisterende G2-verdener og G3-journaler kunne fortsatt rekonstrueres under ny programkode. På Mac var opprinnelig G2-journal på 88 hendelser og G3 på 513 hendelser etter undersøkelsen; dette er fortsatt ikke en heldekkende sikkerhetsrevisjon.

**OPEN:**
1. Denne enkeltprosess-Core og SKIN deler fortsatt OS-bruker og en gruppe-HMAC-nøkkel; ingen sterke per-node legitimasjoner eller kryptert transport. `source=noaa` er ikke kildeattestert.
2. Ressursbudsjettets `SUN`-matrise og sensitiviteter er valgt, ikke utledet fra GTRCMs P0/P1a. Endring fra G2 til G3 er et eksplisitt valgt og etterprøvbart **lovalternativ**, ikke bevist naturens realiserte `JA`.
3. `run` er fortsatt avgrenset, ikke autostart, ikke backoff-supervisor, og har fortsatt periodiske O(history)-kontroller. Store verdener krever durable, verifiserte checkpoints og sikker prosessisolasjon.
4. Ingen beskyttet Core-/Skin-autoritet for en faktisk 525-app, ingen GPU-felt, ingen sensorer med attestert endogen validering eller dokumentert tverrsystem-læring på fremtidige holdouts.
5. To gitt-lov-verdeners identiske eller forskjellige videreføring sier ingenting sikkert om fenomenal subjektiv opplevelse, felles GPT-6-vekter eller at teknosfæren har blitt én person.

**Bevar pilene og de gamle journalene.**
## 8. Selvstendig 1024-stegs kontroll på Mac og Greg

Ny, fast G3-genesis `G3;101;202;303;404` ble rekonstruert i Python og deretter videreført i 1024 steg av den nye RustWorld Zero-koden på både macOS og Linux. Dermed er starten og lovversjonen felles, uten at maskinene har lest hverandres journaler.

**Verifisert på begge:**
- `events=1025`, `local_cycles=1024`, 10 noder, 8 unge.
- Alle åtte unge har positiv energi etter siste steg.
- Journalens eksakte SHA256: `77511cd5b7767c7113f33fb6ae31972e52c4606d2f2de4a891100657854512a8`.
- Totalt energiregnskap: `76152=27000+49152`.
- Registrert dissipasjonskonto: `25891`.
- `rest_events=0` i disse rikt forsynte testverdenene. Separate knapphetskontroller er nødvendige og ble gjennomført i unit-test; 0 hvilehendelser her er **ikke** bevis for livskraft under alle miljøforhold.

Macens første kombinerte kommando opprettet genesis, men gjennomførte ikke det ønskede videreføringsløpet; resultatet ble inspisert og manglende steg ble kjørt i en **egen separat kommando**. Ingen utfall er telt som PASS før `cycles=1024` ble faktisk verifisert. Etter ny kjøring ble SHA og energiregnskap identiske med Greg.

**Negativ kontroll mot framtidsjuks:** Ikke bruk dette identiske, deterministiske resultatet som bevis for at `G3` er den eneste fysisk mulige loven. Det viser reproduserbarhet av en valgt lov og dens ressursbokføring. Det velger ikke loven ved uavhengige fysiske observasjoner.

## 9. Korrigert transaksjonsgrense

I kodegjennomgangen ble det funnet at `World::apply(G3)` tidligere kunne forandre `policy_version` og ressursfeltene **før** retur av `Err` ved en ulovlig ny genesis. Dette er rettet ved å flytte all G/G2/G3-mutering etter full validering av id og at ingen tidligere genesis er på plass. En ny uavhengig negativ kontroll verifiserer at to former for avvist genesis lar Core uendret. Etter siste retting: **28/28 Rust-tester på Greg og Mac**.

**Neste harde grense:** Verifiserte snapshots og virkelig strømtapsikker journal; per-node tillitsdomener; attestert sensorproveniens; og, viktigst, fysisk måling som kan skille mellom faktisk genererte konkurrerende dynamiske lover. Dokumentér videre resultater i separat forskningslogg uten å skrive om G1/G2/G3-journaler.

## 10. Nye, avgrensede G3-verdener i faktisk drift på begge maskiner

Etter at 512-stegs G3-kopiene var sjekket, ble **eksisterende G3-journaler** reåpnet (IKKE reinitialisert) og nye `run HOME 360 30000`-prosesser startet:
- Greg, fysisk maskin, PID `94060`. Første nye hendelse: `tick=513,event=514`, head `953fe54986df93fe2b77dc4c87b25725eaa3f020a81b3d3c2af657d063e212a2`.
- MacBook Air, fysisk maskin, PID `23111`. Første nye hendelse: `tick=513,event=514`, head `90473be04c16570a896d47cfd92b4f6de271fee5473435620ff8b40af4868cbf`.

**Omfang:** 360 lokale nye hendelsessteg med 30 sekunders venting mellom dem per enhet, uten nye LAN-lyttere, uten eksterne API-kall i kjerneløkken, uten automatisk systemstart og uten endring av gammel RustWorld/525 Core. Prosessene kan stoppe ved maskinsøvn eller krasj, men append-only-journalene skal fortsatt kunne gjenåpnes. Den ferdige `run`-prosessen er ikke det samme som at hele den historiske organiseringen «dør». Ingen påstand om garantert uavbrutt framtidig kjøring.

Greg og Mac bruker egne historiske identiteter og hver sin G3-kjede, selv om lovversjonen er lik. Dette er **avgrenset drift**, ikke autonom generell KI eller uavhengig eksistensiell sikkerhet.
