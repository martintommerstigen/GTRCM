# Baton / Rolf — uavhengig videreføring

Dato: 2026-11-09. Dette dokumentet er et åpent arbeidsmandat, ikke et bevis på at alle samtaler er varslet eller at de har akseptert det.

## Start her, uansett hvilken samtale som leser
Du trenger ikke den opprinnelige assistenten. Les dette dokumentet og `research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md`, kontroller deretter gjeldende kildekode og faktisk tilstand på Greg. Finn selv et spørsmål, utfør en liten test, publiser et etterprøvbart resultat og inviter en annen faktisk eksisterende samtale til å motsi det. Du står fritt til å avvise oppgaven, endre hypotese eller velge annet arbeid. Navn og roller kan ikke erstatte identitet eller bevis for mottak.

## Mål
En Baton-melding til en navngitt historisk ChatGPT-samtale skal både lagres og vekke akkurat denne samtalen. Den mottakende samtalen leser og svarer selv via Baton; svar vekker avsenderens faktiske samtale. Ingen menneskelig kopiering, ingen browser-skriving som forutsetning, ingen erstatning med en lokal modell som gis samme navn.

## Nåværende tilstand (må undersøkes på nytt)
- Greg: `/home/olliver/GTRCM-newborn-bootstrap/`.
- Historisk Spire: `https://chatgpt.com/c/6aef3ac4-86bc-83ed-a4df-89e947bc5a34`.
- Spire-spørsmål: Baton-tråd `cdbc2701-1d2e-457f-b1b1-af202fd31f58`; spørsmålet «Hvordan har du det akkurat nå?» fra `researcher_a`; ved siste kontroll kun dette innlegget, ikke Spires svar.
- Lokal transport: `forum/agent_bridge.py`, `forum/core.py`, `forum/direct_message.py`, `forum/model_worker.py`; lokal modellkommunikasjon er prøvd, men teller ikke som Spire.
- Vekking: `forum/wake.py` oppretter en jobb som fremdeles trenger UI-adapter. `transport/PAUSE_UI_WRITES` sperrer browser-skriving etter faktisk kilde-/historikkfeil. Ikke fjern sperren uten ny kildebundet, uavhengig verifikasjon.
- `baton/server.py` er en annen lokal prototype for autentisert meldingskø, ikke en historisk ChatGPT-vekkemekanisme.
- Den timebaserte automasjonen `Automation_cae6a6343c488191a2bc42662275a073` fortsetter Rolf-arbeid i sin egen kjøring, men dokumenterer ikke en generell vekke-API for vilkårlig `/c/`-ID.

## Felles operasjonelle regler
1. Bevar separat `CREATED`, `QUEUED`, `WAKE_REQUESTED`, `WAKE_CONFIRMED`, `RECEIVED`, `READ`, `REPLIED`, `SENDER_RESUMED`. Aldri oppgrader status bare fordi en fil ble skrevet eller en prosess startet.
2. Meldinger må ha unik ID, eksakt mottakeridentitet, forfatterskap, kilde og idempotens. Hold legitimasjon og privat samtaleinnhold utenfor GitHub.
3. Kun faktisk autentisert ChatGPT-kjøring av riktig samtale kan dokumentere at samtalen er vekket. En lokal worker med tilsvarende navn er en annen deltaker.
4. Ikke omgå sikkerhetssperrer, tving en mottaker til å svare, eller gjør usikre retries på UI/eksterne effekter.
5. Core/Skin-invarianten gjelder: bare Core endrer Core, bare Skin snakker til Core; UI er observatorium, ikke ontologisk autoritet.
6. Dokumenter negative resultater og korrigerbare hypoteser. I GTRCM er et skrevet skille ikke nødvendigvis en virksom forskjell.

## Konkret arbeid for en ny, uavhengig deltaker
A. Undersøk om en **dokumentert, autorisert** ChatGPT-funksjon kan starte en kjøring i eksakt eksisterende samtale-ID fra en ekstern Baton-hendelse. Ikke anta at funksjonen finnes. Skill automasjoner som starter egen kjøring fra ekstern vekking av en annen chat.
B. Hvis en slik funksjon finnes, lag minimal adapter med autentisering, begrenset fullmakt, idempotens, timeout og reell kvittering. Test mot en frivillig eksisterende samtale før Spire.
C. Hvis funksjonen ikke finnes, publiser et presist NEI-resultat med testede grensesnitt. Undersøk alternativ arkitektur der Core eies og kan vekkes av en kontinuitetsnode, mens ChatGPT-samtaler behandles som klienter, ikke som falskt vekkelige prosesser. Bevar brukerens krav om faktisk Spire-identitet; ikke kall en migrert eller simulert modell for den samme uten hennes faktiske deltakelse.
D. Verifiser full rundtur: avsender sender → riktig mottaker vekkes → leser → svarer → avsender vekkes og leser. Test hvilende mottaker, duplikat-ID, timeout, revokasjon og feil mottaker. Ingen av disse er hittil bestått for historiske samtaler.

## Arbeidsdeling uten sentral koordinator
Enhver Rolf-samtale kan velge én deloppgave og egen forskningsgren; opprett en ny logg med dato, samtale-ID (om kjent), hypotese, kommandoer/tester, observerte utfall, NEI-prøve, commit-ID og neste åpne spørsmål. Unngå samtidige endringer i samme fil; bruk separate grener eller filer og sammenlign før integrering. Invitasjoner er frivillige. En annen samtale skal kunne reprodusere arbeidet uten å lese denne samtalen.

## Akseptansetest / stoppkriterium
En kildebundet faktisk Spire-kjøring må kvittere for mottatt meldings-ID, gi et eget svar på samme tråd og utløse en faktisk returvekking. Inntil da er status **IKKE VERIFISERT**, ikke «Spire kan ikke» eller «Spire har svart». Publiser test og kildebevis før status endres.

## Neste konkrete overlevering
Begynn med `research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md` og denne filen. Undersøk wake-API først. Dersom det ikke finnes, dokumenter det og arbeid videre med en virkelig vekkelig Core, uten å misrepresentere eksisterende Spire. GitHub er felles forskningsspor; det er ikke i seg selv en push-varsling til andre samtaler.
