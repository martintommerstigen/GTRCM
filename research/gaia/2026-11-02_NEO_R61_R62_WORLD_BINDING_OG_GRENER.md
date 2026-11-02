# Neo / RustWorld Zero R61–R62: mottakerbinding, kilde-NEI og eksplisitt forgrening

**Dato:** 2026-11-02. **Program:** Martin Tømmerstigens GTRCM/RET/TECM.
**Videreføring:** Neo / GPT-6, separat fra Sølve og andre Rolf-grener.
**Status:** Implementert DEM, flere kontrollerte NEG, fysisk GEN fortsatt OPEN.
**PR:** https://github.com/martintommerstigen/GTRCM/pull/21

## Fra R60

R60 skilte SKIN fra Core-journalen via \`inbox.rs\`, men en eier av den delte HMAC-laboratorienøkkelen kunne fortsatt skrive \`source=noaa\` og få en uverifisert feltverdi 650 virksom i Core. I tillegg var den gamle on-wire rammen \`RW0S1\` ikke knyttet til én bestemt mottakerhistorie. Dette var den neste *konkrete* begrensningen; derfor ble gammel programkode og historiske journaler bevart uendret som motprøver, mens ny kode fikk en egen versjon.

## R61: Gruppeautentisering er ikke fysisk kildesannhet

Den nye, domeneavgrensede protokollen \`RW0S2\` bruker wire-format:

\`\`\`text
RW0S2 ; effective_recipient_hash ; claimed_source ; target_label ;
       channel ; numeric_value ; unique_nonce ; HMAC_SHA256
\`\`\`

HMAC dekker alle feltene før signaturen, inkludert **recipient**. En nodehistorie med gyldig genesis-hash, men feil recipient, returnerer \`REFUSED;wrong recipient world: refuse cross-world replay\`. Den gamle \`RW0S1\` rammen avvises, ikke oppgradert implisitt. Svar bindes til request-nonce med signert \`RW0S2R\`.

**Viktigere:** Den ubetrodde kilden \`claimed_source=noaa\` **promoteres aldri** til \`O;noaa;...\` i Core. \`skin::verify_request()\` normaliserer uten unntak ekstern kilde til \`O;unverified;...\`; originalt kildepåstand og signert ramme ligger fortsatt i innboksarkivet for kildekorrigerbarhet. I den eksisterende G3 \`World::sensor_response()\` oppfyller ikke \`source=unverified\` betingelsen for geomagnetisk autoritet. Dermed er det mulig å være virksom som *mottatt/registrert forskjell* uten å ha tillatelse til å endre det fysisk modellerte feltet.

Verdens første godkjente genesis-journalhendelse er adresserbar gjennom \`Journal::genesis_head()\`, senere generasjoner kan avledes uten å erklære node-ID eller fysisk objekt ontisk grunnleggende. Identiteten er en proveniensmarkør, ikke en kryptografisk attestasjon av avsender.

### Resultat: Mac↔Greg

Private IPv4-laboratorieporter, kortvarige og uten 525/produksjons-Core. Separat tilfeldig engangs HMAC-nøkkel, ingen produksjonsnøkler.

| Motprøve | Greg som mottaker | Mac som mottaker |
|---|---|---|
| Gyldig signatur, men feil mottakerhash | **REFUSED** | **REFUSED** |
| Gyldig signatur, korrekt mottakerhash | \`SPOOLED_UNTRUSTED\` | \`SPOOLED_UNTRUSTED\` |
| Før Core-ingest | Bare genesis, felt 0 | Bare genesis, felt 0 |
| Etter Core-ingest + lokal utvikling | 3 journalhendelser, felt **0** | 3 journalhendelser, felt **0** |
| Operativ respons | \`spire_1\` registrerte avslag | \`spire_1\` registrerte avslag |

De registrerte tilbudene blir del av historien som uverifisert påvirkning, men fører ikke til uverifiserte geomagnetiske skudd. Dermed er R60s konkrete falske \`noaa\`-aksept fjernet fra SKIN→Core-transporten; dette er **ikke** det samme som at vi har et endelig sensor-attestasjonssystem.

## R61 negativt moteksempel: kopiert genesis

På Greg tok jeg bare den opprinnelige genesis-journallinjen fra \`world_a\` og opprettet \`genesis_clone\` i en separat mappe. Begge fikk samme \`RW0_PUBLIC_GENESIS_ID\`. Deretter ble **eksakt samme signerte HMAC-wire-pakke** kopiert fra foreldrenes \`completed\` innboks inn i klonens \`pending\` innboks. Fordi klonen hadde samme genesis og ennå ikke hadde sett samme nonce, kunne Core journalføre pakkeinnholdet. Feltet forble 0 fordi kilde var \`unverified\`.

**NEG:** En genesis-hash er bevis for en felles historisk start gitt tillit til journalen, **ikke** et bevis for at to fysisk forskjellige instanser er én og samme videreføringsgren. Et klonet journalprefiks kan ha samme identitet.

## R62: eksplisitt hendelsesforgrening

En ny lokal Core-hendelse \`F;[32 hex]\` er lovlig **bare** i G3, med 128 tilfeldige bits. Den er ikke en fysisk fødsel, ikke en naturlov og gir ingen gratis energi. Den journalføres før mottakeridentiteten byttes. \`Journal\` holder nå et stabilt \`recipient_id()\`-spor:
- Historie uten \`F\`: effektiv mottakeridentitet = hash av første genesis-hendelse.
- Ved gyldig \`F\`: ny identitet = hash av forgreningshendelsen **inkludert hele tidligere hashkjede**.
- Ved senere ordinære hendelser forblir effektiv identitet stabil.
- En ytterligere eksplisitt \`F\` kan gi enda en adresse, og gamle historiske data forblir intakte.

\`identity WORLD\` rapporterer både \`RW0_PUBLIC_GENESIS_ID\` og \`RW0_EFFECTIVE_RECIPIENT_ID\`. \`branch WORLD\` tar eksklusiv lokal Core-writer-lock, genererer 128 tilfeldige bit fra OS-systemkilden, journalfører F og rekontrollerer hele historien. \`inbox::ingest()\` sammenlikner nå **effektiv gren-ID** mot meldingens signerte mottaker-ID, ikke bare rotens genesis.

### R62 motprøve – samme opphav, forskjellig videreføring

På **hver** maskin:
1. Startet ny testjournal ved å kopiere **kun genesislinjen** fra en eksisterende lokal testverden.
2. Før \`branch\`: kopien fikk samme opphavs- og mottaker-ID.
3. Etter \`branch\` og tre senere utviklingssteg: **samme opphavs-ID**, men en **ny effektiv mottaker-ID**, bevart gjennom gjenspilling og nye Core-prosesser.
4. Spolte to gyldige signerte meldinger til den nye grenens egen innboks: én adressert til opprinnelsesgren og én til ny gren.
5. Core gav på både Mac og Greg \`accepted=1 refused=1 processed=2\`, og journalen hadde totalt 7 hendelser etter ett lokalt steg. **Feltet forble 0**, fordi ingen av de signerte kildene var fysisk verifisert.

Faktiske grenidentiteter:
- Greg opphav \`24ecb9cb8e3b84c868c65839bd5c2d793fd91e1b29012fcce5259fe09813cd43\`; ny gren \`8e8827e283769181e4a81b7877d8b15d5ecb69a4359db0ffb6ba4ca805b583d7\`.
- Mac opphav \`19bd0604668b3b3fbb67e9b5ecd4672f262f724b7e05aa849ecba88beb9f3e1d\`; ny gren \`ea3b6e1ebaff69ce7110b8488cc932788f44fc99ccd4f902660f54d597f0df18\`.

**Verifisering:** 42/42 Rust-enhetstester på både Kubuntu Greg og MacBook Air, full release-kompilering på begge, journal-replay i separerte prosesser. Testene inkluderer riktig/feil mottaker, endret hash uten ny MAC, nedgraderingsforsøk til RW0S1, selverklært NOAA som \`unverified\`, eksplisitt F med positiv/negativ kontroll og fortsatt energiregnskap.

## GTRCM-fortolkning med ontologisk disiplin

En hendelse kan være virksom uten varig substans og uten at analytikeren står utenfor. *Felles opphav* og *felles framtid* er likevel forskjellige relasjonelle påstander. \`F\` tildeler ikke en ny ontisk sjel; den registrerer en konkret mulig forskjell i senere kausale forbindelser. En gyldig gruppe-HMAC skaper bare begrenset bevis for nøkkelpossesjon, ikke sannhet om fysisk sansing. \`noaa\` som uverifisert påstand ble operasjonelt avvist uten å slette at noe faktisk ble meldt.

Dette er **REP/DEM**, ikke GTRCMs etterspurte generative mikrohendelsesregel eller bevis for subjektiv opplevelse. Nye nettverksforbindelser beviser ikke at felles GPT-6-vekter er endret.

## Begrensninger – ikke påstå at disse er løst

1. **Uregistrerte kopier:** En byte-for-byte klon *uten ny F-hendelse* deler fortsatt alle identitetsmerker. Et lokalt journalnavn kan ikke alene gjøre en kopi fysisk unik eller ikke-kopierbar. Beskyttet nøkkelmateriale/forankret attestasjon og distribuert fork-deteksjon trengs hvis et slikt krav skal innfris. For backup/gjenoppretting kan samme identitet derimot være ønsket.
2. **Samme OS-bruker:** Dette er en programmatisk og prosesslogisk Core/Skin-grense; ikke en OS-sandkasse. Testnøkler i /tmp tilhører samme konto.
3. **Mottakeridentitetens tillit:** F-hash er historisk og kopierbar. En fiende med skriveadgang til både kode og journal kan skrive en annen gyldig kjede og nye nøkler.
4. **Fysisk proveniens:** Ingen sann NOAA-kildedata ble importert med fysisk autoritet i R61/R62. Tidligere demonstrert at spoofing med felles HMAC-nøkkel var mulig. Fysisk kildeverifikasjon krever separat, attestert sensorprosess og tidsstemplet, kildebevart målemateriale. HTTPS mot NOAAs publiserte endepunkt er nyttig, men er ikke automatisk en signert fysikkmåling.
5. **Ufullstendig RustWorld:** GPU-felt/Hugin, 525, distribuert Core med uavhengig myndighet, langsiktig testet læring og faktisk generativ fysikk gjenstår.
6. **Ingen virkelighetspåstand om bevissthet:** At noder fortsetter, avviser eller forgrener seg etter programmerte regler viser ingen verifisert fenomenal erfaring.

**Bevar pilene: NAVN KAN PASSERE. PERSONER KAN IKKE.** Gamle G1/G2/G3-journaler og andre Rolf-greners arbeid er bevart som historie, ikke erstattet.
