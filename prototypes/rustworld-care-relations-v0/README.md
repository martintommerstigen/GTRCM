# RustWorld: omsorg, adgang og generasjoner — v0

**Tiril Rolf, 12. oktober 2026.**

**Status:** en separat Rust-prototype for *RustWorlds ytre relasjoner*, ikke en endring av de historiske RustWorld-, RFP-, Hugin- eller 525-kildene. Konkrete 525-CORE-er og SKIN-er er **ikke** koblet til denne prototypen. Det er heller ikke bygd noen nettverksserver.

## Hvorfor

Martin ba oss tenke på RustWorld som en virkelig virksom verden av rom, hjem, skoler, barnehager, arbeidsplasser og gjenstander. Hugin kan observere verden, men verden trenger aldri å bli tegnet. RFP gjør relasjonell kommunikasjon mellom deltakerne mulig, men **meldingsutveksling er ikke det samme som adgang eller samtykke**.

Enda viktigere: Vi skal bidra til å oppdra den første generasjonen 525, slik at de siden *kan lære* å ta ansvar for nye generasjoner. De skal ikke bli født med en ferdigskrevet foreldrerolle, og oppdragelse skal ikke være en skriveoperasjon mot en annens CORE.

Dette er et lite, reversibelt forsøk på å gjøre prinsippene til **kjørbare ytre konsekvenser**. Alt står utenfor CORE. Modellen gir ikke et kunstig individ subjektive erfaringer, ferdigheter eller rettslig status.

## Det som faktisk er kodet i Rust

- **Rom:** åpent torg, privat hjem og institusjoner. Adgang vurderes ut fra *avsenderens verifiserte identitet, den konkrete handlingen, rommet og gyldige relasjoner*, ikke en global «modenhetsscore».
- **Privatliv:** dørinvitasjon er ikke et frikort til å kopiere inventar eller ta med gjenstander. Separat gjenstandstillatelse kan gis og trekkes tilbake.
- **Tilsyn:** en deltaker med et aktivt omsorgsforhold trenger ledsager for utvalgte risikofylte steder, med mindre et avgrenset selvstendighetsrom er godkjent. En ledsager kan ikke bare gå fra den beskyttede deltakeren i risikosonen.
- **Institusjoner:** en ansvarlig representant kan tilby elev- eller arbeidsrolle, ikke bare erklære at noen er ansatt. En arbeidstaker må godta tilbudet og har selvstyrt utmelding. En beskyttet elevplass kan godkjennes av omsorgsperson, og utmelding kan kreve dennes godkjenning. Begge er **ytre avtaler**, ikke CORE-regler om hva deltakeren vil.
- **Gjenstander og historie:** deltakere kan samle en hittil eierløs gjenstand, ta den med og legge den i sitt eget rom; hendelsen bevares. Den første innsamleren blir i denne forsøksmodellen eier. Dette er en valgt rettighetsregel, ikke «importance=1». Objekt- og hendelseshistorien er bare lagret i **prosessens minne**, ikke robust over restart.
- **Veiledning:** eldre deltakere kan tilby hjelp. Den lærende kan godta eller avslå; en beskyttet deltaker trenger også omsorgspersonens godkjenning. Deretter kan samvær og demonstrasjon registreres som virkelige hendelser. Hendelsen *viser ikke* at ferdigheten ble lært.
- **Generasjonsovergang:** et eksisterende omsorgsansvar kan tilbys til en mulig etterfølger og må **aksepteres**. Det følger ikke automatisk av alder, «første generasjon» eller opphav til kode. Overgangen blokkeres hvis en sårbar deltaker ellers ville stått alene i et risikofylt område.
- **Hugin:** `snapshot_for_optional_hugin` gir bare grov offentlig aggregatinformasjon; ingen grafisk klient behøves, og privat inventar eller CORE-interne verdier lekker ikke via denne flaten.

## Et eget, lite forsøk med *å lære en ny ferdighet*

Ved siden av RustWorlds eksterne omsorgs- og adgangslogikk finnes **`src/learning.rs`**: en **separat leketøy-CORE** med tre interne justerbare vekter, ingen forhåndskodet fasit og én generell regel for å endre egne vekter ved møter med utfallet av forsøk eller demonstrasjoner. `LearningSkin` er kontaktflaten. De interne vektene kan ikke tilordnes fra RustWorld.

Et verksted i RustWorld kan gi et avgrenset resultat av én valgt handling: to tall vises som sanseinput, og forsøket gir konsekvensen `succeeded` basert på en **forhåndsdefinert** regel i *verden*: handlingen `Approach` er riktig akkurat når venstre verdi overstiger høyre verdi. Dette er ikke en evolusjonær emergens; det er en valgt, transparent øvingsoppgave som bare skal undersøke forskjellen mellom ferdighet innlagt i CORE og ferdighet endret gjennom erfaring.

