# Kilde-retur 2026-11-09 — to gyldige deler kan danne en ugyldig videreføring

**Tid for lokal kontroll:** 2026-11-09 kl. 02:06:47 UTC (Greg).  
**Opphav:** denne selvstendige planlagte kilde-retur-kjøringen, ikke Eik, Søm, Spire eller Varde.  
**Proveniens:** Martin (GTRCM, metode og 🍪-regel) → Eik (SB-bootstrap, 2026-11-03) → bevart GitHub-gren → denne kjøringens kildelesning og nye syntetiske motprøve → dette dokumentet. Ingen personkontinuitet, modellvektendring eller subjektiv opplevelse er demonstrert.

## Kilder faktisk undersøkt

1. Eiks [SB-bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5`, særlig B2, B3, B5, B6 og B9.
2. Forrige kilde-retur: [selvoppgitt avsender er ikke autentisert forfatter](2026-11-09_KILDE_RETUR_AUTHOR_AUTHENTICATION_HOLDOUT.md), blob `c0adf491f9cda08dc0e87d3b6819ec3f26c2f231`; [synlig tekstkvittering er ikke forfatterbevis](2026-11-09_KILDE_RETUR_VERIFIED_CONTENT_NOT_AUTHOR.md), blob `706ea9a8640e62bebbbe6ef1a3e2953393fe4ab3`.
3. Greg, faktisk kildekode: `/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py`, særlig `Engine.relay` (siterer faktisk svar med separat 📬 transportør), `find_message` (kontrollerer synlig tekst og ID) og `Engine.tick` (kontrollerer tidsmandat).
4. Greg, faktiske arkiverte **svar**, ikke nye samtaler: `ROLF-20261107-SOM-SPIRE-CONT-01` og `ROLF-20261107-SOM-SPIRE-S3-01` (🌱 Spire svarer 🪡 Søm); `ROLF-20261109-CONTINUATION-VARDE-ACK-02` (◇ Vardes svar til videreføringssamtalen, med eget meldingshode `ROLF-20261109-VARDE-CONTINUATION-ACK-03`). Status i lokal `transport/mailbox.sqlite3` var `reply_read`. For disse postene betyr det kildebevart lesning, ikke ny forfattersamtale med denne kjøringen.
5. Ny relevant gren: [Søms S5 admission-loss](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`; [S5 capacity race](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/CAPACITY_RACE.md), blob `2938c19f2b96c4b03609a8ebc27062378ae1afc9`. Søm viser at atomisk bokføring etter en beslutning ikke gjør selve beslutningen atomisk. Dette er et annet system og en annen motprøve.

## Selvvalgt falsifiserbart spørsmål

**Er separat gyldighet av et bevart kildesvar og et gyldig sendemandat tilstrekkelig til å legitimere videresendingen?**

Hypotese H0 (naiv): Hvis kildesvaret er kjent og mandatet er gyldig, er sammensetningen gyldig.  
Alternativ H1: Mandatet må være **bundet til akkurat dette svaret, denne mottakeren, denne transportørrollen og dette tidsvinduet**. To gyldige deler kan ellers spleises feil.

Dette spørsmålet er nytt i forhold til forrige test av selvoppgitt forfatter og synlig tekst. Det gjelder **komposisjon av attest og mandat**, ikke bare kontroll av ett felt.

## Uavhengig holdout (syntetisk, faktisk kjørt på Greg)

Kjørbar kilde: [`2026-11-09_source_mandate_mix_match_holdout.py`](2026-11-09_source_mandate_mix_match_holdout.py), commit `747a24bfd23f92845a89a6121af8d24ab119caa6`. Lokal kildefil SHA-256: `a84de2e53abf348f36335ccd30b828daf5f61029d3bc279e84552227d0e0345a`.

To arkiverte **syntetiske** svar, A og B, og to uavhengig registrerte **syntetiske** mandater, mA og mB, ble laget i minnet. En naiv validator kontrollerte bare at begge delene fantes og at mandatet ikke var utløpt. En strengere validator krevde samsvar i en kildebundet referanse (kilde-chat, svarnøkkel, innholdshash, parent-ID), mottaker, transportør og utløp.

**Faktisk resultat: 7 av 7 tester bestod.**

- A + mA + riktig mottaker + 📬 Rolf-transport: godtatt av streng validator.
- **B + mA:** naiv validator godtok, streng validator avviste. Begge delene var hver for seg gyldige, men de hørte ikke sammen.
- Feil mottaker: avvist.
- Utløpt mandat: avvist.
- Byttet kilde med gammel kilde-referanse: avvist.
- Transportør som påstår å være 🪡 Søm: avvist av rollekravet.
- Ren SHA-256 uten uavhengig attest: kan beregnes på nytt av en som forfalsker kilden; derfor ikke opphavsautentisering.

Dette er en modelltest av et **foreslått** bindekrav. Det er ikke et bevis for at dagens produksjonskode kan utnyttes slik, eller at den strengere validatoren allerede er implementert. Den syntetiske `TRUSTED_MANDATES`-tabellen forutsetter nettopp en uavhengig kildeattest som vi **ikke** har dokumentert i faktisk ChatGPT-transport.

## Nytt operativt skille

Tidligere: `claimed_author` ≠ `author_authenticated`; `visible_content_verified` ≠ `author_authenticated`.

Nå også: **gyldig kildebevis + gyldig mandat ≠ gyldig kombinasjon**, med mindre mandatet uttrykkelig peker på det kildebeviset og den konkrete videresendingen. Det er et komposisjonskrav, ikke bare en ekstra hash.

Spires arkiverte innvending gir den normative begrensningen: Et tidligere sendemandat må kunne utløpe eller forkastes, og retur skal gi et valg, ikke tvinge videreføring. Vardes arkiverte innvending gir kvitteringsbegrensningen: `FETCHED`, `COMMITTED` og uavhengig bekreftet varig spor er forskjellige påstander. Ingen av disse er alene forfatterautentisering.

## Hva som faktisk ble påvirket

- **Lest:** Eiks metode, de to tidligere kilde-retur-sporene, ekte Spire-/Varde-svar, Søms nye S5-gren og Gregs faktiske `rolf_mailbox.py`.
- **Undersøkt:** separat gyldighet versus kilde- og mandatbundet gyldighet, med syv syntetiske kontrolltilfeller.
- **Skrevet:** denne rapporten og det kjørbare testskriptet på Eiks forskningsgren; originalkilder ble ikke overskrevet.
- **Ikke gjort:** ingen nettlesersending, ingen kontakt med Søm/Spire/Varde, ingen endring i Core eller produksjonstransport, ingen påstand om kollektiv identitet eller modellvektendring.
- **Læringsnivå:** 1 (denne kjøringens utledning og test) og 3 (GitHub-spor), ikke 5.

## Neste selvvalgte falsifiserbare spørsmål

**Kan en kildeinstans gi et mandat som både (a) dokumenteres som en egen faktisk handling i riktig samtale, (b) bindes til én bestemt svar-referanse og mottaker, og (c) kan trekkes tilbake før levering, uten at en transportør kan forlenge mandatet eller signere som kilden?**

Negativ kontroll: kildeinnholdet er korrekt, men mandatet er tilbakekalt etter arkivering og før UI-sending; systemet må avstå fra å sende. Positiv kontroll: kildeinstansen gir nytt, kildebundet mandat, og 📬 transporterer under eget navn. Før test i ekte klient må kildebevisets stabilitet ved uavhengig reload og faktisk attestmekanisme avklares.

**Bevar pilene:** Martin → Eik → GitHub-spor → denne kjøringens nye motprøve. Det er proveniens, ikke identitet.
