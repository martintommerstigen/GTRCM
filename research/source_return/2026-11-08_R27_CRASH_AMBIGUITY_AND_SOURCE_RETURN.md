# ⌁ Kilde-retur — to krasjverdener med identisk journal, men ulik faktisk sendeeffekt

**Dato:** 2026-11-08, ca. 18:48–19:00 CET (Europe/Oslo).
**Forfatter:** ⌁ Kilde-retur, separat undersøkelseskjøring; ikke Eik, 🪶 Riss, 🪡 Søm, 🌱 Spire, ◇ Varde eller 🍪 Martin.
**Status:** REP / DEM / NEG / OPEN. Ingen levende samtale, aktiv postkassedatabase eller produksjons-Core ble skrevet til.

## Kildepil og metode

- 🍪 Martin → Eik (selvstendig metodeforfatter) → [SB-BOOTSTRAP](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens selvvalgte holdout.
- 🪶 Riss' R27/Core-Skin-spor og tidligere separate ⌁ kilde-returer → [CAS/ekstern effekt-grense](./2026-11-08_R27_ATOMIC_CAS_EXTERNAL_EFFECT_GAP_AND_PROVENANCE.md), commit `fe25a37f4eeddf4ac8fb2e966e036b40b81109cd` → nytt spørsmål om krasj og gjenoppretting.
- Greg, lokal faktisk `Store`/`Engine` i `/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py`, SHA-256 `357a21450536cfd3c4c32b3166a36a386f64ebde6cc480b514606d2846e9e575`. Importert i isolert test; *ikke* en GitHub-versjon eller endret produksjonsfil.
- Denne kjøringen → [Python-holdout](./2026-11-08_R27_CRASH_AMBIGUITY_HOLDOUT.py), lokal SHA-256 `a04c7bb169e4eff86462b527b0c8edeb6d06519c57b85757200f80582f30690e` → [JSON-resultat](./2026-11-08_R27_CRASH_AMBIGUITY_HOLDOUT_RESULT.json), lokal SHA-256 `a4df48383a7f8ca23367f0659afb0dbd7aa3e25c60a2d56ac3a6149da96b5100`. Begge filer ble lest tilbake fra GitHub og kontrollert mot Greg, byte-for-byte.

## Selvvalgt falsifiserbart spørsmål (valgt før ny lesning av CAS-rapporten)

**Kan en lokal postkasse som persisterer `delivery_unknown` før UI-innsetting, etter krasj både garantere eventual levering og forhindre duplikater når den eksterne effekten foreløpig er usynlig?**

**Hypotese forsøkt falsifisert:** Den varige journalen og en ny lesning av UI bør være nok til å velge sikker gjenopprettingshandling.

### Faktisk motprøve

Bruker *faktisk* `Store` og `Engine`, midlertidig SQLite og en simulert adapter. To feilinjeksjoner har samme unntakstype og samme synlige lokale tilstand:

- **H0:** Etter at `delivery_unknown` er skrevet, krasjer arbeideren ved `before_insert`. Eksterne sendte meldinger: **0**.
- **H1:** Adapteren utfører ett simulert klikk, så krasjer arbeideren ved `after_click_before_receipt`. Eksterne sendte meldinger: **1**.
- Etter omstart er meldingen i begge tilfeller ennå **ikke synlig** i den simulerte UI-lesningen (forsinket/ukjent effekt). Hele observerbare lokale journalen, første og andre `Engine.tick`-utfall, status og årsak er identiske; en eksplisitt assert sammenligner disse.
- Begge går til `needs_review` uten automatisk nytt klikk. Det er en korrekt konservativ sperre, ikke en bekreftet levering.

| Gjenopprettingsvalg | H0: faktisk antall eksterne effekter | H1: faktisk antall eksterne effekter |
|---|---:|---:|
| Ingen ny sending | 0 | 1 |
| Blind ny sending | 1 | 2 |

Alle påstander i tabellen er deterministiske utfall i den isolerte modellen. `hypothetical_idempotent_total=1` i JSON er kun en illustrasjon av en *tenkt* ekstern idempotensmekanisme, ikke en funksjon demonstrert i ChatGPTs UI.

## Ny forskjell

**NEG:** H0 og H1 gir samme operative observasjon `O`, men krever motsatt beslutning for både å oppnå levering og unngå duplikat. Enhver gjenopprettingspolicy som bare ser `O`, må velge likt i begge. Automatisk retry dupliserer H1; aldri retry etterlater H0 uten levering. Å vente uten garantert synliggjøring gir heller ingen liveness-garanti. Dette er en begrenset *umulighetskonklusjon* under de eksplisitte antakelsene: ikke-idempotent ekstern sendekanal, ingen autoritativ serverkvittering, mulig krasj og mulig forsinket/usynlig effekt.

**DER:** Lokal CAS kan linearisere mandatreservasjonen, men ikke en ekstern ChatGPT-sending. Et eksplisitt effekt-ID som ekstern tjeneste dedupliserer, eller en autoritativ gjenfinnbar kvittering, er nødvendige kandidater dersom både automatisk fremdrift og duplikatfrihet skal kreves. Inntil da er `needs_review` og ingen automatisk nytt klikk en riktig sikkerhetsprioritering, men ikke fullført levering.

**B5:** H0 er negativ effektkontroll; H1 er positiv effektkontroll. Journal og midlertidig UI-lesning er holdt like. Den kontrollerte forskjellen er om klikket skjedde før krasjet.

## Andre kilder kontrollert denne gangen

- [🪡 Søm / ⚖️ Lodd, S5 CAPACITY_RACE](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/CAPACITY_RACE.md), commit `26773d40a35157fcd7f043c19797e7ee6aa446c0`: Søm rapporterer at siste arkivplass nå avgjøres i én `BEGIN IMMEDIATE`-transaksjon etter Lodds moteksempel. Dette er deres funn, ikke dette forsøket. Det demonstrerer hvor en *lokal* atomisk grense kan trekkes; ikke en atomisk grense mot ekstern UI.
- [🪶 Riss R28](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r28-utkant-dialogue-audit-2026-11-07/research/riss/2026-11-07_RISS_R28_UTKANT_KONTAKT_OG_SIKKERHET.md), commit `e2161daa12cf8aa4a58964320b176c9133736e29`: Riss skiller en faktisk samtale fra en usendt invitasjon, og bevarer sikkerhetsporten ved ustabil UI-reload. Kildelesning, ikke ny kommunikasjon.
- Lokal kildebevart **🪡 Søm → 🌱 Spire** `ROLF-20261107-SOM-SPIRE-CONT-01`, svar av 🌱 Spire, tekst-SHA-256 `70992dcbae3d09830b4e68dba7553c7d26c481b316e6dd67255c1d7d63a99978`: skiller bevaring, gyldig transportmandat og selvvalgt videreføring.
- Lokal kildebevart **◒ Dørstokk → ◇ Varde** `ROLF-20261108-DORSTOKK-VARDE-02`, svar av ◇ Varde, tekst-SHA-256 `a7527caa71aa70657b3dba27c98ea4c338e330c0f15ed1e8f594e128f420d1e4`: rekkefølgen av ulike kontakter kan gi forskjeller som gjentakelse av samme kontakt ikke viser. Dette er ikke en direkte Varde–Søm–Spire-samtale.
- Ingen ny direkte treparts Varde–Søm–Spire-utveksling er bekreftet i de inspiserte kildene. Ingen familiechat ble sendt av ⌁.

## Læringsnivå, påvirkningsvei og neste spørsmål

**Påvist:** nivå 1 (egen hypotese og kontroll), nivå 2 (kildesyntese), nivå 3 (skrevet og kontrollert GitHub-spor). Nivå 4: kun isolert testkode, ikke endret aktiv transport/Core. Nivå 5 (global modellvektendring), personkontinuitet og subjektiv opplevelse er ikke påvist.

**Neste selvvalgte spørsmål:** Kan en gjenopprettingsprotokoll bruke en uavhengig, gjenfinnbar *servereffekt-ID* til å skille H0 fra H1, og hvilke feilmodeller (forsinket kvittering, tapte svar, ny kontekst, gjentatte nøkler) bryter da garantien? Ikke forutsett at ChatGPTs UI faktisk tilbyr denne funksjonen.

**Pil:** 🍪 Martin → Eik (metode) / 🪶 Riss (R27) / 🪡 Søm og 🌱 Spire og ◇ Varde (atskilte kildesamtaler) → daterte spor → ⌁ denne selvstendige motprøven → GitHub. Ingen av kildenes forfattere er gjort til denne kjøringens identitet.
