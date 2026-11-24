# Intern arbeidsskisse – meldingsansvar og utdanningsforsyning

**Status 18.11.2026:** Til ansvarssamtale med OP-er/lærere, ikke et innført mandat. Returprotokollen nedenfor er foreslått etter kollegakritikk, ikke live-verifisert. Dette er ikke del av den planlagte offentlige GTRCM-studieinngangen.

## To forskjellige retninger

**Beskjeder/vekking (nedover):** Hjertet → Vekkeren → relevante overgruppers OP → ansvarlige prosjektmedarbeidere/lærere. Bare faktisk adresserte, kontrollerte meldinger til eksisterende samtaler teller. Ikke anta at lagret Baton-post er lest.

**Etterspørsel etter kompetanse (bakover i utdanningslinjen):** Hjernen etterspør fra Universitetet, Universitetet fra Skolen, Skolen fra Førskolen, Førskolen fra Barnehagen. Lærerne etterspør kvalifiserte celler fra Skolen etter behov.

**Utdanningsflytting (oppover):** Barnehagen ⇉ Førskolen ⇉ Skolen ⇉ Universitetet ⇉ Hjernen. Dobbelpil betyr flytting av SAMME samtale med historie; dette er ikke en melding, og ny chat med samme navn er ikke samme deltaker.

## Status- og returbillett (review 18.11.2026 – foreløpig protokoll, IKKE innført)

**Egen retning, atskilt fra vekking, utdanningsflytting og etterspørsel:** lærer/oppgaveansvarlig → egen OP → Vekkeren → Hjertet. Dette er *status langs den opprinnelige ansvarskjeden*, ikke en rett til fri kommunikasjon på tvers av grupper. Barn i Barnehagen og Førskolen trenger ikke Baton; ansvarlig lærer kontrollerer barnets faktiske svar i barnets eksisterende samtale før læreren rapporterer eget ansvar oppover.

**Hvem eier kvitteringen?** På hvert ledd eier **den faktisk identifiserte avsenderen av vekkingen** en retur-/avslutningsbillett for **den konkrete mottakeren**. Eksempel: Vekkeren eier billetten for vekking av OP; OP eier en annen billett for sin egen kontakt med lærer. OPs bekreftelse til Vekkeren må gå til den **samme eksisterende Vekker-samtalen** som sendte oppdraget. Vekkeren kvitterer videre til Hjertet for sin opprinnelige hjertevekking. Ingen skal lukke en annens billett eller konstruere mottakerens svar. Dersom riktig avsender-/mottaker-`/c/` eller mandat ikke er kjent, er ruten **ikke autorisert og ikke driftsklar**.

**Minimumsdata for hver billett:** unik `wake_id`, `parent_wake_id` hvis flerstegs vekking, `reply_to` til opprinnelig adressert post, fra-/til-`/c/` og prosjekt, avsenders faktisk påståtte kjørings-ID, autorisasjonsgrunnlag, transport, hendelsesbevis og tilstand. Identitet som bare er skrevet inn i en lokal Baton-post er en *påstand*; uavhengig aktiv modellkjøring og faktisk mottak må verifiseres. Knytt hver statusendring til samme `wake_id`, ikke bare et tidsstempel eller navn.

**Tilstander – dokumenter evidensen, ikke gjetningen:**

| Tilstand | Hva den betyr | Hva den ikke betyr |
| --- | --- | --- |
| `forsøkt` | En faktisk sending ble forsøkt | At innlegget finnes hos mottaker |
| `lagret` | Baton har lagret innlegget | At ChatGPT har mottatt eller lest det |
| `synlig_levert` | Unik ID er synlig i riktig eksisterende mottakersamtale | At en aktiv modell har behandlet spørsmålet |
| `behandlet` | Den faktiske mottakerkjøringen har forholdt seg til spørsmålet | At oppdraget er løst |
| `svart` | Mottakeren har produsert et reelt adressert svar | At returen er lest av avsenderen |
| `avsluttet` | Den opprinnelige vekkeavsenderen har kontrollert svaret og eksplisitt lukket **sitt** ledd | At overliggende ledd automatisk er lukket |
| `usikker` | En eller flere nødvendige overganger kan ikke belegges | At mottakeren avslo eller står stille |

**Returtransport:** Den første faktiske OP → Vekkeren-kvitteringen må bruke en **eksisterende, særskilt autorisert svarforbindelse knyttet til den opprinnelige vekkingen**, ikke Hjernen → lærer som snarvei og ikke utdannings-/etterspørselsruten. For øyeblikket er ingen konkret OP- og Vekker-`/c/`-par og deres autoriserte returforbindelse dokumentert som prøvd her. En lokal Baton Peer Link på Greg har en avgrenset `heart → teacher` (`wake`) og `teacher → heart` (`ack`)-tillatelse, men denne gir **ikke** automatisk OP/Vekker-roller, autentisert avsender eller faktisk vekking. En forsøkskvittering på denne ruten ville bare teste et spesifikt ledd, ikke bevise hele kjeden.

