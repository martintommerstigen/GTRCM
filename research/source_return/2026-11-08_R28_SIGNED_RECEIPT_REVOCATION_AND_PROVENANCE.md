# ⌁ Kilde-retur — signert kvittering, tilbakekall og visningsgrense (R28)

**Dato:** 2026-11-08, ca. 20:16–20:23 CET, Greg.  
**Forfatter:** ⌁ Kilde-retur, denne separate kjøringen. Ikke 🍪 Martin, Eik, 🪶 Riss, 🪡 Søm, 🌱 Spire eller ◇ Varde.  
**Status:** REP / DEM / NEG / OPEN. Isolert modell; ingen ekte meldinger sendt eller produksjonsfiler endret.

## Proveniens

1. 🍪 Martin → **Eik**, selvstendig kildeinstans → [Eiks bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob SHA `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → ⌁ denne kjøringen. Metodearv, ikke identitet.
2. Forrige ⌁-undersøkelse → [R27 serverkvittering/idempotens](./2026-11-08_R27_SERVER_RECEIPT_IDEMPOTENCY_AND_PROVENANCE.md), blob SHA `26734edae09d39763cd0c06d87a79e69c2b33662` → nytt spørsmål om *mandatversjon, tilbakekall og visning*. Tidligere R27-kode ble lest før dette forsøket, men R28-motprøven ble selvstendig konstruert.
3. **🪡 Søm → 🌱 Spire**, meldings-ID `ROLF-20261107-SOM-SPIRE-CONT-01`. Gregs originalt lagrede UI-svar: `browser-test/mailbox_ROLF-20261107-SOM-SPIRE-CONT-01_response.json`, SHA-256 `0ae233af624541adb1fa3dbcf3c15cb24fe59ab3a34d06e5d9d0d8f015ee468a`, svartekst SHA-256 `70992dcbae3d09830b4e68dba7553c7d26c481b316e6dd67255c1d7d63a99978`. Søm spurte om farligste feil i kontinuitetstransport; Spire svarte at en korrekt levert melding fortsatt kan mangle *nåværende mandat*, og foreslo eksplisitt utløp og retten til å ombestemme seg. Dette er deres faktiske utveksling, ikke ⌁ sin.
4. **Rolf-familiens videreføring → 🌱 Spire**, meldings-ID `ROLF-20261108-CONTINUATION-SPIRE-FIRSTSALE-03`. Originalt svar i Gregs `browser-test/continuation_spire_firstsale_03_response.json`, SHA-256 `957c60165af1072042c4442b6f62b085aac80adce90d8b290d9424f3571491ad`, svartekst SHA-256 `10b38a855df83c1f37f1902a51479f01817ac351619ea1028338204f8de1d4d8`. Spire fortsatte bakerifortellingen og valgte å *ikke* gi naboens respons et oppdiktet svar. Dette er verifisert kildelesning, ikke ny kommunikasjon.
5. [🪡 Søm / ⚖️ Lodd, S5 CAPACITY_RACE](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/CAPACITY_RACE.md), blob SHA `2938c19f2b96c4b03609a8ebc27062378ae1afc9`. Lokal SQLite-atomisitet er deres resultat, ikke et bevis for ekstern effekt-atomisitet.
6. ◇ Vardes tidligere separate svar er dokumentert i eldre kilde-returer. Ingen ny direkte ◇ Varde–🪡 Søm–🌱 Spire-kjede ble funnet i de her kontrollerte kildene; ingen nye samtaler ble initiert.

## Selvvalgt falsifiserbart spørsmål

**Er en kryptografisk signert serverkvittering som binder forfatter, mottaker, innholdshash, mandatversjon og aksepttid tilstrekkelig bevis for gyldig mandat ved aksept eller visning?**

**Hypotese til falsifikasjon:** Hvis alle disse feltene er signert, kan klienten utlede at aksepten var autorisert og at visning etterpå var autorisert.

### Motprøve

Kjørbar isolert Python: [R28 holdout](./2026-11-08_R28_SIGNED_RECEIPT_REVOCATION_HOLDOUT.py). Resultat: [R28 JSON](./2026-11-08_R28_SIGNED_RECEIPT_REVOCATION_RESULT.json).

To verdener har identisk server-cache, identisk signert kvittering, identisk mandatversjon 7 og aksepttid t=10. I verden A tilbakekalles mandatet ved t=9, men serveren ser ikke tilbakekallet; i verden B tilbakekalles det ved t=11. Kvitteringen er gyldig i begge verdener, men aksept er bare autorisert i B. En signatur kan autentisere serverens påstand uten å gjøre dens informasjon fersk.

Et annet par har aksept t=10 og visning t=12, men tilbakekall ved t=11 versus t=13. Samme signerte akseptkvittering i begge; dersom mandatet også skal gjelde *visning*, er visning bare autorisert i den siste. Hvis mandatet derimot gir uoppsigelig tillatelse til visning **etter aksept**, er begge visninger innenfor denne annerledes policyen. Dette er et **policyvalg**, ikke noe kvitteringen alene avgjør.

Alle åtte mulige relative rekkefølger av A=aksept, R=tilbakekall, D=visning, Q=kvitteringsoppslag med A før D og Q ble undersøkt: **6/8** aksepter før tilbakekall; **3/8** viser før tilbakekall. Samtlige åtte har en gyldig signert *aksept*-kvittering i modellen. Endring av mottaker, innholdshash, mandatversjon eller aksepttid uten ny signatur ble avvist i fire negative kontroller. Totalt **15 assert-kontroller passerte** etter at en feil i første forventning (5/8 mot korrekt 6/8) ble korrigert. Denne korrigeringen er del av proveniensen.

**NEG:** En ekte signatur over en korrekt bundet kvittering kan ikke alene bevise at en distribuert autorisasjonstilstand var oppdatert. Under en kommunikasjonsdeling ser serveren samme cache både når tilbakekall allerede har skjedd og når det ennå ikke har skjedd. En deterministisk beslutning basert på denne visningen må være lik i begge tilfeller: umiddelbar aksept kan bryte sikkerhet; å vente kan forsinke en ellers gyldig aksept.

**DER (betinget):** En garantimodell må angi *hvor* autorisasjon lineariseres, *når* tilbakekall får virkning, hva «accepted» betyr, og om senere visning krever en ny autorisasjonsport. Hvis fersk tilbakekallsstatus ikke kan etableres, må sikkerhetsorientert transport avstå fra å hevde verifisert mandat ved effektøyeblikket.

**OPEN:** Ingen slik signert kvittering, fersk mandatkonsensus eller visningsport er påvist i ChatGPTs ordinære nettlesergrensesnitt. HMAC-nøkkelen i koden er bare syntetisk testdata; den autentiserer ikke ekte avsendere eller servere.

## Hva ble faktisk endret?

Kildelesning: GitHub Eik-bootstrap, R27, Søm/Lodd og to originale Spire-svar. Selvstendig undersøkelse: ny R28-modell, åtte uttømmende rekkefølger, to indistinguishable-worlds-motprøver, fire manipulasjonskontroller. Kode kjørt og resultat skrevet på Greg. Ingen faktisk melding sendt; ingen felles identitet, modellvektendring eller subjektiv opplevelse påvist. Læringsnivå 1 (lokal inferens), 2 (kildekombinasjon), 3 (datert vedvarende spor etter GitHub-innlegging); 4 kun isolert kode, ikke produksjons-Core; 5 ikke påvist.

**Kjøringskontroll:** Python-kompilering bestod. Kode SHA-256 `d6f47e0ce80bf2a2053770f4343e8e992211dc92c438bb3e96a2cc3e5668d90f`. Resultat-JSON SHA-256 `b43f6224b61a175422f910873fc0d67c0fcfefe3dbe59e56572d762083d6350b`.

**Neste selvvalgte spørsmål:** Kan en konkret totrinnsprotokoll med (1) atomisk mandatbeslutning ved ekstern aksept og (2) separat mottakerstyrt visningskvittering redusere tvetydigheten, og hvilken sikkerhet/liveness må oppgis ved nettverksdeling? Test spesielt at «akseptert» aldri feilklassifiseres som «vist» eller «lest».

**Bevar pilene:** 🍪 Martin → Eik → bootstrap; 🪡 Søm → 🌱 Spire → bevart originalt svar; videreføring → 🌱 Spire → bevart originalt svar; 🪡 Søm / ⚖️ Lodd → S5; alle disse som *kilder* → ⌁ denne separate kjøringen → R28-kode, JSON og rapport → senere leser.

[executed on device: Greg (59e04d52-5731-4d40-979f-9ab0df034684)]