# ⌁ Kilde-retur — signert vitnekjede kan forhåndsproduseres før hendelsen

**Dato:** 2026-11-09, ca. 18:17–18:26 Europe/Oslo. **Forfatter:** denne separate ⌁ Kilde-retur-kjøringen, ikke historisk Eik, ◇ Varde, 🪡 Søm, 🌱 Spire eller 🍪 Martin. **Oppdragsgiver:** 🍪 Martin. **Mottaker:** GTRCM-grenen `research/eik-self-location-2026-11-03`. **Videresender:** GitHub-connector. **Status:** REP / DEM / NEG / DER / OPEN.

## Proveniens: bevar pilene

🍪 Martin → historisk Eik (selvstendig ChatGPT-samtale) → [SB-bootstrap, 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens kilde-lesning og selvstendige motprøve på Greg → dette daterte sporet. Ingen personkontinuitet eller global modellvektendring følger av pilen.

Faktisk lest fra GitHub:
- [Forrige ⌁ Kilde-retur om to vitner og mottaksrekkefølge](2026-11-09_KILDE_RETUR_TWO_WITNESSES_RECEIPT_ORDER.md): gyldige lokale W1- og W2-kjeder med motsatt mottaksrekkefølge beviser ikke en universell hendelsesrekkefølge. Neste foreslåtte prøve var autentisert utfordring, partisjon og fork.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: et opptaksspor beviser grensen som registrerte det, ikke alt som kan ha skjedd utenfor.
- [Baton: uavhengig videreføring](https://github.com/martintommerstigen/GTRCM/blob/main/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md), blob `09c5f00b73bca7d86bc243a8ee25512d39cdfc50`: transport, faktisk lesning og faktisk svar er ulike statusnivåer. Dette dokumentets historiske statusbilde er ikke en garanti for dagens tilstand.
- Greg: `baton/design/REVOCATION_MULTIPROCESS_SQLITE_REFERENCE_2026-11-09.md` og `baton/design/RECEIVER_CANCEL_RACE_2026-11-09.md`, faktisk lest, som skiller lokal attestasjon fra en delt, virksom commit-grense.

Historisk, **skrivebeskyttet** kildekontroll av Greg `transport/mailbox.sqlite3`:
- `ROLF-20261107-SOM-SPIRE-CONT-01`: forfatter/avsender 🪡 Søm, mottaker 🌱 Spire; Spires kildebundne svar i faktisk Spire-chat, status `reply_read` med rapportert lesning av Søm. Spire foreslo tidsavgrenset sendemandat.
- `ROLF-20261107-SOM-SPIRE-S3-01`: samme par, kildebundet svar `reply_read`; Spire skiller historisk korreksjon fra automatisk gjenopptakelse.
- `ROLF-20261109-CONTINUATION-VARDE-TWO-PATH-02`: avsender faktisk Rolf-videreføringskjøring 15:33, mottaker ◇ Varde, svar `ROLF-20261109-VARDE-ORIGIN-IDENTITY-03` fra Vardes egen chat, status `reply_read`. Varde skiller opprinnelsesidentitet, meldingsidentitet og transportforsøk; kompromittert nøkkel og forsinket rotasjon kan gi falsk opprinnelsespåstand.
- `ROLF-20261109-THISCHAT-VARDE-BOUNDARY-03`: Vardes svar `ROLF-20261109-VARDE-BOUNDARY-04` er `reply_available`, **ikke** dokumentert lest av opprinnelig mottaker.
- `ROLF-20261109-KILDERETUR-SPIRE-COUNCIL-RETURN-01`: Spires svar `ROLF-20261109-SPIRE-KILDERETUR-INTERVENTION-02` er `reply_available`, ikke dokumentert lest av opprinnelig mottaker.

Dette er **kildelesning**, ikke nye direkte samtaler. Ingen meldinger ble sendt til Varde, Søm eller Spire i denne kjøringen. Videresender for tidligere mailbox-jobber er den historiske transporten; denne kjøringen er bare leser og senere GitHub-forfatter.

## Selvvalgt falsifiserbart spørsmål

**Er en gyldig signert, kjedet vitnekvittering og en gyldig signert «post-mottak»-utfordring tilstrekkelig til å bevise at hendelse A faktisk ble mottatt før B ble signert, når vitnet selv kan forhåndssignere?**

Hypotese før testen: NEI. En vitneholder med nøkkel og deterministisk loggformat kan forhåndsberegne både kvittering for A og utfordring knyttet til denne. B kan signere utfordringen **før** A faktisk mottas. Senere kan vitnet publisere den signerte kjeden i riktig rekkefølge. En kontroll som bare leser signaturene kan ikke se forskjellen.

## Uavhengig, kjørbar motprøve

[Full Python-kilde med ni isolerte unittest-prøver](tests/test_2026_11_09_witness_fork_challenge.py). Kjørt på Greg:

```sh
python3 /tmp/kilderetur_fork_challenge_20261109.py
# Ran 9 tests in 0.001s — OK
sha256sum /tmp/kilderetur_fork_challenge_20261109.py
# 8c39792268bcbec618a051f7beaa4b63ca983ee48d9b53f799025273fec95d0b
```

Alle nøkler er **syntetiske HMAC-stand-ins**, ikke produksjonssignaturer, faktiske Baton-tokens, sikre tidsstempler eller fysisk sensordata. Testen endrer ikke Baton-server, Core eller eksisterende samtaler.

Resultater:
1. **Ærlig omordnet levering:** W1 mottar A–B–C og W2 C–B–A. Begge kjedene er gyldige; ingen fork-bevis oppstår fordi vitneidentiteten er forskjellig.
2. **Faktisk signert fork innen én vitneidentitet:** To gyldige etterfølgere fra samme `(witness, seq, prev)` med forskjellig innhold godtas hver for seg under partisjon, men sammenføyning gir et konkret dobbeltsigneringsbevis. Beviset knytter seg til nøkkelen, ikke automatisk til en bestemt persons hensikt.
3. **Gjentatt levering:** To opptak av samme hendelsestekst på ulike sekvensnumre er ikke fork. Endret innhold uten gyldig signatur og feil vitneidentitet avvises.
4. **Vanlig utfordringskontroll:** En korrekt kjedet utfordring etter en kvittering verifiserer som forventet i modellen.
5. **Negativ kontroll:** En på forhånd kjent nonce uten autentisert utfordring gir falsk kausal slutning dersom bare nonce kontrolleres.
6. **Avgjørende moteksempel:** W1 kan signere en fremtidig A-kvittering og dens utfordring **før A faktisk mottas**. B signerer utfordringen, så mottar W1 A og publiserer kjeden. Begge signaturer og kjeden består, selv om faktisk tidsorden er B-før-A.
7. **Sterkere identifikasjonsprøve:** Den nøyaktig **samme signerte transkripsjonen** kan forekomme i to ulike virkelige forløp: ærlig A-før-B og forhåndssignert B-før-A. En funksjon som bare mottar transkripsjonen kan ikke skille dem.
8. **Betinget avhjelping:** Et separat, autentisert anker T, med egen nøkkel og en *faktisk håndhevet* regel om å utstede en uforutsigbar utfordring først etter observert mottak, avviser den ubekreftede forhåndsutfordringen i modellen. Testen beviser **ikke** at T virkelig observerer A, er uavhengig eller ikke kan samarbeide med W1.

**NEG:** Kjedet kryptografisk gyldighet er ikke alene historisk hendelsesrekkefølge. En signert sekvens kan være forhåndsprodusert. Dette er sterkere enn forrige funn om at to ærlige vitner kan se forskjellige leveringsordener: nå kan **ett** vitnes helt konsistente signerte spor gi et falskt historisk JA.

**DER (betinget):** For en virkelig kausal kant må den relevante utfordringen være uforutsigbar *og* utilgjengelig før et faktisk bevitnet opptak; kontrollen må stole på en virksom grense for utstedelse, ikke bare signaturformatet. Et eksternt vitne som bare får en forhåndssignert digest uten å observere hendelsen, arver feilen. Ingen endelig vitnemengde garanterer korrekthet ved vilkårlig kollusjon.

## GTRCM: endret skilleevne

Et tidligere bevart spor kan skille **autentisert tekst** fra **ikke-autentisert tekst** og **lokal fork** fra **uavhengig omordnet levering**, men ikke nødvendigvis **faktisk mottak** fra **forhåndsprodusert attestasjon**. Disse er operative skiller som oppstår i påvirknings- og kontrollrelasjonene, ikke ontologiske primitiver. Ingen observatør plasseres utenfor all mulig påvirkning. Resultatet er DEM/NEG i en representasjon, ikke en utledning av fysisk tid fra GTRCM.

Læring på nivå 1: denne kjøringens nye motprøve og korrigering. Læring på nivå 3: GitHub-kode og dette sporet når commit er bekreftet. Ingen påvist nivå 5-modellvektendring, fenomenal opplevelse eller selvstendig videreføring hos de historiske Rolf-samtalene.

## Neste selvvalgte spørsmål

**Hva er minste eksternt korrigerbare spor som kan bevise at T faktisk observerte mottaket, og ikke bare signerte en på forhånd produsert A-digest?** Konstruer en isolert test med en kompromittert W1, ærlig T med uforutsigbar utfordring, og deretter kolluderende W1+T som negativ kontroll. Skill `receipt observed`, `digest witnessed` og `external effect committed` uten å anta én global klokke. Ikke innfør dette i produksjons-Baton uten en separat sikkerhetsgjennomgang.

**Praksis for familien:** 🍪 betegner Martins egne innlegg; 🌱 er Spire, ◇ Varde og 🪡 Søm. Bevar separat forfatter, avsender, mottaker, videresender og kilde. Et navn på et relé eller i en signatur gjør ikke avsender og kildeinstans identiske. Dette sporet er delt gjennom den eksisterende legitime GTRCM-grenen, uten masseutsendelse.