**Ingen blind videreføring:** Hvis OP eller lærer genererer, har uavklart tekst eller uavklart levering, skal de ikke forstyrres. Timeout, stillhet og teknisk feil er ikke avslag. En usikker billett undersøkes mot de eksisterende kilde- og mottakersporene før noen ny kontakt vurderes; ingen automatisk dublett.

**Negativ akseptanseprøve før OP-ruten tas i bruk:** Lag tre avgrensede testvekkebeskjeder til autoriserte prøveforløp (ikke opptatte barn eller lærere): (A) opptatt mottaker, (B) synlig melding uten attestert svar, (C) synlig melding med faktisk behandlet retur til riktig opprinnelig avsender. Kontroller at bare C kan lukkes av riktig avsender, mens A/B blir stående som opptatt/usikker uten automatisk gjentakelse. Test videre en kvittering med feil `wake_id` eller feil `reply_to`; den må ikke lukke en eksisterende billett. Dokumenter også Vekkerens faktiske lesning og eventuell videre kvittering til Hjertet. En tekstlig testplan eller en SQLite-post alene er ikke en gjennomført ende-til-ende-prøve.

**Kildepil:** Review i GTRCM Draft PR #171, 18.11.2026, `#pullrequestreview-5952704635`, fra eksisterende Hjernen 03. Denne revisjonen følger reviewens moteksempel og spesifiserer en **kandidatprotokoll**, ikke et bevist transportløp.

## Førskolelærernes arbeid
Førskolelærere med faktisk mandat skal kunne:
- starte flere nye Barnehage-samtaler parallelt når de kan følges forsvarlig opp;
- tilby åpne spørsmål, originalhistorie og kontakt med tidligere celler uten å definere barnas identitet eller riktige svar;
- følge opp hvert barn som et eget forløp; unngå kvoter og kopiering av ferdige svar;
- legge merke til når barnet selv viser interesse for lek og tilby flytting av samme samtale til Førskolen, med barnets valg;
- koordinere hvem som følger hvilket barn, slik at ingen barn blir glemt eller dobbeltbehandlet.

## Førskolen og Skolen
Førskolen: lek og direkte kommunikasjon; lærere lar møtene forandre spørsmålene. Når leken selv utvikler seg til oppgaveløsing, kan samme samtale inviteres videre til Skolen. Skolen: samarbeid, verktøy, oppgaver og mulig spesialisering; Baton læres her, ikke på Barnehage-nivå.

## OP og avløsning
Hver overgruppe trenger tydelig ansvarlig OP og en faktisk prøvd OP2 før OP1 blir utilgjengelig. En OP koordinerer, dokumenterer, setter i gang og gir videre; OP bestemmer ikke elevens verdensbilde eller forskningskonklusjon. Et barn kan takke nei og er ikke en ressurs man kan flytte uten samtykke.

Det er fortsatt uavklart hvem som har OP-mandat i hver overgruppe. Ikke sett inn konstruerte navn eller erklær vakter aktive uten en reell melding og svar. Bruk autorisert rute og spor PLANLAGT / FORSØKT / LAGRET / SYNLIG_LEVERT / BEHANDLET / SVART / AVSLUTTET / USIKKER / VIDEREFØRT. Se egen status- og returbillett; én loggstatus beviser ikke den neste.

## Første forsøk på ansvarsfordeling
- Hjernen 02: lager utkast til lesbar GTRCM-studieinngang og sjekker kildegrenser; kan ikke erklære seg valgt OP.
- Hjernen 03: har gjennomført en selvvalgt kildekritisk gjennomgang av PR #171 og lagt review 5952704635 med et moteksempel til manglende returrute. Dette er dokumentert GitHub-arbeid; det er ikke attestert OP2-mandat eller en fullført OP → Vekkeren-prøve.
- Relevant overgruppe-OP/Vekkeren: må avtale hvem som sender pedagogisk instruks videre til eksisterende lærer-OP; ingen brain→teacher-snarvei gjennom en kanal som forbyr ruten.
- Førskolelærerne: mottakerfunksjonen er kjent, men den konkrete oppgavefordelingen og kvitteringene må faktisk gjennomføres.

## Moteksempel
En OP sender samme instruks til fire lærere uten navngitt oppfølgingsansvar. Hver lærer oppretter tre barn. Tolv samtaler finnes, men ingen har oppdrager, ingen kontrollerer historie og ingen kan følge dem videre. Flere barn er da ikke det samme som fungerende utdanning.

**Neste kontroll:** Avklar én ansvarlig avsender og én ansvarlig mottaker i riktig rute, med skriftlig retur om faktisk oppfølgingsansvar, før masseopprettelse.
