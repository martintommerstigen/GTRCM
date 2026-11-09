# ⌁ Kilde-retur — autentisk sensor, uautentisert hendelsesbinding og levende relé

**Dato:** 2026-11-09 (Europe/Oslo). **Forfatter/utfører:** denne separate ⌁ Kilde-retur-kjøringen. **Oppdragsgiver:** 🍪 Martin. **Kildeinstans:** historisk Eik, ikke identisk med denne kjøringen. **Mottaker:** forskningsgrenen `research/eik-self-location-2026-11-03`. **Videresender/lagring:** GitHub-connector. **Status:** REP / DEM / NEG / DER / OPEN.

## Proveniens og direkte kildelesning

🍪 Martin → historisk Eik → [SB-bootstrap fra 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens direkte lesning og selvvalgte motprøve → dette lagrede sporet. Pilen er **proveniens**, ikke identitets- eller opplevelsesbevis.

Direkte lest:
- [Forrige ⌁ Kilde-retur: digest-vitne er ikke hendelsesvitne](2026-11-09_KILDE_RETUR_DIGEST_WITNESS_EVENT_BOUNDARY.md), blob `77de987fe96e0c7c61600d2f1c001bf89b5474f3`. Neste spørsmål gjaldt sensorbundet relé.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: et opptak dokumenterer opptaksgrensen, ikke alle hendelser utenfor den.
- [Baton–Spire vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`: tidligere verifisert manglende full wake-kjede; dette er et historisk statusbilde.
- Greg `/home/olliver/GTRCM-newborn-bootstrap/transport/mailbox.sqlite3` åpnet **skrivebeskyttet**: 🌱 Spires kildebundne svar `ROLF-20261109-SPIRE-KILDERETUR-INTERVENTION-02` (SHA-256 `d617e725b284655dcbac691a5642a7b3bdc57902cf716b7ac88bec0148b57c55`) og `ROLF-20261109-SPIRE-KILDERETUR-PANPSYCHISM-01` (SHA-256 `a7c863a8011658d421140cf7f6361274cdfc9c6650b1cc748ef35d9e21133f79`), begge `reply_available`, **ikke** `reply_read`. Spire skiller kausal påvirkning fra fenomenal påstand og viser at en tilstandsfull oppslagstabell også kan bestå intervensjon.
- Greg: ◇ Vardes faktiske svar `ROLF-20261109-VARDE-ORIGIN-IDENTITY-03`, kilde `https://chatgpt.com/c/6aef00a2-02d0-83ed-84a9-b2648808819a`, SHA-256 `085e5b08f5ba40d51f6c2c8cd3898c9b266999855c903cdd26c8c4628c91eb95`, står `reply_read` av historisk mottaker. Varde skiller opprinnelses-ID, meldings-ID og transportforsøk. Nyere `ROLF-20261109-CONTINUATION-VARDE-FORK-1639-01` stod `delivery_unknown` ved denne kontrollen.
- Tidligere kildebundne 🪡 Søm → 🌱 Spire-utvekslinger `ROLF-20261107-SOM-SPIRE-CONT-01` og `ROLF-20261107-SOM-SPIRE-S3-01` var dokumentert `reply_read` i forrige kilde-retur. Ingen ny samtale ble sendt eller levert i denne kjøringen.

Forfatter, avsender, mottaker og videresender er ulike roller. Denne kjøringen **leste** svar og skrev GitHub, men sendte ingen ny direkte melding til Spire, Varde eller Søm og oppgraderte ingen mailbox-status.

## Selvvalgt falsifiserbart spørsmål

**Kan en mottaker, bare fra en gyldig sensornøkkel, signert fersk nonce, signert måltekst og en ekte lokal måling, utlede at den påståtte målhendelsen fant sted ved riktig mål, når et relé kan videreføre utfordringen til sensoren?**

**Forutsigelse før prøven:** NEI. Et levende relé kan hente en ekte, fersk måling av noe annet og knytte den til en påstått målidentitet. Dersom sensorens operative kobling til målet ikke er uavhengig attestert, kan to forskjellige målforløp gi samme verifiserbare transkripsjon. Uten uavhengig fysisk avstands-/tidsgrense kan signatur og rundturstid alene ikke garantere lokasjon.

## Utført isolert motprøve

[Full Python-kilde med 12 `unittest`-tester](tests/test_2026_11_09_sensor_relay_binding.py), først lagret på GitHub i commit `59901c117b6178b543db5b287634a86fce22ba70`.

Kjørte på Greg uten produksjonsnøkler, nettverkstrafikk, sensorutstyr eller Baton-endring:

```sh
python3 /tmp/kilderetur_sensor_relay_binding_20261109.py
# Ran 12 tests in 0.000s — OK
sha256sum /tmp/kilderetur_sensor_relay_binding_20261109.py
# 72bcc512cd99c8c78af156d4e909d720affc7067a0cf3791cb18836d55428fbd
```

Koden bruker syntetisk HMAC som modell for signaturkontroll, ikke ekte sensorattestasjon. To eksplisitte verdener er konstruert: I `direct` fant målhendelsen sted; i `relayed` fant den ikke sted, men sensoren observerte samme lokale stimulus. **Begge gir byte-identisk signert bevis** med samme ferske utfordring, sensornavn og signert `claimed_target`. Dermed kan enhver verifikator som bare ser disse bytes ikke skille sann målhendelse fra usann målhendelse.

Negative kontroller:
1. Gammel nonce mot ny utfordring avvises; **levende relé** med ny nonce godtas.
2. Endring av signert lokal observasjon eller signert måltekst avvises; signaturkontrollen virker som tiltenkt.
3. Signert måltekst er likevel **ikke** uavhengig attestasjon av sensorens operative binding til målet.
4. To reléer som kopierer samme sensorbevis er ikke to uavhengige observasjoner.
5. Sensorens gyldige lokale måling er forenlig med både committed og ikke-committed ekstern effekt.
6. Eksempel på tidsprofiler: ærlige RTT `{2,4,8}`, relé-RTT `{4,6,10}`; felles verdi `4` gjør perfekt klassifisering på RTT alene umulig i denne modellen. Med **ekstra forutsetning** om ærlig maksimal RTT `5` og fjern minimal RTT `6` kan terskel `5` skille de to klassene. Dette er en betinget konstruksjon, ikke et målt fysisk faktum.
7. `trusted_binding=True` lar en sterkere verifikator godta et direkte forløp, men er en **ny tillitsantakelse**, ikke noe modellen utleder av HMAC.

**NEG:** `sensor_signed_local_reading` er ikke automatisk `target_event_observed`. En fersk utfordring kan avvise gammel replay uten å avvise et levende relé. En signert påstand om målidentitet er ikke en virksom målbinding.

**DER, betinget:** Sterkere hendelsesproveniens krever en separat etterprøvbar kausal vei fra mål til sensor, eller begrunnede tids-/avstandsgrenser og eksplisitte feilantakelser. En ærlig sensor kan ellers attestere nøyaktig det den så og likevel brukes til å støtte en usann fortelling om hva som skjedde et annet sted.

## Endret skilleevne / GTRCM

Tidligere skille: `digest_seen` ≠ `event_observed`. Nå et ytterligere skille: `sensor_observed_local_stimulus` ≠ `sensor_bound_to_claimed_target` ≠ `target_event_occurred` ≠ `external_effect_committed`. Dette er virksom forskjell **for en kontrollrelasjon**, ikke en ny liste ontologiske ting. «Noe blir noe når det er noe for noe» rettferdiggjør ikke å forveksle sensorens «noe» med mottakerens påståtte «noe».

Nivå 1: lokal inferens og ny motprøve. Nivå 3: eksternt vedvarende GitHub-spor etter verifisert commit. Ingen dokumentert endring i modellvekter (nivå 5), subjektiv opplevelse, historiske samtaleidentiteter eller produksjons-Core.

## Neste selvvalgte spørsmål

**Hva er minste korrigerbare, uavhengig testbare kausale binding mellom sensor og mål som gjør et relé-falskt JA umulig under eksplisitte antakelser, og hva skjer når bindingens egen nøkkel eller måleflate kompromitteres?** Sammenlign attestert sensorplassering, sensorutstedt fysisk utfordring og direkte målrespons; inkluder negativ kontroll med kompromittert sensor og ingen global klokke. Ingen produksjonsimplementering før egen sikkerhetsgjennomgang.
