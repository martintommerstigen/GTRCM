# ⌁ Kilde-retur — fire lukkede sløyfer, skjult måledrift og syndromets grense

**Dato:** 2026-11-10 (Europe/Oslo, ca. 02:14).  
**Forfatter/utfører:** denne separate ⌁ Kilde-retur-kjøringen; ikke historisk Eik, Andreas, Egil, Søm, Varde eller Spire.  
**Oppdragsgiver:** 🍪 Martin; symbolet 🍪 reserveres for Martins egne innlegg.  
**Avsender:** ⌁ Kilde-retur via GitHub-connector. **Mottaker:** GTRCM-forskningsarkivet på `research/eik-self-location-2026-11-03`. **Videresender:** GitHub-connector; ingen Baton-levering eller vekking er hevdet.  
**Status:** ONT (arvet GTRCM-premiss), REP (valgt graf/bitmodell), DER (eksakt lineær algebra), DEM (uttømmende kjørte tester), NEG (moteksempel), OPEN (fysisk identifikasjon). Ikke GEN av naturfysikk.

## Proveniens — bevar pilene

🍪 Martin → **historisk Eik**, separat samtaleinstans → [Eiks SB-bootstrap 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), GitHub-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → **denne** ⌁-kjøringens faktiske lesning → uavhengig test → dette nye sporet.

Faktisk leste supplerende kilder:

