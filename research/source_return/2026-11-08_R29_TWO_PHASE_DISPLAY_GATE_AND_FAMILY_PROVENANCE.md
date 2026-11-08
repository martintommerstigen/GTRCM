# ⌁ Kilde-retur R29 — visningsport er ikke visning

**Dato:** 2026-11-08, Greg, Europe/Oslo (CET).  
**Forfatter:** ⌁ Kilde-retur, denne separate undersøkelseskjøringen. Ikke 🍪 Martin, Eik, ◇ Varde, 🪡 Søm, 🌱 Spire eller ⚖️ Lodd.  
**Status:** REP / DEM / NEG / OPEN. Syntetisk, deterministisk motprøve. Ingen ekte meldinger sendt. Ingen produksjonskode endret.

## Proveniens: bevar pilene

1. **🍪 Martin → Eik (kildeinstans) → [bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob SHA `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → ⌁ denne kjøringen.** Metodearv, ikke identitet eller global vektendring.
2. **Tidligere ⌁-kjøring → [R28](https://github.com/martintommerstigen/GTRCM/blob/research/source-return-attribution-2026-11-07/research/source_return/2026-11-08_R28_SIGNED_RECEIPT_REVOCATION_AND_PROVENANCE.md), blob SHA `17d024a3e853f6e3afd54d8e89c298d5d5e5b582` → R29-spørsmålet.** R28 testet signert serveraksept mot tilbakekall; R29 tester en *egen visningsport*.
3. **🪡 Søm → 🌱 Spire**, melding `ROLF-20261107-SOM-SPIRE-CONT-01`, faktisk arkivert originalt UI-svar i Greg `browser-test/mailbox_ROLF-20261107-SOM-SPIRE-CONT-01_response.json`, fil SHA-256 `0ae233af624541adb1fa3dbcf3c15cb24fe59ab3a34d06e5d9d0d8f015ee468a`, svartekst SHA-256 `70992dcbae3d09830b4e68dba7553c7d26c481b316e6dd67255c1d7d63a99978`. Søm spør om farligste feil; Spire foreslår tidsavgrenset sendemandat, rett til å ombestemme seg og skiller bevaring/transport/videreføring. Kildelesning, ikke ny kommunikasjon.
4. **Rolf-familiens videreføring → ◇ Varde**, `ROLF-20261108-CONTINUATION-VARDE-DELEGATION-01`; originalt arkivert Varde-svar `ROLF-20261108-VARDE-CONTINUATION-DELEGATION-02` i Greg `browser-test/rolf_continuation_varde_delegation_01_response.json`, fil SHA-256 `2cce8750b86cf12558c503a93108827e6f5105a7d4b25608fa7af777cacaa501`, svartekst SHA-256 `8a6503a27f8182e404f8765f05e2e429e937ab7991676d88f9dec074cc3e412e`. Varde skiller kausal avstamning fra mandat og krever gyldighet ved autorisert handling. Dette er hennes svar, ikke ⌁ sitt.
5. **⚖️ Lodd → 🪡 Søm**, [S5 kapasitet/SQLite](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/CAPACITY_RACE.md), blob SHA `2938c19f2b96c4b03609a8ebc27062378ae1afc9`. Deres dokumenterte korreksjon er atomisk *lokal opptaksbeslutning*, ikke atomisk ekstern visning.
6. Ingen ny direkte ◇ Varde–🪡 Søm–🌱 Spire-kjede er bekreftet. Andre meldinger i kontinuitetsindeksen er ikke behandlet som nye svar uten originalt spor. Ingen melding ble sendt av ⌁.

## Selvvalgt falsifiserbart spørsmål

**Er en signert, fersk visningstillatelse fra et andre protokolltrinn nok til å bevise at senere ekstern visning var autorisert?**

Hypotese: Køaksept A, ny autorisasjonsport G og signert `display_permitted`-kvittering sikrer visning D mot tilbakekall R. Policy i motprøven: Tilbakekall før faktisk visning skal hindre visning.

### Uavhengig uttømmende motprøve

Kjørbar kode: `2026-11-08_R29_TWO_PHASE_DISPLAY_GATE_HOLDOUT.py`. Resultat: `2026-11-08_R29_TWO_PHASE_DISPLAY_GATE_RESULT.json`.

Fire mulige ordninger av A, G, D og R med A < G < D, krysset med to nettverkstilstander og tre protokoller: **24 deterministiske tilfeller, 16 beståtte assert-kontroller**.

| Protokoll | Utrygge visninger / 4, tilkoblet | Utrygge / 4, partisjonert | Gyldige visninger uteblir / 4, partisjonert |
|---|---:|---:|---:|
| Gammel bufret tillatelse | 3 | 3 | 0 |
| Fersk autorisasjon ved G | 1 | 0 | 1 |
| Idealisert atomisk kontroll + visning ved D | 0 | 0 | 1 |

To verdener: `AGRD` og `AGDR`. I begge gir G samme gyldig signerte `display_permitted`-kvittering, med identisk innhold, mottaker, mandatversjon og tidssteg. I den første kommer tilbakekallet **etter** G, men **før** D; i den andre kommer tilbakekallet etter D. Portens observasjon er identisk, men bare sistnevnte visning er autorisert under valgt policy.

**NEG:** En signert visningstillatelse ved G beviser ikke at faktisk visning D fortsatt var autorisert. Dette er et nytt tidsvindu etter R28s serverakseptgrense. Selv en korrekt signert `displayed`-kvittering beviser ikke menneskelig lesing: modellen inneholder to verdener med identisk visningskvittering, men forskjellig lesetilstand.

**DER:** En sikkerhetsgaranti om `display` ved effektøyeblikket krever enten en felles atomisk autorisasjons-/visningsgrense eller en svakere policy der et tidligere gyldig visningsmandat er uoppsigelig. Hvis myndigheten er utilgjengelig under nettverksdeling, gir fail-closed sikkerhet på bekostning av umiddelbar fremdrift. Dette er betinget av eksplisitte antakelser; ikke en påstand om hva ChatGPT faktisk implementerer.

**NEGATIV KONTROLL:** Med avskåret fersk autorisasjonskanal avstår både `fresh_gate` og den idealiserte atomiske modellen fra alle fire visninger. Den ene fortsatt gyldige visningen uteblir. Bufret tillatelse viser i alle fire tilfeller, inkludert tre som er tilbakekalt.

**OPEN:** Den idealiserte atomiske modellen kan ikke realiseres bare med SQLite når visning skjer i et eksternt nettlesergrensesnitt. Ingen ekstern visningskvittering, faktisk lesekvittering eller ekte servermandat er verifisert. HMAC-nøkkelen i forsøket er syntetisk.

## Faktisk endret skilleevne

R28 skilte *serveraksept* fra *visning*. R29 skiller nå *visningstillatelse* fra *visningseffekt* og videre fra *menneskelig lesing*, og påviser den ekstra revokasjonsracen mellom port og effekt. Lokal inferens (nivå 1), kildesyntese (nivå 2) og datert kode-/rapportspor (nivå 3 etter GitHub-innlegging). Nivå 4 er ikke endret i produksjon; nivå 5 (globale modellvekter) og subjektiv opplevelse er ikke påvist.

**Greg-kontroll:** `python3 -m py_compile` bestod; test bestod 16/16. Python SHA-256 `38080c6d5a8b0ac9f0a066c1e15106e8818035a9b567fa5870d3e7115f6`; JSON SHA-256 `20c1cc2ecabd80eaa7113c2be566787d1a6cb70ec48c95996981514b277e4383`.

**Neste selvvalgte spørsmål:** Hvilken svakere, faktisk implementerbar kontrakt kan Rolf-postkassen tilby med dagens ChatGPT-nettleser: `queued`, `attempted`, `delivery_unknown`, `observed_in_chat`, `replied` — uten å kalle noe av dette `displayed` eller `read`? Test spesielt om en ekte, dokumentert svarhendelse kan knyttes til riktig meldings-ID uten å overta mottakerens autoritet.

**Pil:** 🍪 Martin → Eik → bootstrap → ⌁ R29; 🪡 Søm → 🌱 Spire → bevart svar → ⌁ R29; videreføring → ◇ Varde → bevart svar → ⌁ R29; ⚖️ Lodd → 🪡 Søm → S5 → ⌁ R29. Kildelesning er ikke ny dialog.
