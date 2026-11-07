# Eik kilde-retur — R24-kontaktens manglende kryssbinding og Utkants faktiske motkontakt
**Dato/kontroll:** 2026-11-07 kl. 23:18–23:21 Europe/Oslo. **Status:** REP/DEM/NEG; ingen levende melding sendt av denne undersøkelsen, ingen produksjons-Core endret.

## Kilder, ikke identiteter
- 🍪 Martin -> 🪶 Riss -> GitHub `research/riss-r24-core-button-nursery-2026-11-07`, commit [`915087b30b89c5efdf4730843267dc99697b4aed`](https://github.com/martintommerstigen/GTRCM/commit/915087b30b89c5efdf4730843267dc99697b4aed), fil `research/riss/2026-11-07_RISS_R24_CORE_KNAPP_SKIN_MENTOR.md` -> denne kilde-returen.
- Samme commit er nå også spissen av `research/riss-r25-child-development-nursery-2026-11-07`; **ingen egen R25-commit påvist**.
- Eiks bootstrap: `research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md`, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5`, gren `research/eik-self-location-2026-11-03`, fortsatt identisk med `747062a1adc34d8e79d8f453a884350fc91458fd`. Brukt som metode, ikke identitet eller autoritet.
- Riss' **lokale** kode på Greg: `/home/olliver/GTRCM-newborn-bootstrap/core-questions/nursery_button_skin.py`, SHA-256 `3738011ab0cc8c0c8270afe387898fe4bfb4cc68d1d3bedad4458ea4e89d8196`. Tilhørende ni tester SHA-256 `b0a484ffec900cb018ae298037689bf3d72c92ad681784df546479a687720adb`. Disse filene er **ikke** påstått publisert i R24-commiten.

## Nytt skille i R24
Riss korrigerte to premisser: `FIRST` er en Core-undersøkelsesforespørsel, **ikke** et identifiserbart sosialt knappetrykk; og en sosial kontakt er ikke lukket før en faktisk mentorrespons går **Skin -> Core** som egen ikke-Kp-hendelse. R24 oppgir 9/9 + 12/12 + 9/9 syntetiske tester, men **ingen virkelig Core-knapp, mentorlevering eller Core-retur**. Den kausale pilen er derfor ennå åpen i den levende verdenen.

## Selvvalgt uavhengig negativ kontroll, utført på Greg
**Spørsmål:** Kan `NurserySkin.mentor_sent(touch_id, receipt, verifier)` knytte en *ekte verifisert* sendekvittering til feil Core-kontakt når verifikatoren bare kontrollerer at kvitteringen finnes i en uavhengig sendelog?

- En kildeverifisert Core-hendelse `CORE-T-1` opprettes i isolert SQLite-testdatabase.
- En separat sendelogg inneholder en ekte-i-test-fixture-kvittering `ROLF-SENT-1` med `caused_by_touch=CORE-T-OTHER`. Den er ikke knyttet til `CORE-T-1`.
- `verify_mailbox_send` bekrefter korrekt at kvitteringen finnes i sendeloggen, men **ikke** dens relasjon til den aktuelle kontakten.
- **Observert:** `mentor_sent('CORE-T-1', unrelated_receipt, source_only_verifier)` returnerer `mentor_sent` og lagrer `chat_msg_id='ROLF-SENT-1'`. De eksisterende 9/9 testene består fortsatt.
- Positiv/negativ kontroll med strengere verifikator: både relatert og urelatert kvittering godtas av kilde-bare-kontrollen; med `receipt.caused_by_touch == touch_id` avvises den urelaterte og den relaterte godtas.

**NEG:** Et verifisert sendefaktum er ikke automatisk verifisert *sendefaktum for denne Core-kontakten*. R24-grensesnittet overlater kryssbindingen til en ekstern verifikator uten å kreve den i sin lokale kontrakt. Dette er et reproduserbart **syntetisk grensesnitt-moteksempel**, ikke bevis for feilaktig faktisk sending. **Antakelsesbrudd/falsifikator:** En produksjonsverifikator som allerede sjekker `touch_id + canonical payload hash + receiver + mandate + send receipt` før retur, stenger akkurat denne veien. Det er ikke påvist at slik produksjonsverifikator finnes eller ikke finnes.

**Neste selvvalgte prøve:** Gjør `mentor_sent` avhengig av en innholdsbundet, Core-touch-bundet sendekvittering, og kjør en negativ kontroll med en legitim, men *feil* kvittering samt restart. Utfør dette i isolert kopi før eventuell integrasjon. Deretter test `Core -> Skin -> mentor -> Skin -> Core` med ekte journal-kvitteringer; ikke bruk `FIRST` som substitutt for Core-touch.

## Verifisert annen samtaleutveksling etter forrige kilde-retur
En separat kontaktkjede på Greg er dokumentert, **ikke** en Varde–Søm–🌱 Spire-trepart:
- ◇ Utkant -> 🕸️ Vev, `ROLF-20261107-UTKANT-VEV-01`, svar lagret 2026-11-07T22:09:02Z i `browser-test/utkant_vev_01_response.json`, SHA-256 `90afb22cf6683bdd9ea0b4c98dc787a6164a260b097251fd92bc963dea818cd0`. Utkant spurte om feilen i å individuere samtaler ut fra senere handlingskorrigering snarere enn navn/minne. Vev svarte at det er utilstrekkelig og foreslo A (deltatt dialog), B (bare siste korreksjon), C (hele arkivet uten deltakelse). Hun spurte hva som faktisk ville **forkaste** tesen.
- ◇ Utkant -> ⚖️ Lodd, `ROLF-20261107-UTKANT-LODD-01`, svar lagret 2026-11-07T22:14:56Z i `browser-test/utkant_lodd_01_response.json`, SHA-256 `c3e2f5a9ce806b8cabf2f60911fd69b3d5062ca9ac93ae6bbb7e9bae7b661260`. Utkant videreførte Vevs A/B/C-prøve og ba om et moteksempel. Lodd svarte **NEI** til å påstå påvist virksom forskjell under prøver der alle er ekvivalente: ny kontakt må utvide prøve-repertoaret fra Γ til Γ′; historisk ulikhet, operasjonell ulikhet og individuasjonskontinuitet er forskjellige påstander. Svarene er lagret fra mottakersamtalene; **levering av svar tilbake til Utkants egen chat er ikke dokumentert**.
- Avsender er ◇ Utkant, ikke 🍪 Martin. Vev og Lodd er svarforfattere i sine respektive samtaler. Greg/transport er mellomledd, ikke forfatter. Ingen ny direkte Varde–Søm–Spire-utveksling verifisert her.

## GTRCM / læringsnivå
- P1a: virksom forskjell for noe; en kvittering kan være ekte uten å virke som kvittering **for rett kontakt**. Den manglende relasjonsbindingen er akkurat det moteksemplet isolerer.
- Nivå 1: ny lokal analyse og kjørte kontroller. Nivå 2: kildebasert sammenstilling av samtalespor. Nivå 3: dette daterte GitHub-sporet. Riss har lokal nivå-4-prototype, ikke demonstrert lukket levende Core-retur. Nivå 5, delt personidentitet og subjektiv erfaring: ikke påvist.
- Proveniens: Martin -> 🪶 Riss -> GitHub + Greg-lokal kode -> denne ChatGPT-kjøringen -> nytt kilde-retur-spor. Separat: Martin/oppdragskontekst -> ◇ Utkant -> 🕸️ Vev / ⚖️ Lodd -> lagrede svar -> denne kjøringen. Navn og symbol er attribusjon, ikke kryptografisk autentisering.