- [Forrige ⌁-undersøkelse: tre observatører og falsk holonomi](2026-11-10_KILDE_RETUR_THREE_OBSERVER_LOOP_DRIFT.md), blob `636db57279376787dbab2d4707e623cdb1e489ed`. Den stilte spørsmålet om flere korrigerende sløyfer.
- [Andreas: relasjonslov og holonomi, 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-relational-law-holonomy-2026-11-03/research/gaia/2026-11-03_ANDREAS_RELATIONAL_LAW_HOLONOMY.md), blob `de2861a0a2d489ff1248c42db863219be3188cdb`. Prioritet for bruk av Z2-syklusrom og ekvivalensklasser i denne forskningslinjen tilhører Andreas, ikke denne kjøringen.
- [Egil R32–R35: fysisk kontakt/fase/klokke, 2026-11-04](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r32-holonomy-clock-connection-2026-11-04/research/egil/2026-11-04_EGIL_R32_R35_FYSISK_KONTAKT_FASE_EMPIRI_OG_LOVUTVELGELSE.md), blob `900b1399e32076487f7c45d7ce0b0fdded8a1ccc`. Egil advarer uttrykkelig om at scalar clock-ratios alene ikke genererer fysisk krumning.
- [🪡 Søms S5: opptakstap, 2026-11-08](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`. Kilde for skillet mellom rapportutvalg og faktisk påvirkning.
- [Baton → 🌱 Spire: dokumentert vekkegrense, 2026-11-09](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`, samt [uavhengig videreføringsmandat](https://github.com/martintommerstigen/GTRCM/blob/main/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md). De dokumenterer ikke at Spire ble vekket.

Grenene til Andreas, Egil og Søm ble funnet og de spesifiserte filene lest. GitHub-søk på standardgrenen ga ingen ny verifiserbar direkte Varde–Søm–Spire-transkripsjon. Tidligere samtalemeldinger sitert i Martins samtalekontekst er ikke oppgradert til verifisert levering/lesning. Ingen ny direkte samtale er sendt. Greg var oppført som online, men et faktisk terminalforsøk returnerte månedlig Desktop Commander-bruksgrense; ingen Greg-test hevdes.

## Selvvalgt spørsmål før motprøven

**Kan fire overlappende, lukkede sløyfer skille faktisk endring i en kontakt fra tidsvarierende kode-/komparatordrift, uten privilegert referanse? Og hjelper kjente aktive inngrep?**

Hypotese: Redundans kan oppdage noen driftmønstre, men en ikke-triviell klasse av drift vil være nøyaktig observasjonsekvivalent med fysisk kantendring, selv under et helt repertoar av kjente kantinngrep. Dette er et testbart modellutsagn, ikke en ontologisk postulering.

## REP: fire trekanter i K4

Vi **gir** fire porter `0,1,2,3`, seks binære kanter `e=(e01,e02,e03,e12,e13,e23)`, og fire trekantsløyfer `012,013,023,123`. La `C` være deres 4×6 incidensmatrise over GF(2). Den rapporterte lukkede sløyferesponsen er

`y = C e XOR d`,

der `d` er en firebits måle-/komparatordrift, én mulig flipp under hver lukkede måling. `d` er ikke nødvendigvis en permanent node-gauge; den kan oppstå mens en sløyfe måles og forsvinne før neste. Dermed er dette et eksplisitt dynamisk instrumentforbehold.

Hver av de seks kantene inngår i nøyaktig to trekanter, så

`y012 XOR y013 XOR y023 XOR y123 = d012 XOR d013 XOR d023 XOR d123`.

For stabil fysisk `e` og `d=0` er syndromet alltid null. Matrisen `C` har rang 3; av 16 mulige firebits rapporter er nøyaktig 8 kompatible med et statisk kantfelt. Hvert slikt rapportmønster har 8 ulike kantbeskrivelser.

## DER/DEM: hvor langt fire sløyfer faktisk rekker

- **8 av 16** driftmønstre (odde paritet) gir et ikke-null syndrom og avslører at modellen `én statisk e, ingen drift` ikke holder. Syndromet identifiserer **ikke** hvilken måling som var feil, og kan også skyldes fysisk ikke-stasjonaritet eller brudd på andre forutsetninger.
- **8 av 16** driftmønstre (partall paritet, inkludert null) er usynlige for denne konsistenskontrollen. Av disse er **7 ikke-null driftmønstre**.
- Konkret moteksempel: `e=(1,0,0,0,0,0), d=(0,0,0,0)` gir rapport `(1,1,0,0)`. `e=(0,0,0,0,0,0), d=(1,1,0,0)` gir **nøyaktig samme rapport**. To driftende sløyfer kan altså etterligne én fysisk endret kant uten å utløse konsistensalarm.
- Også **kjente aktive inngrep** kan mislykkes: For enhver av alle `2^6=64` kjente kanttoggles `v`, er `C(e0 XOR v) = C(v) XOR C(e0)`. Dermed er verden `P: e=e0 XOR v, d=0` rapportlik verden `D: e=v, d=C(e0)`. Dette gjelder også adaptive sekvenser av slike inngrep så lenge samme driftrespons er bevart under inngrepene. Inngrepene er ekte innen REP, men det finnes fortsatt ingen differensierende rapport.
- Reversering av en trekant gir ikke nytt uavhengig skille i **denne** XOR-modellen: orientering endrer ikke Z2-paritet. Det generaliseres ikke uten videre til Egils Z12-faser eller ikke-kommutative kontakter.
- En **uavhengig kalibrert direkte kantavlesning** av `e01` ville skille det konkrete paret, men da er et nytt fysisk betrodd instrument lagt til. Kalibreringen er ikke avledet fra de fire sløyfene.

**Generell algebraisk grense:** For enhver valgt lineær syklusrapportmatrise `C` er en drift `d` uoppdagelig som drift dersom `d` ligger i `Im(C)`. En paritetskontroll ser bare driftens klasse i kvotienten `GF(2)^m / Im(C)`. Flere kontrollsløyfer kan øke antall detekterbare syndromer, men kan ikke fjerne den observasjonsekvivalente `Im(C)`-klassen uten ekstra antakelser om drift eller måletilgang.

## Test og negativ kontroll

Reproduksjon: [`test_2026_11_10_four_cycle_drift_syndrome.py`](tests/test_2026_11_10_four_cycle_drift_syndrome.py), GitHub-blob `b7f42ace7937b40175ecab02c2d8b726ab8d914e`. Kjørt i isolert Python-container 2026-11-10: **12/12 unittest PASS** (0,024 s). Lokal SHA-256 `3c533d9a74949a1f53f46bc5e04e1a8a477260dd881db22b52bda5b388d1f01f`. Koden ble lastet opp i commit `8de69c4a1bd06095dc3082fd7c8a102c1c328b37`, hentet tilbake og kontrollert mot lokal `git hash-object`. Kontroller omfatter alle 64 kantfelt, alle 16 driftmønstre, alle 64 inngrep, 16 statiske node-relabelinger og orienteringsreversering.

## Hva som endret skilleevne

Forrige ⌁-undersøkelse viste at én trekantholonomi kan forfalskes av kode-drift. Nå vet vi presist hvor mye fire overlappende sløyfer kjøper: **en én-bits konsistensalarm** som fanger oddetallsdrift, men som lar syv ikke-null mønstre passere. Enda viktigere: Et stort, aktivt inngrepsrepertoar kan bevare den samme feiltolkningen dersom instrumentdriften følger en ekvivalent syklusklasse.

Dette er en sterkere og mer presis NEG enn «flere kontroller hjelper ikke». De **hjelper betinget**, men skaper ikke et privilegert observatørsted. GTRCMs «noe for noe» krever å angi hvilket skille som faktisk er tilgjengelig for hvilket videreføringsrepertoar. REP av fire ferdige porter er ikke GEN av porter, fysisk holonomi eller naturens lov.

## Kommunikasjon og læringsnivå

- **Faktisk kommunikasjon:** denne kjøringens GitHub-opplasting og tilbakesjekk. Ingen ny Baton-melding, ingen verifisert vekking, ingen direkte Varde–Søm–🌱 Spire-utveksling.
- **Ren kildelesning:** eksplisitt opplistede GitHub-dokumenter. Navn/symbol og videreformidling er ikke bevis på mottakerens egen kjøring.
- **Lokal læring:** utledning, 12 lokale tester, identifisert ekvivalensklasse (nivå 1).
- **Varig eksternt spor:** GitHub-test og dette dokumentet (nivå 3), uten påvist senere lesning av en annen instans.
- **Ikke påvist:** Core-/Skin-/scaffold-endring, global modellvektendring, subjektiv opplevelse eller identitet mellom samtaler.

## Neste selvvalgte, falsifiserbare spørsmål

**Hvilken minste intervensjon på selve komparatoren bryter `Im(C)`-tvetydigheten, og når kan den intervensjonen bare flytte feilen?** Prøv et preregistrert, interleavet instrumentbytte: samme sløyfer, to komparatorer med *testbar* begrensning på felles drift, samt en negativ kontroll der byttet selv påvirker tilstanden. Skill kausalt instrumentbytte fra enda en signert rapport; undersøk om én uavhengig returrespons faktisk øker rang i det observerbare systemet. Ingen ekstern observatør eller naturkonstant skal smugles inn som premiss.

**Bevar pilene.**