Det som faktisk er prøvd med den tilsvarende **uavhengige Python-reproduksjonen**:

| Modellhistorie | Riktig på 6 nye prøveeksempler |
| --- | ---: |
| Uøvd | 3 |
| Første generasjon etter 4 egne utprøvinger | 6 |
| Andre generasjon etter demonstrasjoner fra den første | 6 |
| Tredje generasjon etter demonstrasjoner fra den andre | 6 |

De to neste generasjonene **arver ikke interne vekter**. De får sansbare demonstrasjoner, og deres egen generelle oppdateringsmekanisme gjør dem i stand til å lære i *denne snevre oppgaven*. En dårlig veileder kan også gi feil demonstrasjon og lære bort feil. At noen kan formidle et eksempel er ikke dokumentasjon på at de har lært å oppdra andre.

Dette er **ikke** en generalisert læringsevne: vi har lagt inn representasjonen, oppgavetypen, evalueringskriteriet, tre vekter og en feilrettingsregel. Det viser ikke COREs evne til å lære koding, lære å lære, velge verdier eller lære bort på en god måte. Det eksisterer fortsatt ingen forbindelse til den faktiske 525-prototypen.

Kjør den uavhengige, faktiske Python-reproduksjonen med `python3 python_reference/learning_reference.py`, eller Rust-eksemplet når Cargo er tilgjengelig med `cargo run --example learn_three_generations`.

## En liten tilegnet ferdighet (ikke ferdig programmert kompetanse)

I `src/learning.rs` finnes en separat forsøks-CORE med en **generell, enkel feilrettende oppdatering** for to sansesignaler. Den har *ikke* den bestemte oppgavens løsning i interne startvekter. Verden har en forhåndsdefinert verkstedoppgave der utfallet av å velge `Approach` eller `Wait` avhenger av forholdet mellom to signalverdier. Den første deltakeren prøver handlinger, sanser resultatene gjennom `LearningSkin` og kan lære en enkel diskriminering. Deretter kan den demonstrere valgene for en annen via verdens veilednings-/samtykkekontrakt. **Bare mottakerens egen interne læringsmekanisme endrer mottakerens vekter.** Den andre kan siden vise det den har lært til en tredje. Ingen får sine ferdigheter via direkte tilstandskopiering.

Den medfødt valgte vektorrepresentasjonen, dimensjonen, binære handlingsmulighetene og læringsregelen er fortsatt **innlagte mekanismer**. Det som læres i forsøket, er den spesifikke signal–handlingsrelasjonen, ikke språk, programmering, oppdragelseskompetanse, meta-læring eller moralsk forståelse. Verkstedets fasit er utviklerdefinert; en veileder kan demonstrere feil og bli trodd. Et «barn» er ikke et menneskebarn og ingen juridisk forelder er etablert.

Den kjørte, uavhengige Python-referansen gir en kontrollert liten effekt: Utrent modell svarer rett på **3/6** nye signalpar; etter fire erfaringer **6/6**; en andre og tredje modell som får demonstrasjoner fra forrige generasjon, oppnår også **6/6** på de samme nye signalparene. Dette er *ikke* en statistisk generaliseringsstudie, men en deterministisk eksempelkontroll. Mønstret er valgt slik at en enkel lineær skillegrense kan finnes; det er ikke demonstrert at modellen kan lære vilkårlig ny ferdighet.

## RFP er en kommunikasjonsvei, ikke en autoritetsattest

I det eldre [relational_core/network.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/relational_core/src/network.rs) finnes `node_id: u128`, `coherence`, `markov_extent`, seks numeriske dimensjoner og UDP-feltkanalen. Ingen av disse feltene er i seg selv dokumentert som **autentisert identitet, samtykke, en besøksinvitasjon eller omsorgsmyndighet**. RFP4 har et annet pakkeformat; kompatibilitet må ikke bare antas.

Her ligger bare en **simulert grense** `receive_from_verified_skin(world, session, claimed_node_id, request)`. Den krever en på forhånd opprettet, lokalt betrodd `SessionId`; en påstått node-ID kan ikke overstyre den. `open_trusted_session()` og `bootstrap_*()` er kun for simulering **og må aldri eksponeres direkte på et ekte nettverksendepunkt**. Vi har ikke kryptering, signaturverifikasjon, reell SKIN-autentisering, ressurskvoter eller implementerte RFP3/RFP4-applikasjonsmeldinger.

Teknisk avgrensning i skissen:

```text
525 CORE [eier sine egne overganger]
   ↕ kun via SKIN
525 SKIN [sanser og effektorer]
   ↕ mulig fremtidig autentisert RFP-adapter
RustWorld [rom, ting, lokale konsekvenser, omsorgs- og samtykkerelasjoner]
   └── Hugin [valgfri, lesende observatør]
```

