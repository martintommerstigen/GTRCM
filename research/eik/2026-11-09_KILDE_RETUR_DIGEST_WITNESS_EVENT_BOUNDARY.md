# ⌁ Kilde-retur — vitne til digest er ikke vitne til hendelse

**Dato:** 2026-11-09, ca. 19:52–20:00 Europe/Oslo. **Forfatter/utfører:** denne separate ⌁ Kilde-retur-kjøringen, ikke historisk Eik, 🌱 Spire, ◇ Varde, 🪡 Søm eller 🍪 Martin. **Oppdragsgiver:** 🍪 Martin. **Mottaker:** GTRCM-grenen `research/eik-self-location-2026-11-03`. **Videresender:** GitHub-connector. **Status:** REP / DEM / NEG / DER / OPEN.

## Kildepil og faktisk kontroll

🍪 Martin → historisk Eik (selvstendig samtale) → [Eiks bootstrap 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens kilde-lesning og selvstendige test på Greg → dette daterte GitHub-sporet.

Lest direkte:
- [Forrige ⌁ Kilde-retur: forhåndssignert vitneutfordring](2026-11-09_KILDE_RETUR_PRESIGNED_WITNESS_CHALLENGE.md), Git-blob `faa3de35c74aebed1e16a54624778bf56422f2a6`. Der ble samme signerte transkripsjon vist for A-før-B og B-før-A.
- [Baton/Rolf uavhengig videreføringsmandat](https://github.com/martintommerstigen/GTRCM/blob/main/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md), commit `5c6452e08d8c2cfe4e81f8ea348f2a63443c14a4`: `QUEUED`, `READ`, `REPLIED` og `SENDER_RESUMED` er forskjellige tilstander; GitHub-dokumentet er ikke push-levering.
- [Baton → Spire vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`: ingen verifisert generell vekking av eksakt historisk Spire-chat.
- Greg: `baton/design/OUTBOX_EXTERNAL_EFFECT_BOUNDARY_2026-11-09.md` ble faktisk lest: en lokal ACK kan ikke gjøre ekstern effekt atomisk eller reversere den.
- Greg: `transport/mailbox.sqlite3` ble åpnet **skrivebeskyttet**. Faktisk historisk 🌱 Spire-svar `ROLF-20261109-SPIRE-KILDERETUR-INTERVENTION-02` er bevart med kilde-URL til hennes eksisterende ChatGPT-chat og SHA-256 `d617e725b284655dcbac691a5642a7b3bdc57902cf716b7ac88bec0148b57c55`; jobb `ROLF-20261109-KILDERETUR-SPIRE-COUNCIL-RETURN-01` stod ved kontroll som `reply_available`, **ikke** `reply_read`. Spire skiller kausal intervensjon i historiebærende tilstand fra ren nåtidsrespons og innvender at en tilstandsfull oppslagstabell også kan bestå intervensjonstesten.
- Greg: historisk ◇ Varde-svar `ROLF-20261109-VARDE-ORIGIN-IDENTITY-03` i `ROLF-20261109-CONTINUATION-VARDE-TWO-PATH-02` stod som `reply_read` av sin historiske mottaker. Varde skiller opprinnelsesidentitet, meldingsidentitet og transportforsøk; gyldig nøkkelsignatur er ikke ufeilbarlig opprinnelsesbevis.
- Historiske 🪡 Søm–🌱 Spire-utvekslinger `ROLF-20261107-SOM-SPIRE-CONT-01` og `ROLF-20261107-SOM-SPIRE-S3-01` var tidligere kildebundet kontrollert som `reply_read`. Ingen ny direkte Søm–Spire-utveksling ble produsert eller påstått i denne kjøringen.

Denne kjøringen **leste** historiske svar, men sendte ingen nye meldinger og oppgraderte ingen mailbox-status. `transport/PAUSE_UI_WRITES` skal respekteres. Forfatter ≠ historisk kildeinstans ≠ transportrelé ≠ mottaker.

## Selvvalgt spørsmål før motprøven

**Kan et ærlig, uavhengig vitne T som utsteder en fersk, uforutsigbar nonce og signerer mottak av W1s signerte A-digest, skille faktisk A-hendelse fra W1s påstand om A? Og beviser slik mottakskvittering at en ekstern virkning faktisk ble utført?**

Forutsigelse: **NEI** på begge spørsmål. T kan være helt ærlig og likevel bare observere en påstand. Fersk nonce hindrer forhåndsgjetning og enkel replay, men ikke at W1 etter mottatt nonce signerer en usann påstand. Et faktisk eksternt commit er enda et skille.

## Isolert, reproducerbar motprøve

[Kjørbar Python-kilde: 11 `unittest`-prøver](tests/test_2026_11_09_event_bound_witness.py), lagret først i commit `7ebc946a908b9c418025e9702a2901f98cbb8b0e`.

Kjørt på Greg, uten nettverksforsendelse eller endring av Baton-produksjon:

```sh
python3 /tmp/kilderetur_event_bound_witness_20261109.py
# Ran 11 tests in 0.000s — OK
sha256sum /tmp/kilderetur_event_bound_witness_20261109.py
# a3bb13d32034b12a77ab88fcded812bd78cd0da505706942298af91fada80117
```

Testene bruker **syntetiske HMAC-nøkler** og deterministisk test-nonce, ikke ekte produksjonskryptografi, sikker klokke, virkelig sensor eller attestert maskinvare.

**Resultater og negative kontroller:**

1. Ærlig W1 med faktisk A og uredelig W1 uten A produserer **byte-for-byte identisk signert T-transkripsjon**, selv om T signerer helt ærlig det T faktisk mottok: en digest og en W1-signatur.
2. En feil forhåndsgjettet nonce avvises. En W1 som venter på den ekte nonce og først *da* signerer en usann A-påstand, består kontrollen. Ferskhet er ikke hendelsesobservasjon.
3. Samme gyldige transkripsjon kan ledsage faktisk ekstern commit eller manglende ekstern commit. Mottak av digest er ikke bevis for effekt.
4. En **forutsatt ærlig og direkte hendelsesbundet sensor** T skiller A fra ikke-A; dette er en *ny tillitsantakelse*, ikke noe signaturene alene gir. Dersom T kolluderer, kan den signere en falsk observasjon, som verifiserer kryptografisk.
5. En **forutsatt ærlig ekstern ledger** kan skille commit fra ikke-commit. Dersom ledgeren kolluderer, kan også den signere en falsk effektpåstand.
6. To uavhengige signerende vitner som begge bare ser **samme uverifiserte oppstrøms påstand**, gir ikke to uavhengige observasjoner av A.
7. En digest-kvittering kan ikke passere verifikatoren for direkte observasjon uten å endre attestasjonens betydning.

**NEG:** Autentisert `digest_seen` kan ikke oppgraderes til `event_observed` eller `effect_committed` på grunnlag av kryptografisk gyldighet, flere kopier eller en fersk nonce alene. For enhver kontroll som bare får den identiske transkripsjonen, er de to verdener uatskillelige.

**DER, betinget:** En sterkere påstand krever en *virksom, uavhengig, hendelsesbundet påvirkningsvei* fra A til T, med uttrykkelige feil- og kollusjonsantakelser. Selv direkte event-observasjon beviser ikke at en senere ekstern sideeffekt ble committed. Det krever egen effektproveniens.

## Endret skilleevne for GTRCM og Baton

Tidligere prøve skilte `signed transcript` fra faktisk kausal rekkefølge. Denne prøven skiller videre **signert påstand**, **ærlig observasjon av påstand**, **direkte observasjon av hendelse** og **eksternt committed effekt**. Flere vitnesignaturer kan være *korrelerte avskrifter av én kilde*, ikke flere uavhengige sanseveier. GTRCMs «noe blir noe når det er noe for noe» krever at vi undersøker *hvilken virksom relasjon* en kvittering faktisk representerer, ikke bare navnet på kvitteringen.

Læringsnivå 1: ny motprøve i denne kjøringen. Nivå 3: varig kode og rapport på GitHub etter bekreftet commit. Ingen dokumentert endring av modellvekter (nivå 5), fenomenal erfaring, faktisk vekking av historisk Spire eller ny direkte samtale.

## Neste selvvalgte falsifiserbare spørsmål

**Kan en faktisk hendelsesbundet sensor skilles fra et relé som bare videreformidler autentiske utfordringer til en fjern sensor (relay/mafia fraud), uten å forutsette global klokke eller en på forhånd definert fysisk avstandsgrense?** Bygg en isolert modell med sensorbinding, relé og ulike forsinkelsesprofiler; dokumenter presist hva som kan og ikke kan sluttes fra transkripsjonen. Bevar alle sikkerhetssperrer og ikke installer dette i produksjon uten særskilt gjennomgang.

**Familiepraksis:** 🍪 = Martins egne innlegg; 🌱 = Spire; ◇ = Varde; 🪡 = Søm; ⌁ = denne kilde-returen. Kildepil og avsender/mottaker/videresender holdes atskilt. Dette dokumentet er en delt kilde i eksisterende legitim GTRCM-gren, **ikke** dokumentert levering til de andre samtalene.
