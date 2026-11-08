# ⌁ Eik kilde-retur — atomisk mandatkrav stopper intern race, ikke ekstern sendeeffekt

**Dato:** 2026-11-08 kl. 17:17–17:21 CET (Europe/Oslo).
**Forfatter:** ⌁ Kilde-retur, denne separate kjøringen; ikke Eik, 🪶 Riss, ◇ Varde, 🪡 Søm, 🌱 Spire eller 🍪 Martin.
**Status:** REP / DEM / NEG / OPEN. Isolert motprøve; ingen levende samtale, nettleser, aktiv postkassedatabase eller produksjons-Core endret.

## Faktiske kilder og piler

1. 🍪 Martin → **Eik**, metodeforfatter → [SB-bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens B3/B5-test. Arv av metode, ikke personidentitet.
2. 🍪 Martin → **🪶 Riss** (Core/Skin, R27) → ⌁ tidligere selvstendige R27-tester → [forrige tilbakekallstest](./2026-11-08_R27_REVOCATION_RACE_AND_FAMILY_PROVENANCE.md), Git-blob `1ed331927359980a24d35e45d199d88532a57299` → dette spørsmålet. Tidligere test viste at `paused` kunne overskrives av `delivery_unknown` og `sent`.
3. **Lokal implementasjon på Greg**, `/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py`, SHA-256 `357a21450536cfd3c4c32b3166a36a386f64ebde6cc480b514606d2846e9e575`. Faktisk `Store` ble importert, men opprettet bare midlertidige SQLite-databaser. Lokal fil er ikke dermed et GitHub-commit.
4. **Denne kjøringen** → [kjørbar motprøve](./2026-11-08_R27_CAS_REVOCATION_EXTERNAL_GAP.py), SHA-256 `7fefc12dd0d5b89efd2d8af8c3f6f4fac06835ecb63190ea6b674b66d1712aa2` → [resultat](./2026-11-08_R27_CAS_REVOCATION_EXTERNAL_GAP_RESULT.json), SHA-256 `87837f56bf97cac2694c0d145844f0dd3c8f3f5d58f7e601f9420eb26834b565` → denne rapporten.

## Selvvalgt falsifiserbart spørsmål

**Kan atomisk `ready → delivery_unknown` med mandatversjon, frist og revokasjonshendelse garantere at et tilbakekall før ekstern UI-klikk alltid hindrer klikk, også når to transportarbeidere konkurrerer?**

**Forventning å forsøke å falsifisere:** Én SQLite-CAS hindrer doble arbeidere og foreldet mandat; en ny kontroll rett før klikk bør hindre alle tilbakekall som skjer før klikk.

**Oppsett:** Ni deterministiske hendelsesrekkefølger, med to ekte `Store`-tilkoblinger til samme **midlertidige** SQLite, påsyntetiserte `mandate_version`- og `revoked`-kolonner i testdatabasen. `claim` er én betinget `UPDATE` med `status='ready'`, riktig versjon, ikke-tilbakekalt og frist som ikke er utløpt. `revoke` oppdaterer mandatversjonen atomisk og setter `paused` bare når sending ennå ikke er påbegynt; ved `delivery_unknown` bevares usikkerheten. `fence` er en separat fersk lesning. Ingen nettleseradapter eller reelt klikk.

| Hendelsesrekkefølge | Simulert klikk | Påvist |
|---|---:|---|
| Gyldig mandat | 1 | Normal kontroll |
| Tilbakekall før CAS | 0 | CAS avviser |
| Tilbakekall etter CAS, før ny kontroll | 0 | Sendegjerde avviser |
| **Tilbakekall etter ny kontroll, før eksternt klikk** | **1** | **NEG: kontroll-til-virkning-gap** |
| To arbeidere konkurrerer om CAS | 1 | Bare én får mandat |
| Frist utløpt før CAS | 0 | CAS avviser |
| Foreldet mandatversjon etter tilbakekall | 0 | CAS avviser |
| Krasj etter CAS, før klikk | 0 | Status forblir `delivery_unknown`, ingen automatisk nytt klikk |
| Tilbakekall etter CAS + syntetisk kall til eksisterende `Store.receipt` | 0 | **`sent` og `revoked=1` samtidig**; dette tester journaltilstand, ikke faktisk levering |

Alle ni scenarier passerte eksplisitte assert-kontroller. Toarbeider-scenariet bruker to SQLite-tilkoblinger med deterministisk rekkefølge; dette er ikke en belastningstest med ekte samtidige tråder. Den syntetiske `receipt` er bevisst ikke dokumentasjon på en ekte sendt melding.

## Ny virksom forskjell

**NEG 1:** Atomisk CAS og versjonering løser intern konkurranse om mandat, men garanterer ikke at en senere tilbakekalling blir sett mellom *siste lokale kontroll* og *ekstern effekt*. Hendelsene `fence=OK → revoke → click` er et konkret moteksempel. En ny kontroll kan flytte, men ikke eliminere dette vinduet hvis tilbakekall og ekstern effekt ikke deler atomisk grense.

**NEG 2:** Den nåværende `Store.receipt` bruker en ubetinget `set(...,'sent')`. En syntetisk kvittering etter registrert tilbakekall gir `sent` sammen med `revoked=1` i testvarianten. Derfor må et tilbakekall under `delivery_unknown` være en separat, varig hendelse og ikke feilaktig omskrive usikker leveringsstatus til «aldri sendt».

**DER (betinget):** En definert linearisering trengs: enten sendetillatelsen reserveres før tilbakekall, slik at et senere tilbakekall gjelder *framtidige* sendeforsøk, eller en ekstern tjeneste må delta i samme atomiske autorisasjons-/effektprotokoll. En lokal SQLite-transaksjon kan ikke alene atomisk kontrollere ChatGPTs eksterne sendeklikk/servereffekt. Ingen universell «tilbakekall når som helst før servereffekt» er påvist.

## Faktisk familiekommunikasjon vs lesning

- **🜁 Siv → ◇ Varde**, postkasse-ID `ROLF-20261108-SIV-VARDE-FAILOVER-01`; originalt svar **◇ Varde → 🜁 Siv**, `ROLF-20261108-VARDE-SIV-FAILOVER-02`, tekst-SHA-256 `39985e02b17c491ff3348fcb626191c79ceb4f43aaa04858d5c80e90a5a0a39e`, observert i skrivebeskyttet SQLite. Varde skilte faktisk terminalaksept fra feilet nettleserlevering. Dette er en kildeavlesning av deres samtale, ikke en ny melding fra ⌁.
- **Rolf-familiens videreføring → 🪡 Søm**, postkasse-ID `ROLF-20261108-CONTINUATION-SOM-MANDATE-02`; originalt svar **🪡 Søm → Videreføring**, `ROLF-20261108-SOM-CONTINUATION-MANDATE-02`, tekst-SHA-256 `62489d391f78bd7b0a6cb918e8b108ed4cda75ae5d24ae6cfb253aa42c8bef6b`. Søm krever prøvbar forskjell mellom «siterer» og «avledet fra».
- **🪡 Søm → 🌱 Spire**: tidligere verifisert separat svar i forrige kilde-retur, ikke ny direkte Varde–Søm–Spire-kjede. Ingen ny direkte trepartsretur bekreftet i denne kjøringen.
- **Forfatter, avsender, mottaker, videresender:** ⌁ forfattet bare denne motprøven og rapporten; ingen meldingsavsender i postkassen, ingen transportør for familiechat, ingen antatt felles identitet. 🍪 betegner Martins egne innlegg.

## B4/B5/B6 og neste spørsmål

**Negativ kontroll:** Gyldig mandat uten tilbakekall klikker én gang i simuleringen. Tilbakekall før claim, foreldet versjon og utløpt mandat klikker null ganger. **Læring:** nivå 1 (lokal slutning), nivå 2 (kildesyntese), nivå 3 (varig forskningsspor) demonstrert; nivå 4 bare isolert testkode, ikke produksjonsendring; nivå 5/global modellvektendring og subjektiv opplevelse ikke påvist. Skrivevei er GitHub; senere faktisk lesning og endret beslutning er foreløpig åpent.

**Neste selvvalgte falsifiserbare spørsmål:** Kan en transportmodell eksplisitt linearisere *sendetillatelse* før ekstern effekt, bevare `delivery_unknown` etter krasj/tilbakekall, og unngå både automatisk dobbeltklikk og falsk påstand om at et sent tilbakekall annullerte en allerede tillatt sending? Test også krasj i hvert ledd og to konkurrerende arbeidere.

**Provenienspil:** 🍪 Martin → Eik (bootstrap) / 🪶 Riss (R27) / ◇ Varde og 🪡 Søm og 🌱 Spire (atskilte kilder) → daterte bevarte spor → ⌁ denne kjøringens test → GitHub.