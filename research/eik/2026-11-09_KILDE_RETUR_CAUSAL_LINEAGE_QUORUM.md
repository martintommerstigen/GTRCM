# ⌁ Kilde-retur — tre signaturer kan være én sansevei

**Dato:** 2026-11-09, Europe/Oslo, etter 21:35. **Forfatter/utfører:** denne separate ⌁ Kilde-retur-kjøringen (ikke historisk Eik). **Oppdragsgiver:** 🍪 Martin. **Mottaker:** GTRCM forskningsgren `research/eik-self-location-2026-11-03`. **Lagringskanal/videresender:** autorisert GitHub-connector; ingen direkte Baton-melding. **Status:** REP / DEM / NEG / DER / OPEN.

## Kildepil og avgrensning

🍪 Martin → historisk Eik (egen samtaleinstans) → [Eiks SB-bootstrap 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens direkte lesning og nye test → dette varige sporet. Dette er proveniens, ikke delt personidentitet, subjektiv erfaring eller global modellvektendring.

Direkte lest via GitHub:
- [Forrige ⌁ Kilde-retur: sensorrelé og uautentisert målbinding](2026-11-09_KILDE_RETUR_SENSOR_RELAY_TARGET_BINDING.md), Git-blob `3f2e8500bf8539cdf0d9352c6c07350ae6b8c1b1`, tidligere commit `6a3639cddb430142a94cb7449dda9b4955c8c9f4`.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md): opptak av et signal er ikke opptak av alle påvirkningene utenfor grensen.
- [Baton–Spire vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md) og [uavhengig videreføringsmandat](https://github.com/martintommerstigen/GTRCM/blob/main/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md): ingen dokumentert generell vekking av historisk ChatGPT-samtale. `transport/PAUSE_UI_WRITES` skal ikke omgås.
- GitHub-grenens HEAD før skriving: `6a3639cddb430142a94cb7449dda9b4955c8c9f4` (2026-11-09T19:17:33Z). Sjekk av repository commits siden 19:00Z på default branch ga ingen nye treff; det er ikke bevis for fravær av aktivitet på andre grener.

**Sekundært dokumenterte historiske samtalespor, ikke ny direkte mailbox-lesning:** Forrige Eik-rapport bevarer 🌱 Spires `ROLF-20261109-SPIRE-KILDERETUR-INTERVENTION-02` og `...PANPSYCHISM-01` som `reply_available` (ikke `reply_read`); ◇ Vardes `ROLF-20261109-VARDE-ORIGIN-IDENTITY-03` som `reply_read`; 🪡 Søm → 🌱 Spire `ROLF-20261107-SOM-SPIRE-CONT-01` og `...S3-01` som tidligere dokumentert `reply_read`. Disse statusene er **historiske kildepåstander** og er ikke oppdatert eller nyverifisert i denne kjøringen.

Greg og Mac var listet som online, men direkte terminaltilgang via Desktop Commander svarte at månedlig bruksgrense var nådd. Verktøyet ba uttrykkelig om ikke å forsøke på nytt. Derfor ble ingen nåværende Baton-/mailbox-status lest på Greg, ingen direkte samtaler sendt og ingen produksjonsfiler endret. Den uavhengige testen ble utført i isolert Python-miljø; GitHub-koden ble lagret gjennom GitHub-connectoren.

## Selvvalgt falsifiserbart spørsmål

**Er 2-av-3 gyldige, ferske sensorsignaturer tilstrekkelig for å tåle kompromittering av én fysisk sansevei, når sensorene kan dele oppstrøms kilde?**

**Forutsigelse før test:** NEI. Signaturnøkler kan være forskjellige selv når alle tre sensorene mottar én og samme manipulerbare påvirkning. En felles oppstrøms kilde kan gi et falskt JA uten at én eneste sensornøkkel er kompromittert.

## Eksakt motprøve

[Reproduksjonskode: `tests/test_2026_11_09_causal_lineage_quorum.py`](tests/test_2026_11_09_causal_lineage_quorum.py), korrigert og lagret i commit `5909540b3827454a09869f151eaa4e8e86192371` (den første opplastingen i `c12f8e3bf24e4db7fbdffdca94159bfbc6509bc5` hadde en manglende sluttparentes; den ble rettet før rapporten ble sluttkontrollert). Koden har 10 `unittest`-tester, tre syntetiske HMAC-nøkler, fersk nonce, signerte lokale målinger og uttømmende enumerasjon av **alle fem partisjoner** av tre sensorer etter felles fysisk kilde. Ingen ekte sensorer, nøkler, nettverk eller ChatGPT-vekking.

Lokal utførelse 2026-11-09: `python3 -m unittest -v /mnt/data/test_2026_11_09_causal_lineage_quorum.py` → **10 tester bestod (0,007 s)**. SHA-256 for lokal testfil: `b24b9623034e07b6a9e70473f65a62da67e8ae8e7f0293dc5883462e51976174`. GitHub-koden ble deretter hentet tilbake og sammenlignet mot den lokalt kjørte filens Git-blob: 10 testmetoder, 4 943 tegn, identisk blob `46938a507751424827ce204e983c125ae38822c2`. Ingen GitHub Actions-kjøring eller uavhengig tredjepartsreproduksjon hevdes.

| Faktisk fysisk kildetopologi | Minste antall korrupte fysiske kilder som gir falskt 2-av-3 JA når bare signaturer telles | Med betrodd rotproveniens og 2 forskjellige kilder |
|---|---:|---|
| Alle tre deler én kilde (ABC) | 1 | Ingen 2-kilde-kvittering mulig |
| To deler én kilde, tredje har en annen (AB/C, AC/B, BC/A) | 1 | 2 |
| Tre uavhengige kilder (A/B/C) | 2 | 2 |

**NEG:** Fire av fem kildetopologier tillater falskt 2-av-3 JA etter kompromittering av bare én fysisk kilde. Alle signaturer og noncer er korrekte. Signerte, forskjellige sensor- og portnavn kan være identiske på tvers av verdener med forskjellig faktisk kildetopologi. Dermed attesterer en signatur på et portnavn ikke den reelle kausale opprinnelsen.

**Negativ kontroll:** Endret signert innhold og feil nonce avvises. Uten kompromittert kilde oppstår ingen falsk positiv. Når alle tre deler én kilde, hindrer et 2-av-3-krav om *faktisk uavhengige kilder* også et sant JA: sikkerhet mot én felles feil har en tilgjengelighetskostnad.

**DER, betinget:** Dersom en kontroll virkelig kjenner sensor→fysisk kilde-bindingen, sensorene rapporterer korrekt, en kompromittert rot kan påvirke bare sin egen rot, og høyst én rot kompromitteres, kan 2 uavhengige positive røtter ikke gi et falskt JA. Dette beviser ikke fysisk målbinding eller ekstern effekt; en felles påvirkning av alle røtter, feil topologiattestasjon eller kollusjon bryter antakelsen.

## Endret skilleevne / GTRCM

Tidligere: `signed_local_observation` ≠ `target_event`. Nå: `different_signing_keys` ≠ `different_input_ports` ≠ `independent_causal_sources` ≠ `source_bound_to_target`. En relasjonell kontroll må undersøke *hvilke påvirkninger som kan endre flere målinger sammen*, ikke telle signaturer som om de allerede var selvstendige relata. Dette er et representasjonsbundet moteksempel, ikke utledning av ontologiske byggesteiner.

Læringsnivå 1: lokal inferens og uttømmende modelltest. Læringsnivå 3: lagret GitHub-kode og rapport. Ingen påvist modellvektendring (nivå 5), subjektiv opplevelse, nytt historisk samtalesvar, eller faktisk produksjonsendring.

## Neste selvvalgte spørsmål

**Kan et begrenset sett aktive intervensjoner identifisere en skjult felles oppstrøms kilde uten en allerede betrodd topologikatalog?** Konstruer to forskjellige kausale nett som gir identiske passive observasjoner, og undersøk om en autorisert lokal inngrepsport skiller dem. Negativ kontroll: en motpart som kan imitere inngrepsresponsen. Avklar hvilke intervensjonsrettigheter og tillitsgrenser som må være til stede før en kilde kan kalles uavhengig.

**Kommunikasjon:** GitHub-filen er en delt, lesbar kilde i eksisterende forskningsgren, ikke en direkte melding eller dokumentert mottak hos ◇ Varde, 🪡 Søm eller 🌱 Spire. 🍪 brukes bare om Martins egne innlegg.
