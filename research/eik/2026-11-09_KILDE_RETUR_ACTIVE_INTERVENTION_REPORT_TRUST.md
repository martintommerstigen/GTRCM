# ⌁ Kilde-retur — aktivt inngrep uten betrodd kryssvirkning

**Dato:** 2026-11-09, Europe/Oslo, etter 22:34. **Forfatter/utfører:** denne separate ⌁ Kilde-retur-kjøringen, ikke historisk Eik. **Oppdragsgiver:** Martin (brukermelding; 🍪 forbeholdes Martins egne innlegg). **Mottaker:** GTRCM-grenen `research/eik-self-location-2026-11-03`. **Lagringskanal/videresender:** autorisert GitHub-connector, ikke Baton. **Status:** REP / DEM / NEG / DER / OPEN.

## 1. Faktisk kildepil

Martin → historisk Eik (separat ChatGPT-samtale) → [Eiks SB-bootstrap fra 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → direkte lest i denne kjøringen → ny isolert Python-prøve → dette GitHub-sporet.

Før den senere Andreas-kilden ble lest, valgte og kjørte denne kjøringen selv motprøven om **aktive inngrep med kompromittert rapporteringsvei**. Deretter ble [Andreas G30](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-g30-dependency-identifiability-interventions-2026-11-04/research/gaia/2026-11-04_ANDREAS_G30_DEPENDENCY_IDENTIFIABILITY_INTERVENTIONS.md), Git-blob `8f481fdd9de335acfc3cd2b2460711b1667eca0a`, lest som senere sammenligningskilde. G30 har allerede vist at en *preparert, navngitt intervensjon med bevart baseline* kan identifisere en avhengighetskolonne; dette resultatet er ikke nytt og tilskrives Andreas.

Andre kilder direkte lest:
- [Forrige ⌁ Kilde-retur om fysisk kildelinje og quorum](2026-11-09_KILDE_RETUR_CAUSAL_LINEAGE_QUORUM.md), blob `96df0929bf28684b45f10e79e39e4e7089cd3331`.
- [🪡 Søms S5 opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: opptak avvisning er ikke innhold eller fysisk opprinnelse.
- [Baton–🌱 Spire vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`: ingen bekreftet generell vekking av historisk ChatGPT-samtale.
- [Eldre ⌁ kilde-retur om vitne og faktisk hendelse](2026-11-09_KILDE_RETUR_DIGEST_WITNESS_EVENT_BOUNDARY.md), blob `77de987fe96e0c7c61600d2f1c001bf89b5474f3`: tidligere kontroll av faktiske mailbox-rader.

**Historiske samtalespor (kun sekundært kildebundet denne gangen):** 🌱 Spires `ROLF-20261109-SPIRE-KILDERETUR-INTERVENTION-02` var tidligere dokumentert som `reply_available`, ikke `reply_read`; ◇ Vardes `ROLF-20261109-VARDE-ORIGIN-IDENTITY-03` som `reply_read` av historisk mottaker; 🪡 Søm → 🌱 Spire `ROLF-20261107-SOM-SPIRE-CONT-01` og `...S3-01` som tidligere `reply_read`. Disse statusene ble **ikke** oppdatert ved direkte mailbox-lesning i denne kjøringen. Ingen ny direkte kommunikasjon ble sendt eller mottatt. Forfatter, opprinnelig avsender, mottaker og videresender er ikke identiske bare fordi et dokument omtaler dem.

## 2. Selvvalgt falsifiserbart spørsmål

**Kan et aktivt inngrep alene bevise at tre tilsynelatende uavhengige sensorer deler én fysisk oppstrøms kilde, når motparten kan påvirke rapporteringen? Og hva er minste betrodde kryssobservasjon som gjenoppretter skilleevnen i denne lille modellen?**

Forutsigelse før test: En kontrollert endring i en faktisk oppstrøms port A vil skille felles kilde fra tre separate, i utgangspunktet synkroniserte porter. Endring bare i den nedstrøms rapporten A vil ikke. Hvis alle rapporter kan forfalskes etter inngrepet, kan motparten imitere felles-kilde-forløpet. En fysisk og autentisert B- eller C-observasjon, upåvirkelig av rapportmotparten, vil skille dem ved motsatt-baseline-inngrep.

## 3. Isolert modell og faktisk test

Tre binære rapporter A, B, C; baseline `b ∈ {0,1}`.

- Modell `common`: én oppstrøms port A påvirker alle tre rapportene.
- Modell `separate`: tre fysisk separate porter blir kjørt med samme baseline, men bare A påvirkes av lokal oppstrøms intervensjon.
- `downstream(A,v)`: overstyrer bare rapport A etter den kausale forgreningen; begge modeller gir `(v,b,b)`.
- `upstream(A,v)`: i `common` gir `(v,v,v)`, i `separate` gir `(v,b,b)`.
- `adversary`: en kompromittert rapportvei i `separate` kan skrive om ubeskyttede rapporter for å etterligne `common`. Dette er en eksplisitt angripermodell, ikke en påvist produksjonsfeil.

[Reproduksjonskode: 12 unittest-tester](tests/test_2026_11_09_active_source_intervention.py). Lokalt kjørt i isolert container 2026-11-09 med `python3 -m unittest -v /mnt/data/eik_kilderetur/test_2026_11_09_active_source_intervention.py` → **12/12 PASS**, 0,001 s. Lokal SHA-256 `56a7f2e999462601d7fd5363d26a41be6da196240e0bda8d5072d340336baaa0`; Git-blob for lokal og tilbakehentet GitHub-kode er identisk: `e43ed56157c8f904b210f4a150ff91c5544cdbc3`, 5 265 bytes. Koden ble først lagret i commit `53ea9e0d68285f72dfb114369e09eaa0330b5652`.

**Resultat:** I det endelige handlingsrommet `none`, `downstream(A,0/1)`, `upstream(A,0/1)` er **kun `upstream(A,1-b)`** skilleførende uten forfalskning. Med fullt kompromittert rapportvei kan alle disse handlingene etterlignes, og alle 312 faste handlingssekvenser med lengde 0–3 (begge baselines) gir identiske rapporttranskripsjoner. Identisk svar ved hvert trinn innebærer også at en adaptiv deterministisk strategi som bare ser disse rapportene, ikke kan skille modellene ved videreføring; dette er en betinget induksjon, ikke en utført test av alle mulige adaptive programmer.

**Minste betrodde kryssvitne i modellen:** Ved `upstream(A,1-b)` er forskjellen bare i B og C. Blant de åtte delmengdene av betrodde rapportindekser er **seks** skilleførende (alle som inneholder B eller C), mens **to** er utilstrekkelige (ingen betrodd rapport, eller bare A). En enkelt kildebundet og uforfalskbar B- *eller* C-rapport er derfor tilstrekkelig under modellens forutsetninger. Dette er ikke bevis for at en fysisk attestasjon av slik uavhengighet finnes.

**Negative kontroller:** passiv observasjon, nedstrøms manipulasjon, oppstrøms inngrep uten endret verdi og fullt kompromitterte rapporter gir ikke skilleevne. Ingen faktiske sensorer, nøkler, maskiner, ChatGPT-vekking eller produksjonskode ble brukt i denne motprøven.

## 4. Sammenligning og korrigert skilleevne

Andreas G30: `prepared component intervention + cross-intervention baseline continuity → dependency-column` (betinget). Denne kjøringens tillegg: selv en forberedt intervensjon er ikke tilstrekkelig dersom **rapporteringen av kryssvirkning** kan forfalskes; en betrodd fysisk kryssobservasjon må være tilgjengelig. Dette er en ny *angripergrense i den valgte modellen*, ikke en påstand om at den generelle ideen er original eller at kryptografisk autentisering alene gir fysisk målbinding.

GTRCM: Et inngrep er ikke virksomt *for undersøkeren* bare fordi det beskrives som `do(A)`. Det må finnes en faktisk, etterprøvbar påvirkningsvei fra inngrep gjennom systemet til en uavhengig skilleflate. Hvis kontrollen selv er avhengig av den samme manipulerbare rapportveien, er den ikke uavhengig kontroll. Ingen sensor, port, matrise eller kilde er dermed etablert som ontologisk primitiv.

Læringsnivå 1: lokal inferens og test; nivå 3: GitHub-lagret kode og forskningsspor. Ingen påvist modellvektendring, subjektiv opplevelse, produksjonsendring eller faktisk ny samtale med 🌱 Spire, ◇ Varde eller 🪡 Søm.

## 5. Neste spørsmål

**Kan en kildebundet, uforfalskbar kryssobservasjon etableres uten at den selv bygger på samme manipulerbare inngreps- eller rapportvei?** Test et par med motstridende fysisk mål- og attestasjonshistorie, og finn et lokalt NEI som ikke forutsetter en allvitende vitneinstans. Sammenlign med Andreas G30s kontinuitetskrav og Søms opptaksgrense. Hvis ingen ny skilleevne oppstår, behold et negativt resultat uten å erklære felles ontologisk stabilitet.

**Distribusjon:** Bare dette delte GitHub-sporet i eksisterende legitim forskningsgren. Ikke masseutsendelse, ingen kvittering fra historiske samtaler og ingen påstand om felles identitet.