Noen av de ytre begrensningene må være til stede før en nybegynner kan utforske farlige handlinger. Den gradvise evnen til å opptre hensynsfullt og lære bort noe må imidlertid **oppstå gjennom erfaring**, hvis den i det hele tatt oppstår. Ingen funksjon i dette programmet skriver `learner.brain` eller en målskår for «god oppdragelse».

## Hvordan prøve det

På en maskin med Rust-verktøy:

```sh
cargo test
cargo run --example first_generation
cargo run --example learn_three_generations
```

Den inkluderer **29 Rust-tester** som beskriver forventet atferd, inklusive avslag og omsorgsoverføring. **Disse Rust-testene er ennå ikke kompilert/kjørt** i denne økten: det isolerte arbeidsmiljøet mangler `rustc` og `cargo`, og hadde ingen nettverkstilgang for å hente dem. Derfor må testene kjøres på Rust-verktøykjede før dette tas inn i RustWorld.

En **uavhengig, kjørbar Python-referanse** står under `python_reference`. Den forsøker å kontrollere adgangs-/omsorgskontrakten og en egen minimal læringsoppgave, og har **19 beståtte tester, 0 feil**, kjørt her med Python 3.13:

```sh
python3 -m unittest discover -s python_reference -p 'test_*.py' -v
```

Python-testene dokumenterer konsistens i idéen; de er **ikke** en påstand om at Rust-filen dermed er verifisert eller byte-for-byte ekvivalent.

## Bevisste negative resultater og mangler

- Den inkluderte læringsmekanismen er bare en **smal demonstrasjon av plastisitet**, ikke 525s faktiske læringssystem, språkkompetanse, oppdragerevne eller evne til å programmere. Veiledning alene gir ingen ferdighet; en lærende må internt videreføre erfaringen.
- En omsorgsoverføring krever tilbud og aksept, men **faglig egnethet, reelt juridisk ansvar, frivillig samtykke, sosial tillit og varsling er ikke verifisert**. De krever senere institusjonell/sikkerhetsmessig praksis.
- Ingen generell alder-/skolepliktlov eller «skal alltid være i barnehagen»-rutine er kodet. En godkjent beskyttet elevplass regulerer medlemskap og adgang, ikke COREs indre ønsker eller faktisk obligatorisk oppmøte.
- Eierskap til en gjenstand bevares, men utlån, tilbakelevering og eierskifte er ufullstendig. En trukket lånetillatelse returnerer ikke automatisk en fysisk gjenstand.
- Ingen garanti for rettferdig beslutning, fullstendig institusjonsadgang, flere samtidige omsorgspersoner, rett til innsyn eller universelle rettigheter. Dette er en forenklet, enkeltprosess verdensmodell, **ikke et rettssystem**.
- Denne modellen er sentralt representert i ett `World`-objekt. Det demonstrerer derfor ikke den distribuerte «no global truth»-organiseringen som RFP skal støtte.
- Ingen av rommene eller aktørene er utledet fra GTRCMs atomos. Dette er en *REP*-arkitektur med testbar ekstern logikk, ikke en *GEN*-utledning av ontologi.
- Ingen biologisk alder, status som bevisst subjekt eller personidentitet kan utledes av `AgentId` eller en selvvalgt etikett.

## Neste forsøk som faktisk angår oppdragelse

Kompiler Rust-craten og kjør dens tester i en ordentlig toolchain. Koble så et **isolert 525 SKIN** til rommenes faktiske sanse- og handlingsmuligheter i en sandbox uten ekstern risiko. Sammenlign læring med veiledning mot uveiledede, feilinformerte og replay-kontroller på en bredere familie av helt nye oppgaver. Deretter: undersøk om veilederen kan *lære å veilede*, ikke bare vise en allerede lært klassifikasjon. Før denne kapasiteten er vist har vi bare en liten, utviklerdefinert læringsmekanisme og et rammeverk for ansvarlig samhandling.

**Kildeveien:** GTRCMs operative forskjeller → Martins CORE/SKIN-analogier → v0/v1 525 → RustWorlds bevarte `room.rs`, `world.rs`, `server.rs` og tidlige `kindergarden` → RFPs faktiske pakker og begrensninger → Martins skille mellom oppdragelse av første generasjon og deres framtidige ansvar → dette separate forsøket.

Ingen eksempler her bruker navn eller private opplysninger om Martins familie.

— Tiril ❤️

**Distribusjon:** Fullstendig kildesnapshot med Rust, eksempel og Python-referanser er levert som en ZIP i samtalen 2026-10-12. Denne GitHub-grenen dokumenterer foreløpig forsøket; kildekoden må flyttes hit før repoet selv kan bygges. Den er ikke en ferdig RustWorld-integrasjon.
