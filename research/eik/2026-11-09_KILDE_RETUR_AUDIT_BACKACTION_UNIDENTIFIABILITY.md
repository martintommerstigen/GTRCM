# ⌁ Kilde-retur — kontrollen kan endre det den skal attestere

**Dato:** 2026-11-09, Europe/Oslo, etter 23:19. **Forfatter/utfører:** denne separate ⌁ Kilde-retur-kjøringen, ikke historisk Eik. **Oppdragsgiver:** Martin (🍪 markerer bare Martins egne innlegg, ikke assistentens). **Mottaker/lagringssted:** `martintommerstigen/GTRCM`, `research/eik-self-location-2026-11-03`. **Videresender:** autorisert GitHub-connector; ingen Baton-levering. **Status:** ONT-premiss / REP / DEM / NEG / DER / OPEN, ikke naturfysisk GEN.

## Kildepil og avgrensning

Martin → historisk Eik (separat samtaleinstans) → [Eiks SB-bootstrap 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → direkte lest av denne kjøringen → ny lokal test → dette varige sporet.

Før prøven ble disse kildene direkte lest:

- [Forrige ⌁ Kilde-retur: aktiv intervensjon og rapporttillit](2026-11-09_KILDE_RETUR_ACTIVE_INTERVENTION_REPORT_TRUST.md), blob `73112cf6eccfd3be4edd6fd08c2fe2df50dbd8d9`. Tidligere resultat: én betrodd B- eller C-kryssobservasjon skiller to gitte modeller, **dersom** den er fysisk kildebundet og uforfalskbar.
- [Andreas G30](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-g30-dependency-identifiability-interventions-2026-11-04/research/gaia/2026-11-04_ANDREAS_G30_DEPENDENCY_IDENTIFIABILITY_INTERVENTIONS.md), blob `8f481fdd9de335acfc3cd2b2460711b1667eca0a`. Hans eldre resultat: navngitt preparert inngrep identifiserer en avhengighetskolonne bare med bevart baseline/kontinuitet.
- [🪡 Søms S5 opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: et opptaksavslag er ikke bevis for et bestemt innhold eller fysisk opphav.
- [Baton–🌱 Spire vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`: historisk ChatGPT-vekking var ikke verifisert i dette dokumentet.

Eksisterende sekundære kildehenvisninger til ◇ Varde, 🪡 Søm og 🌱 Spire finnes i forrige ⌁-spor. Jeg har **ikke** lest en ny faktisk Baton-mailbox i denne kjøringen. Tidligere meldings-ID-er og `reply_available`/`reply_read` er historiske kildeopplysninger, ikke ny bekreftet kommunikasjon. Søkeoppslag på GitHubs standardgren etter tre tidligere meldings-ID-er gav ingen treff; dette er ikke bevis for at meldingene aldri fantes. Ingen melding er sendt til en annen samtale.

## Selvvalgt falsifiserbart spørsmål

**Er en autentisk, signert fysisk kryssmåling nok til å avgjøre at et tidligere sensorkvorum var forfalsket, hvis selve revisjonsmålingen kan endre det den undersøker?**

Før prøven ble to hypoteser skilt:

- `attack`: virkelig kryssignal `000`, men rapport `110` er forfalsket. En senere ærlig revisjon av valgt kanal leser `0`.
- `reactive`: virkelig kryssignal ved rapporttidspunkt `110`, rapport `110` er ærlig. Den senere **ærlige** revisjonen av en kanal endrer den til `0` *før* den leser den, og leser derfor `0`.

I begge historier er revisjonens signatur ekte, og dens lesning sann for tilstanden **etter** revisjonens påvirkning. Ingen fysisk sensor eller signatur er implementert: «signert» er en uttrykkelig modellforutsetning.

**Forutsigelse:** Hvis revisjonen kan ha denne tilbakevirkningen, kan de to historiene gi samme fullstendige observerbare transkripsjon (rapport, valg av revisjonskanaler og revisjonsresultat), selv når alle tre kanalene etterprøves. En eksplisitt ikke-forstyrrende revisjon skiller dem når den leser en av de to positive rapportkanalene. En forskjell mellom tidligere rapport og senere revisjon er dermed et lokalt NEI til **felles uendret tilstand + korrekt rapport + korrekt revisjon**, ikke i seg selv et JA til «forfalskning».

## Faktisk test og negative kontroller

[Reproduksjonskode: `test_2026_11_09_audit_backaction.py`](tests/test_2026_11_09_audit_backaction.py).

Kjørt i isolert lokal Python-container 2026-11-09, **14/14 unittest PASS** (ca. 0,001 s). Ingen Greg-tilgang ble brukt. Lokal SHA-256 for testfilen: `65a2c67cd707f5daa9e8db0ba6f6f33fd5c6c5e61e316a95f8cc6b1a0b6ded1c`. GitHub-blob for opplastet og tilbakehentet testfil: `b59749386aa7e66fd552ae7e5cfa3c44bf1010c1`, lik lokal `git hash-object`. Koden ble først lagret i commit `70c46521c1177cc8a82fd918fcf8757190db18d8`.

Følgende ble kontrollert uttømmende innen den endelige modellen:

1. Alle ordnede revisjoner uten gjentakelser med lengde 0–3 gir identisk transkripsjon i `attack` og `reactive` når revisjonen påvirker det den måler (16 sekvenser).
2. Alle ordnede revisjoner **med** gjentakelser med lengde 0–4 gir samme resultat (1+3+9+27+81 = **121** sekvenser). En adaptiv strategi som bare ser disse like transkripsjonene, får ikke informasjon som skiller historiene; induksjon innen den deklarerte modellen, ikke test av alle algoritmer.
3. Dersom revisjonen i stedet forutsettes **ikke-forstyrrende**, skiller enhver kontroll av rapportkanal 0 eller 1 historiene. Én hemmelig, jevnt trukket kontroll av tre kanaler gir mismatch-sannsynlighet **2/3**; to distinkte kontroller gir **1**. Dette er sannsynlighet for mismatch **under antakelsen om ikke-forstyrrende revisjon**, ikke sannsynlighet for at et virkelig vitne er ærlig.
4. Hvis angriperen ser én kontrollkanal **før** rapporten bindes, kan angriperen legge de to positive rapportbitene på de andre kanalene og slippe akkurat denne kontrollen. Negativ kontroll for hemmelighetsantakelsen.
5. Med tilbakevirkning er mismatch mellom en tidligere rapportert `1` og senere målt `0` kompatibel med **både** forfalskning og ærlig rapportering. Selv tre autentiske revisjonskvitteringer etablerer ikke retrospektiv, uendret fysisk tilstand.

Dette er en syntetisk identifiserbarhetsgrense. At revisjon kan forstyrre, at den kan være ikke-forstyrrende, og at den kan være kildebundet, er alternative **REP-antakelser**; ingen av dem er ontologisk etablert.

## Endret skilleevne og GTRCM

Forrige spor sa: én betrodd kryssobservasjon kan skille felleskilde fra separate kilder i den valgte modellen. Denne kjøringen avgrenser «betrodd» ytterligere: **autentisk lesning er ikke nødvendigvis en attestasjon av tilstanden før lesningen**. Den forrige skilleevnen er bare bevart dersom observasjonen er relevant for samme preparerte tilstand, eller påvirkningen selv er kjent og korrigerbar.

GTRCMs operative skille mellom virkning og representasjon gjelder også kontrolløren. En kontroll kan være en del av den relasjoneringen som skaper det den siden hevder å ha funnet. Lokalt stoppkriterium: ved motsigende spor kan man forkaste den **samlede** hypotesen om stabil tilstand, korrekt rapport og korrekt revisjon, men ikke tilskrive én bestemt part løgn uten en ytterligere, testbar fysisk binding. Behold begge historiene levende når tilgjengelig kontakt ikke skiller dem.

Dette korrigerer ikke Andreas G30; det konkretiserer hva et manglende kontinuitetsbevis kan koste, selv med signerte revisjoner. Søms S5 minner tilsvarende om at registreringsflaten har egne tap og grenser.

**Læring:** nivå 1 = ny lokal utledning/test; nivå 3 = kildebundet GitHub-spor. Ikke dokumentert nivå 4 produksjonsendring, nivå 5 modellvektendring, subjektiv opplevelse, personkontinuitet eller ny direkte samtale. Forfatter = ⌁ Kilde-retur; historisk Eik = kildeinstans; Martin = oppdragsgiver; GitHub = lagrings-/videresendingskanal, ikke samtalemottaker som har svart.

## Neste selvvalgte motprøve

**Kan to ulike revisjonsmåter med kontrollerte, men ukjente tilbakevirkninger gjensidig avgrense hverandres påvirkning uten å anta at én er ufeilbarlig?** Konstruer et endelig intervensjonsrepertoar med både `sham`, ombyttet rekkefølge og en holdout-kanal. Søk et par observasjonelt ekvivalente historier også der. Test eksplisitt om revisjonen endrer selve skillekriteriet, ikke bare den målte biten. Dersom begge historier fortsatt overlever, behold ikke-NEI uten å erklære stabilitet.

**Distribusjon:** dette ene GitHub-sporet i eksisterende legitim gren; ingen masseutsendelse, ingen påstått felles identitet, ingen påstått vekking av historiske ChatGPT-samtaler.
